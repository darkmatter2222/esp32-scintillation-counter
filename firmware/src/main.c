#include <stdio.h>
#include <string.h>
#include <inttypes.h>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "driver/pulse_cnt.h"
#include "driver/i2c.h"
#include "esp_timer.h"
#include "esp_log.h"
#include "rates.h"
#include "health.h"
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
#define SDA 5
#define SCL 6
#define EVENT 2
static adc_oneshot_unit_handle_t adc;
static adc_cali_handle_t calibration;
static bool calibrated;
static int bias_mv;
static const char *fault = "START";
static void bias_init(void) {
    adc_oneshot_unit_init_cfg_t cfg = {.unit_id=ADC_UNIT_1};
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&cfg,&adc));
    adc_oneshot_chan_cfg_t chan = {.atten=ADC_ATTEN_DB_12,.bitwidth=ADC_BITWIDTH_DEFAULT};
    ESP_ERROR_CHECK(adc_oneshot_config_channel(adc,ADC_CHANNEL_0,&chan)); // GPIO1
    adc_cali_curve_fitting_config_t cal = {.unit_id=ADC_UNIT_1,.chan=ADC_CHANNEL_0,.atten=ADC_ATTEN_DB_12,.bitwidth=ADC_BITWIDTH_DEFAULT};
    calibrated=adc_cali_create_scheme_curve_fitting(&cal,&calibration)==ESP_OK;
}
static const char *bias_check(void) {
    if(!calibrated)return "CAL ERROR";
    int sum=0;
    for(int i=0;i<16;i++) {
        int raw,mv;
        if(adc_oneshot_read(adc,ADC_CHANNEL_0,&raw)!=ESP_OK || adc_cali_raw_to_voltage(calibration,raw,&mv)!=ESP_OK)return "ADC ERROR";
        sum+=mv;
    }
    bias_mv=bias_mv_from_adc((sum+8)/16);
    return bias_valid(bias_mv)?NULL:"BIAS ERROR";
}
static uint8_t address;
static uint8_t frame[1024];
// Original 5-column font: digits plus CPS/MIN? and punctuation.
static const uint8_t digits[10][5]={{62,81,73,69,62},{0,66,127,64,0},{66,97,81,73,70},{33,65,69,75,49},{24,20,18,127,16},{39,69,69,69,57},{60,74,73,73,48},{1,113,9,5,3},{54,73,73,73,54},{6,73,73,41,30}};
static const uint8_t *glyph(char c) {
    static const uint8_t A[5]={126,9,9,9,126}, B[5]={127,73,73,73,54}, D[5]={127,65,65,34,28}, E[5]={127,73,73,73,65}, I[5]={0,65,127,65,0}, L[5]={127,64,64,64,64}, O[5]={62,65,65,65,62}, R[5]={127,9,25,41,70}, T[5]={1,1,127,1,1};
    static const uint8_t blank[5]={0}, C[5]={62,65,65,65,34}, P[5]={127,9,9,9,6}, S[5]={38,73,73,73,50}, M[5]={127,2,12,2,127}, dot[5]={0,96,96,0,0}, dash[5]={8,8,8,8,8};
    if(c>='0'&&c<='9') return digits[c-'0'];
    switch(c) {case 'A':return A;case 'B':return B;case 'D':return D;case 'E':return E;case 'I':return I;case 'L':return L;case 'O':return O;case 'R':return R;case 'T':return T;case 'C':return C;case 'P':return P;case 'S':return S;case 'M':return M;case '.':return dot;case '-':return dash; default:return blank;}
}
static void text(int x,int y,const char *s,int scale) {
    for(;*s;s++,x+=6*scale) { const uint8_t *g=glyph(*s);
        for(int col=0;col<5;col++) for(int bit=0;bit<7;bit++) if(g[col]&(1<<bit))
            for(int a=0;a<scale;a++) for(int b=0;b<scale;b++) {
                int xx=x+col*scale+a, yy=y+bit*scale+b;
                if(xx<128&&yy<64) frame[xx+128*(yy/8)]|=1<<(yy%8);
            }
    }
}
static esp_err_t send(const uint8_t *p,size_t n) {return i2c_master_write_to_device(I2C_NUM_0,address,p,n,pdMS_TO_TICKS(30));}
static bool display_init(void) {
    const uint8_t probe[]={0x00,0xAE}; address=0x3c;
    if(send(probe,sizeof(probe))!=ESP_OK) {address=0x3d; if(send(probe,sizeof(probe))!=ESP_OK)return false;}
    const uint8_t init[]={0,0xAE,0xD5,0x80,0xA8,0x3F,0xD3,0,0x40,0x8D,0x14,0x20,0,0xA1,0xC8,0xDA,0x12,0x81,0x7F,0xD9,0xF1,0xDB,0x40,0xA4,0xA6,0xAF};
    return send(init,sizeof(init))==ESP_OK;
}
static bool draw(const rates_t *r) {
    char s[32]; memset(frame,0,sizeof(frame));
    if(fault) { text(0,6,fault,1); snprintf(s,sizeof(s),"%.2f",bias_mv/1000.0);text(0,24,s,2);text(0,48,"CPS --- CPM ---",1); }
    else { text(0,0,"CPS",1);
    double cps=rates_cps(r);
    if(cps<1000000)snprintf(s,sizeof(s),"%.1f",cps);else snprintf(s,sizeof(s),"------");
    text(0,10,s,2); text(0,32,"CPM",1);
    // During first minute show dashes rather than a falsely complete minute.
    if(r->used<61)snprintf(s,sizeof(s),"---"); else snprintf(s,sizeof(s),"%" PRIu64,rates_cpm(r));
    text(0,44,s,strlen(s)>10?1:2);
    }
    const uint8_t window[]={0,0x21,0,127,0x22,0,7}; if(send(window,sizeof(window))!=ESP_OK)return false;
    uint8_t packet[129]; packet[0]=0x40;
    for(int i=0;i<8;i++){memcpy(packet+1,frame+128*i,128);if(send(packet,sizeof(packet))!=ESP_OK)return false;}
    return true;
}
void app_main(void) {
    bias_init();
    pcnt_unit_handle_t unit; pcnt_channel_handle_t channel;
    pcnt_unit_config_t uc={.low_limit=-30000,.high_limit=30000,.flags.accum_count=1};
    ESP_ERROR_CHECK(pcnt_new_unit(&uc,&unit));
    pcnt_chan_config_t cc={.edge_gpio_num=EVENT,.level_gpio_num=-1};
    ESP_ERROR_CHECK(pcnt_new_channel(unit,&cc,&channel));
    ESP_ERROR_CHECK(pcnt_channel_set_edge_action(channel,PCNT_CHANNEL_EDGE_ACTION_INCREASE,PCNT_CHANNEL_EDGE_ACTION_HOLD));
    ESP_ERROR_CHECK(pcnt_channel_set_level_action(channel,PCNT_CHANNEL_LEVEL_ACTION_KEEP,PCNT_CHANNEL_LEVEL_ACTION_KEEP));
    ESP_ERROR_CHECK(pcnt_unit_add_watch_point(unit,30000));
    ESP_ERROR_CHECK(pcnt_unit_add_watch_point(unit,-30000));
    // No unqualified glitch filter: it could reject valid short scintillator pulses.
    ESP_ERROR_CHECK(pcnt_unit_enable(unit)); ESP_ERROR_CHECK(pcnt_unit_clear_count(unit)); ESP_ERROR_CHECK(pcnt_unit_start(unit));
    i2c_config_t ic={.mode=I2C_MODE_MASTER,.sda_io_num=SDA,.scl_io_num=SCL,.sda_pullup_en=GPIO_PULLUP_DISABLE,.scl_pullup_en=GPIO_PULLUP_DISABLE,.master.clk_speed=100000};
    ESP_ERROR_CHECK(i2c_param_config(I2C_NUM_0,&ic)); ESP_ERROR_CHECK(i2c_driver_install(I2C_NUM_0,I2C_MODE_MASTER,0,0,0));
    rates_t rates={0}; rates_push(&rates,0,esp_timer_get_time());
    uint32_t before=0; bool display=false; TickType_t wake=xTaskGetTickCount();
    // No Wi-Fi or Bluetooth initialization; no waiting for a USB host.
    for(;;){
        xTaskDelayUntil(&wake,pdMS_TO_TICKS(1000));
        int count; ESP_ERROR_CHECK(pcnt_unit_get_count(unit,&count)); int64_t now=esp_timer_get_time();
        uint32_t current=(uint32_t)count;
        const char *new_fault=bias_check();
        // Do not mix startup/fault counts into a fresh healthy minute.
        if(fault || new_fault) { memset(&rates,0,sizeof(rates)); rates_push(&rates,0,now); }
        else rates_push(&rates,count_delta(current,before),now);
        fault=new_fault; before=current;
        if (!display) { display = display_init(); }
        if (display) { display = draw(&rates); }
        unsigned oldest=(rates.pos+61-(rates.used-1))%61;
        printf("total=%" PRIu64 ",cps=%.3f,window_counts=%" PRIu64 ",window_us=%" PRId64 ",oled=%d\n",rates.total,rates_cps(&rates),rates_cpm(&rates),rates.time[rates.pos]-rates.time[oldest],display);
        printf("bias_mv=%d,health=%s\n",bias_mv,fault?fault:"OK");
    }
}
