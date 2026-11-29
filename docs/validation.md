# Measurement plan

### Sensitivity and useful range

Center each detector at the same position and orientation. Record background and source-plus-background counts, their respective elapsed times, geometry, threshold and temperature. Compute each rate separately before subtracting background. Report net CPS and net CPS divided by the square root of background CPS for equal observation time.

For a Cs-137 field, the earlier one-inch commercial NaI probe comparison suggests roughly 3.6× the RC-110 and 9× the RC-102 net CPS. Those benchmarks compare vendor instruments; optical coupling and the DIY threshold determine what the prototype achieves. If both signal and background scale by 3.6, a distant point source in stable background would give similar significance at approximately 1.38× the distance for equal time. See [manufacturer references](references.md).

### Count-rate target

Target less than 5% count loss at 10,000 otherwise detectable events/s. Mini-SiD reports typical dead time of a few microseconds. As an illustration, a fixed nonparalyzable dead time of 2–5 µs gives recorded rate R = r / (1 + rτ), with τ in seconds. At 10,000 events/s this gives 9,524–9,804 CPS. Espressif documents 200 kHz digital counting capability. The complete detector needs its own rate characterization.

### Bench sequence

1. Send a known pulse train to EVENT and compare generator and hardware totals, including across counter overflow and wireless transfers.
2. Exercise the analog chain with paired pulses over several spacings and amplitudes; measure when the comparator resolves both pulses at the chosen operating threshold. Use independently known randomized rates to characterize pileup.
3. Check light sealing and compare background under matched conditions with radios off, BLE active and sustained Wi-Fi traffic. Record counts and durations so statistical variation can be evaluated.
4. Repeat the fixed-geometry sensitivity comparison at several thresholds and report the measured count-loss curve, uncertainty and operating settings.
