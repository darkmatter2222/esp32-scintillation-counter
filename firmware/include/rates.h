#pragma once
#include <stdint.h>
#include <stdbool.h>
typedef struct { uint64_t total, ring[61]; int64_t time[61]; unsigned pos, used; } rates_t;
// Unsigned modulo subtraction extends the driver's wrapping 32-bit count.
static inline uint32_t count_delta(uint32_t now, uint32_t before) { return now-before; }
static inline void rates_push(rates_t *r, uint32_t delta, int64_t us) {
    r->total += delta; r->pos=(r->pos+1)%61;
    r->ring[r->pos]=r->total; r->time[r->pos]=us;
    if(r->used<61) r->used++;
}
static inline double rates_cps(const rates_t *r) {
    if(r->used<2) return 0;
    unsigned old=(r->pos+60)%61;
    int64_t dt=r->time[r->pos]-r->time[old];
    return dt>0 ? (r->ring[r->pos]-r->ring[old])*1e6/dt : 0;
}
static inline uint64_t rates_cpm(const rates_t *r) {
    unsigned old=(r->pos+61-(r->used-1))%61;
    return r->ring[r->pos]-r->ring[old];
}
