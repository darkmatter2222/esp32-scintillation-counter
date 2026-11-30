"""Regression of audit facts and release HOLD, NOT a hardware safety PASS."""
import json
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R/'tools'))
import package_pcbway_upload
p = {x['ref']: x for x in json.loads((R/'hardware/analog/design.json').read_text())}
def nets(ref):
    return {x[1] for x in p[ref]['pins'].values()}
assert nets('R22') == {'AMP_FB', 'BASELINE'}
assert nets('R21') == {'AMP_FB', 'AMPLIFIED'}
assert nets('SW1') >= {'GAIN_RETURN', 'BASELINE'}
assert nets('RV1') == {'TRIM_LOW', 'TRIM_TOP', 'THRESH'}
assert nets('R28') == {'A3V3', 'AMP_VCC'}
assert nets('R14') == {'A3V3', 'QUIET_3V3'}
assert p['R28']['mpn'] == 'RC0603FR-0710RL'
assert p['R14']['mpn'] == 'RC0603FR-07100RL'
print('Control topology: fixed feedback survives switch opening; RV1 is on low-voltage threshold nets.')
print(f'R28 at hypothetical 200 mA: {0.2**2*10:.3f} W versus 0.1 W rating: OVERLOAD.')
print(f'R14 with downstream short at 3.3 V: {3.3**2/100:.4f} W versus 0.1 W rating: NO MARGIN.')
print(f'Nominal C4+C12 energy at 28.9 V: {0.5*51.7e-6*28.9**2*1000:.2f} mJ.')
assert json.loads((R/'verification/revB2/safety-status.json').read_text())['status'] == 'HOLD'
for name in ['Rev-B2-PCBWay.zip', 'revB2-first-article.zip']:
    assert not (R/'manufacturing/pcbway'/name).exists()
try:
    package_pcbway_upload.build()
except RuntimeError as exc:
    assert 'SAFETY HOLD' in str(exc)
else:
    raise AssertionError('Ordering package generation must be blocked')
print('HOLD enforced. Physical fault tests NOT PERFORMED. Hardware is NOT cleared.')
