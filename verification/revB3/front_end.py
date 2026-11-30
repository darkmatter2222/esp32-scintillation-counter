"""Linear small-signal model, NOT measured keV sensitivity or a vendor SPICE model.
Requires numpy/scipy. 3.4nF sensor, 230ns NaI emission, gain=3e6 assumed.
Four states include sensor capacitance, AC coupling, feedback capacitance and
an ideal single-pole 20MHz op amp. Excludes dark-pulse statistics, optical losses,
extra op-amp poles, comparator dispersion, PCB parasitics and saturation recovery.
"""
import json
from pathlib import Path
import numpy as np
from scipy.signal import StateSpace, lsim
ROOT=Path(__file__).resolve().parents[2]
parts={c['ref']:c for c in json.loads((ROOT/'hardware/analog/design.json').read_text())}
def value(ref):
 s=parts[ref]['value'].split()[0]
 for suffix,factor in [('nF',1e-9),('pF',1e-12),('uF',1e-6),('k',1e3),('M',1e6),('R',1)]:
  if s.endswith(suffix):return float(s[:-len(suffix)])*factor
 return float(s)
def threshold(f,vcc=3.26,baseline=.187):
 # Exact resistor network including existing R16 and added fail-high R29.
 # Nodes trim low, wiper, trim top. Pot endpoint resistance floored at 1uohm.
 mat=np.zeros((3,3));rhs=np.zeros(3)
 def link(i,j,r):
  g=1/r;mat[i,i]+=g;mat[j,j]+=g;mat[i,j]-=g;mat[j,i]-=g
 def rail(i,v,r):mat[i,i]+=1/r;rhs[i]+=v/r
 link(0,1,max(1e-6,f*value('RV1')));link(1,2,max(1e-6,(1-f)*value('RV1')))
 link(1,2,value('R16'));rail(0,baseline,value('R15'));rail(2,vcc,value('R7'));rail(1,vcc,value('R29'))
 return np.linalg.solve(mat,rhs)[1]
def model(high):
 rl=value('R5');rs=value('R6');rb=value('R20');rf=value('R21');rg=value('R22')
 if high:rg=1/(1/rg+1/value('R23'))
 cc=value('C13');cf=value('C14');cd=3.4e-9;wt=2*np.pi*20e6;rc=rs+rb;k=rb/rc
 A=np.array([[-(1/rl+1/rc)/cd,1/rc/cd,0,0],[1/rc/cc,-1/rc/cc,0,0],[0,0,-(1/rg+1/rf)/cf,1/rg/cf],[wt*k,-wt*k,wt,-wt]])
 assert np.all(np.real(np.linalg.eigvals(A))<0)
 return StateSpace(A,np.array([[1/cd],[0],[0],[0]]),np.eye(4),np.zeros((4,1)))
def pulses(npe,high,rate=None):
 t=np.arange(0,100e-6,5e-9);i=np.zeros(len(t));q=npe*1.602176634e-19*3e6
 for start in ([2e-6] if rate is None else np.arange(2e-6,80e-6,1/rate)):
  dt=t-start;mask=dt>=0;i[mask]+=q/230e-9*np.exp(-dt[mask]/230e-9)
 _,y,_=lsim(model(high),i,t);return t,y
if __name__=='__main__':
 baseline=.187;vcc=3.26;lo=threshold(0);hi=threshold(1)
 print(f'Threshold endpoints {lo*1000:.1f}..{hi*1000:.1f} mV absolute; baseline {baseline*1000:.1f} mV assumed')
 print(f'Above baseline {(lo-baseline)*1000:.1f}..{(hi-baseline)*1000:.1f} mV')
 hyster=vcc*value('R24')/value('R25')
 print(f'External hysteresis {hyster*1000:.2f} mV (plus comparator internal hysteresis)')
 assert .020<lo-baseline<.040 and .7<hi-baseline<1.0
 # Comparator input offset max 5mV + amp input max150uV * gain;
 # 2mV additional internal hysteresis allowance. No noise guarantee implied.
 assert lo-baseline>hyster+.005+21*.00015+.002
 for high in (False,True):
  gain=1+value('R21')/value('R22')*(2 if high else 1)
  t,y=pulses(1,high);peak=y[:,3].max();raw=y[:,0].max()
  rise=lo*(1+value('R24')/value('R25'))-baseline
  print(f'Gain {gain:g}: raw peak {raw*1e6:.2f} uV/avalanche, output {peak*1e6:.2f} uV/avalanche; ideal min trigger {rise/peak:.1f} avalanches')
  assert peak>raw*5
  # One shaped event must produce one edge in noiseless linear model.
  t,y=pulses(100,high);state=False;edges=0
  fall=rise-hyster
  for v in y[:,3]:
   if not state and v>rise:state=True;edges+=1
   elif state and v<fall:state=False
  assert edges==1 and not state
  for rate in (1000,10000,50000,100000):
   _,train=pulses(100,high,rate)
   print(f'  {rate:6} pulses/s: output excursion {train[:,3].min()*1000:.1f}..{train[:,3].max()*1000:.1f} mV; pileup characterization required')
 print('PASS linear stability, threshold reset margin and single-event edge tests; no optical/keV/noise qualification')
