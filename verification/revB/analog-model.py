"""Rev B analytical checks. Run with Python 3. Inputs are nominal unless specified."""
from math import exp, log


def parallel(a, b):
    return a * b / (a + b)


def threshold_mv(wiper):
    # R16 shunts the upper segment of the pot. Ignore comparator input current.
    bottom = 1910 + wiper * 200
    top = parallel(100000, (1 - wiper) * 200)
    return 3300 * bottom / (330000 + top + bottom)


print("Nominal threshold over full travel (mV):", threshold_mv(0), threshold_mv(1))
# Positive exponentially decaying charge current into 100 ohms in parallel
# with 3400 pF. The actual package, PCB and optical response require measurement.
tau_scint = 230e-9
tau_rc = 100 * 3400e-12
peak_time = log(tau_rc / tau_scint) / (1 / tau_scint - 1 / tau_rc)
cell_charge = 1.602176634e-19 * 3e6
peak_per_cell = (100 * cell_charge / (tau_rc - tau_scint)
                 * (exp(-peak_time / tau_rc) - exp(-peak_time / tau_scint)))
print(f"Pulse peak at {peak_time * 1e9:.1f} ns; 20 mV needs about "
      f"{0.020 / peak_per_cell:.0f} primary-equivalent avalanches at example gain.")
