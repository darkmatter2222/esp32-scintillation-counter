#pragma once
#include <stdbool.h>
// Rev B: 100k/10k divider, 1k ADC series, 1M ADC pulldown.
static inline int bias_mv_from_adc(int adc_mv) { return (adc_mv * 1111 + 50) / 100; }
static inline bool bias_valid(int mv) { return mv >= 25000 && mv <= 28600; }
