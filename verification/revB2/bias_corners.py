"""DC corner regression for the B.2 analog head. Run from any directory."""
import json
from itertools import product
from math import exp
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
parts = {c["ref"]: c for c in json.loads((ROOT / "hardware/analog/design.json").read_text())}


def resistance(ref):
    value = parts[ref]["value"].split()[0]
    return float(value.removesuffix("k")) * (1000 if value.endswith("k") else 1)


def parallel(a, b):
    return a * b / (a + b)


def check_chain(ref, cathode, anode):
    part = parts[ref]
    assert part["mpn"] == "LM4040AIM3-10.0/NOPB"
    assert [part["pins"][str(i)][1] for i in (1, 2, 3)] == [cathode, anode, None]


check_chain("U6", "BOOST", "FB_MID")
check_chain("U7", "FB_MID", "FB_SHIFT")
check_chain("U8", "BOOST", "OVP_MID")
check_chain("U9", "OVP_MID", "OVP_SHIFT")
assert parts["R1"]["pins"]["1"][1] == "FB_SHIFT"
assert parts["R9"]["pins"]["1"][1] == "OVP_SHIFT"
assert parts["U2"]["pins"]["5"][1] == "VIN_PROT"
assert parts["R13"]["pins"]["1"][1] == "A3V3"
for ref in ("R1", "R2", "R3", "R9", "R10", "R17", "R18"):
    assert "0.1%" in parts[ref]["value"]

# Combined resistor tolerance: 0.1% initial + 25 ppm/K * 15 K, rounded up.
rtol = 0.0014
# LM4040-N A grade full temperature tolerance plus 5 mV current allowance.
zlo, zhi = 9.920, 10.080
# OVP reference initial range, 15 K drift, offset, supply/common-mode budget,
# and a full hysteresis span (deliberately conservative in both directions).
vtrip_error = 0.002 + 0.009 + 0.005 + 0.008
trip_lo = 2*zlo + (1.223 - vtrip_error) * (1 + resistance("R9") * (1-rtol) / (resistance("R10") * (1+rtol)))
trip_hi = 2*zhi + (1.260 + vtrip_error) * (1 + resistance("R9") * (1+rtol) / (resistance("R10") * (1-rtol)))
assert (1.223-vtrip_error) / (resistance("R10")*(1+rtol)) > 103e-6
# Worst digital divider loading includes the series 1k and 1M pulldown.
monitor_lo = resistance("R17")*(1-rtol) + parallel(resistance("R18")*(1-rtol), 1001000*.99)
monitor_hi = resistance("R17")*(1+rtol) + parallel(resistance("R18")*(1+rtol), 1001000*1.01)
worst_gap = float("inf")
min_over = float("inf")
max_over = 0
max_fault_over = 0
min_current = float("inf")
cases = 0
for temp in range(10, 41):
    lows, highs = [], []
    # Monotonic FB, input leakage and reference errors are taken at the
    # bounding ends. Resistors, NTC R25 and beta vary independently.
    for signs in product((-1, 1), repeat=5):
        r1, r2, r3 = [resistance(r)*(1+s*rtol) for r,s in zip(("R1","R2","R3"), signs)]
        ntc = 10000*(1+.01*signs[3])*exp(3435*(1+.02*signs[4])*(1/(temp+273.15)-1/298.15))
        bottom = r2 + parallel(r3, ntc)
        min_current = min(min_current, 1.212/bottom - 310e-9)
        gain = 1 + r1/bottom
        # 80 mV additional engineering allowance for DC regulation error.
        low = 2*zlo + 1.212*gain - 310e-9*r1 - .080
        high = 2*zhi + 1.288*gain + 310e-9*r1 + .080
        lows.append(low)
        highs.append(high)
        cases += 2
    low, high = min(lows), max(highs)
    bias_low = (low - 100e-6*resistance("R4")*1.012)/(1+resistance("R4")*1.012/monitor_lo)
    bias_high = high/(1+resistance("R4")*.988/monitor_hi)
    fault_bias = trip_hi/(1+resistance("R4")*.988/monitor_hi)
    # onsemi's breakdown intercepts are specified at 21 C; tempco is typical.
    bd_change = .0215*(temp-21)
    min_over = min(min_over,bias_low-(24.7+bd_change))
    max_over = max(max_over,bias_high-(24.2+bd_change))
    max_fault_over = max(max_fault_over,fault_bias-(24.2+bd_change))
    worst_gap = min(worst_gap,trip_lo-high)
    assert 25.0 < bias_low <= bias_high < 28.6, temp
    if temp in (10,25,40):
        print(f"{temp:2} C   BOOST {low:.3f}..{high:.3f} V   sensor {bias_low:.3f}..{bias_high:.3f} V")
print(f"{cases} bounded DC cases; OVP rising envelope {trip_lo:.3f}..{trip_hi:.3f} V")
print(f"Minimum normal/trip separation {worst_gap:.3f} V; minimum branch current {min_current*1e6:.1f} uA")
print(f"SiPM modeled operating overvoltage {min_over:.3f}..{max_over:.3f} V; maximum static at trip {max_fault_over:.3f} V")
assert worst_gap > 0.30 and min_current > 103e-6
assert 1 <= min_over <= max_over < 5 and max_fault_over < 5
