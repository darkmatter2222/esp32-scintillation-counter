#include <assert.h>
#include "health.h"
int main(void) {
 assert(bias_mv_from_adc(2041)==26737);
 assert(bias_mv_from_adc(0)==0);
 assert(bias_mv_from_adc(2000)==26200);
 assert(!bias_valid(0)); assert(!bias_valid(24999));
 assert(bias_valid(25000)); assert(bias_valid(26740));
 assert(bias_valid(28600)); assert(!bias_valid(28601));
 return 0;
}
