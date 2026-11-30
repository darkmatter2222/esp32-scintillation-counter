#pragma once
#include <stdbool.h>
// B.3 only: head 100k/10k divider; 10k series + 100k ADC pulldown.
// Vbias/Vadc = 1 + Rs/Rp + Rt/Rb + Rt/Rp + Rt*Rs/(Rb*Rp) = 13.10.
// TMUX1511 Ron (max 4.5 ohm) adds at most 0.000495 to this factor.
static inline int bias_mv_from_adc(int adc_mv) { return (adc_mv * 1310 + 50) / 100; }
static inline bool bias_valid(int mv) { return mv >= 25000 && mv <= 28600; }
