"""Compare two settled 60-second windows from the existing USB firmware log.
No keV calibration, dose estimate or automatic threshold adjustment is performed.
Usage: python tools/compare_source.py background.log source.log
Capture each log after >65 seconds with the same RV1/SW1, geometry and temperature.
"""
import argparse, math
from pathlib import Path

def last_window(text):
    pending=None;valid=None
    for line in text.splitlines():
        fields=dict(part.split('=',1) for part in line.strip().split(',') if '=' in part)
        if 'window_counts' in fields:
            pending=fields
        elif 'health' in fields:
            if fields['health']!='OK':
                valid=None;pending=None
                continue
            if pending:
                seconds=int(pending['window_us'])/1e6
                if seconds>=59:
                    valid=(int(pending['window_counts']),seconds,int(fields['bias_mv']))
                pending=None
    if valid is None:raise ValueError('No complete healthy minute; capture a settled log for at least 65 seconds')
    return valid

def compare(background,source):
    b,tb,_=background;s,ts,_=source
    net=s/ts-b/tb
    se=math.sqrt(s/ts**2+b/tb**2)
    return net,se

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('background');parser.add_argument('source');args=parser.parse_args()
    bg=last_window(Path(args.background).read_text());src=last_window(Path(args.source).read_text());net,se=compare(bg,src)
    print(f'Background {bg[0]}/{bg[1]:.3f}s = {bg[0]/bg[1]:.3f} CPS; bias {bg[2]}mV')
    print(f'Source {src[0]}/{src[1]:.3f}s = {src[0]/src[1]:.3f} CPS; bias {src[2]}mV')
    print(f'Net {net:.3f} CPS; approximate Poisson standard error {se:.3f} CPS')
    print('This uses the last healthy full minute only. Overlapping rolling windows are not independent.')
    print('Repeat at fixed settings. Large counts can also be noise; inspect pulses and light leakage.')
