#include <assert.h>
#include "health.h"
int main(void) {
 assert(bias_mv_from_adc(2407)==26742);
 assert(!bias_valid(0)); assert(!bias_valid(24999));
 assert(bias_valid(25000)); assert(bias_valid(26740));
 assert(bias_valid(28600)); assert(!bias_valid(28601));
 return 0;
}
