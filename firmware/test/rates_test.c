#include <assert.h>
#include <stdio.h>
#include "rates.h"
int main(void){
 assert(count_delta(20,0xfffffff0u)==36);
 rates_t r={0};rates_push(&r,0,0);
 for(int i=1;i<=60;i++)rates_push(&r,100,i*1000000LL);
 assert(r.total==6000 && rates_cpm(&r)==6000 && rates_cps(&r)==100);
 rates_push(&r,200,61000000);assert(rates_cpm(&r)==6100 && rates_cps(&r)==200);
 rates_push(&r,300,63000000);assert(rates_cps(&r)==150);
 for(int i=0;i<10000;i++)rates_push(&r,1000000,64000000LL+i*1000000LL);
 assert(r.total>UINT32_MAX);assert(rates_cpm(&r)==60000000);
 puts("PASS: wrap, rolling window, elapsed-time rate, 64-bit total");
}
