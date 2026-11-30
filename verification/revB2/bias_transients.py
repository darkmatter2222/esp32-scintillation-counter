# WITHDRAWN AS HARDWARE VALIDATION: assumed 0.18–1.1 W is not a validated MAX5026 model.
# Retained only as an abstract stress calculation; see safety-audit-2026-11-30.md.
"""Behavioral time-domain stress test; assumptions are printed in the test record.

The boost stage delivers bounded average power with a two-microsecond feedback
decision interval. This exercises the two capacitors and the shutdown timing.
It is not a MAX5026 transistor model or a measured waveform.
"""
from itertools import product
from math import exp
from bias_corners import monitor_lo, trip_lo, trip_hi, resistance

DT = 2e-6
REENABLE = .047e6 * .1e-6  # seconds, R13*C9
R4 = resistance("R4")


def simulate(c4, c5, power, load, trip, fault):
    boost = bias = enable = delay = peak = peak_boost = 0.0
    shutdown = False
    trips = 0
    startup = None
    alpha = 1-exp(-DT/REENABLE)
    for tick in range(250000):
        t = tick*DT
        # 5 ms interruption after normal startup, then restart.
        on = not (.180 <= t < .186)
        vin = 4.5 if on else 0
        # Stress the normal upper regulation corner; inject feedback loss
        # only after the second startup. FB open and either series reference
        # open remove normal regulation. A shorted reference reduces setpoint.
        target = 27.532
        if t >= .30:
            if fault == "open":
                target = 40
            if fault == "short":
                target -= 10
        if on and boost >= trip:
            delay += DT
            if delay >= 30e-6 and not shutdown:
                shutdown = True
                trips += 1
        elif boost < trip-.055 or not on:
            delay = 0
            shutdown = False
        if shutdown or not on:
            enable = 0.0
        else:
            enable += alpha*(3.3-enable)
        boost = max(boost, vin-.3)
        charge = power/max(boost,1) if enable >= 2.4 and boost < target else 0
        # Real feedback/OVP strings draw little below their reference knee.
        fb = max(0,boost-(10 if fault=="short" and t>=.30 else 20))/39e3
        if fault=="open" and t>=.30:
            fb = 0
        ovp = max(0,boost-20)/67.7e3
        filt = (boost-bias)/R4
        boost = max(0,boost+DT*(charge-fb-ovp-boost/470e3-filt)/c4)
        bias = max(0,bias+DT*(filt-bias/monitor_lo-load)/c5)
        if startup is None and bias >= 25: startup = t
        if tick in (89999,149999): assert 25 < bias < 28.6
        peak=max(peak,bias)
        peak_boost=max(peak_boost,boost)
    assert startup is not None
    assert (trips > 0) == (fault == "open")
    assert peak_boost < 28.9
    assert peak < 24.2 + .0215*(10-21) + 5
    if fault == "short": assert bias < 25
    return peak, peak_boost, startup


if __name__ == "__main__":
    runs = []
    for c4,c5,power,load in product((38.6e-6,61.1e-6),(.3e-6,1e-6),(.18,1.1),(0,100e-6)):
        for fault,trip in (("normal",trip_lo),("short",trip_lo),("open",trip_hi)):
            runs.append(simulate(c4,c5,power,load,trip,fault))
    print(f"{len(runs)} behavioral cases; peak BIAS {max(r[0] for r in runs):.3f} V; "
          f"peak BOOST {max(r[1] for r in runs):.3f} V; latest initial 25 V crossing "
          f"{1000*max(r[2] for r in runs):.1f} ms")
