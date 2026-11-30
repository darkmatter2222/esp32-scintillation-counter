"""B.3 topology and bounded calculations; passing is not physical qualification."""
import json
from pathlib import Path
from itertools import product
R=Path(__file__).resolve().parents[2]
a,d=[{c['ref']:c for c in json.loads((R/f'hardware/{s}/design.json').read_text())} for s in ['analog','digital']]
def value(parts,ref):
 s=parts[ref]['value'].split()[0]
 for suffix,factor in [('k',1000),('M',1e6),('R',1)]:
  if s.endswith(suffix):return float(s[:-len(suffix)])*factor
 return float(s)
def net(parts,ref,pin):return parts[ref]['pins'][str(pin)][1]
assert {net(a,'R22',i) for i in [1,2]}=={'AMP_FB','BASELINE'}
assert {net(a,'RV1',i) for i in [1,2,3]}=={'TRIM_LOW','THRESH','TRIM_TOP'}
for ref,ohms,mpn,rating in [('R28',100,'RC1206FR-07100RL',.25),('R14',220,'RC0603FR-07220RL',.1),('R8',470,'RC0603FR-07470RL',.1)]:
 assert value(a,ref)==ohms and a[ref]['mpn']==mpn
 power=3.333**2/(ohms*.99)
 assert power < rating*.55
 print(f'{ref}: conservative 3.333 V short bound {power:.4f} W / {rating:.2f} W rating; ambient derating/temperature still require measurement.')
for diode,signal in [('D1','EVENT_CLAMP'),('D2','BIAS_CLAMP')]:
 assert [net(d,diode,i) for i in [1,2,3]]==['GND','CLAMP_3V0',signal]
assert [net(d,'U4',i) for i in [1,2]]==['CLAMP_3V0','GND']
assert d['U4']['mpn']=='LM4040AIM3-3.0/NOPB'
assert [net(d,'U5',i) for i in [1,2,3,4,5,6,7,14]]==['D3V3','EVENT_CLAMP','GPIO2','D3V3','BIAS_CLAMP','BIAS_ADC','GND','D3V3']
assert d['U5']['mpn']=='TMUX1511PWR'
for ref,ohms,mpn,rating in [('R1',2700,'CRCW25122K70FKEG',1.0),('R5',10000,'RC1206FR-0710KL',.25)]:
 assert value(d,ref)==ohms and d[ref]['mpn']==mpn
 assert 30**2/(value(d,ref)*.99)<rating*.5
# Bound only +30 V DC into the two signal inputs, healthy protection, regulated MCU supply.
# Ignore diode drop to overestimate shunt current; reference assumed >=2.97 V.
sink=(30-2.97)/(2700*.99)+(30-2.97)/9900+(3.465-2.97)/990
assert sink<.015
print(f'+30 V on both signal inputs: reference-current bound {sink*1000:.3f} mA (<15 mA); NOT a measured clamp-voltage or transient result.')
rt,rb,rs,rp=value(a,'R17'),value(a,'R18'),value(d,'R5'),value(d,'R6')
factor=1+rs/rp+rt/rb+rt/rp+rt*rs/(rb*rp)
assert abs(factor-13.10)<1e-10
assert 'adc_mv * 1310' in (R/'firmware/include/health.h').read_text()
# The switch's finite on resistance changes the loaded divider slightly.
ron_error=(1+rt/rb)*4.5/rp
assert ron_error<.0005
print(f'Bias scale {factor:.2f}; max 4.5-ohm switch adds {ron_error:.6f}.')
assert value(d,'R2')==100000 and rp==100000
print('Powered-off switch leakage bound: 2 uA x 100k = 0.20 V; sequencing and capacitor discharge need bench verification.')
# OPA2320: 2x1.7mA upper quiescent + 1mA allowed steady external load.
amp_min=3.267-101*(.0034+.001)
assert amp_min>1.8
print(f'Amplifier supply >= {amp_min:.3f} V under stated 4.4mA DC-load assumption; saturation/recovery remains unmeasured.')
assert json.loads((R/'verification/revB3/safety-status.json').read_text())['physical_tests']=='NOT PERFORMED'
print('PASS calculation/topology checks; no claim of all-fault survival or measured sensitivity.')

# Sensitivity tradeoff: estimate only, not measured capacitance or pulse-width qualification.
from math import log
source_r=value(d,'R1')+value(a,'R8')+4.5
r_eff=source_r*100000/(source_r+100000)
delay=-r_eff*50e-12*log(1-(.75*3.465)/3.0)
assert delay<.35e-6
print(f'Assuming 50pF and 3.0V high, VIH crossing estimate {delay*1e9:.0f}ns; real minimum pulse width must be measured.')
