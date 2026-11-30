import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('compare_source',Path(__file__).resolve().parents[2]/'tools/compare_source.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
row='total=100,cps=2,window_counts=60,window_us=60000000,oled=1\nbias_mv=26600,health=OK\n'
assert m.last_window(row)==(60,60.0,26600)
try:m.last_window(row+'bias_mv=0,health=BIAS ERROR\n')
except ValueError:pass
else:raise AssertionError('Fault must invalidate previous healthy window')
try:m.last_window(row.replace('60000000','1000000'))
except ValueError:pass
else:raise AssertionError('Partial minute must not count as full window')
assert m.compare((60,60,26600),(180,60,26600))[0]==2
print('PASS capture parsing, incomplete-window rejection, fault invalidation, excess rate')
