# Reference index

| Resource | Relevance |
|---|---|
| [Open Gamma Detector](https://github.com/OpenGammaProject/Open-Gamma-Detector) | Open scintillator readout, hardware sources, assembly notes and optical coupling |
| [Mini-SiD](https://github.com/OpenGammaProject/Mini-SiD) | Rev 4.1 count-only front end, comparator, bias supply and pulse timing |
| [MicroFC single carrier](https://github.com/OpenGammaProject/MicroFC-SiPM-Carrier-Board) and [array carrier](https://github.com/OpenGammaProject/MicroFC-SiPM-Array-Board) | Sensor footprint, bias filtering, temperature compensation and larger optical heads |
| [OpenGammaKit](https://github.com/vikulin/OpenGammaKit) | KiCad implementation |
| [Pomelo](https://hackaday.io/project/194457-pomelo-gamma-spectroscopy-module) and [Safecast bGeigieScint](https://github.com/Safecast/bGeigieScint) | Interchangeable heads and independent layouts |
| [mkgeiger](https://github.com/mkgeiger/gamma-spectroscopy) | ESP32 readout and documented analog stages |
| [CosmicWatch](https://github.com/spenceraxani/CosmicWatch-Desktop-Muon-Detector-v3C) and [ArduSiPM](https://www.roma1.infn.it/people/luci/LabSS/OLD/LSS_Arduino_VB.pdf) | Plastic-scintillator construction and SiPM readout examples |
| [Shalom EO crystals](https://www.shalomeo.com/cat_detail?path=24_286_292), [onsemi sensor listing](https://www.digikey.com/en/products/detail/onsemi/MICROFC-60035-SMT-TR/9742618), [XIAO ESP32S3](https://www.seeedstudio.com/XIAO-ESP32S3-p-5627.html) | Proposed parts and sourcing |
| [Espressif PCNT](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/pcnt.html) and [counter FAQ](https://docs.espressif.com/projects/esp-faq/en/latest/software-framework/peripherals/pcnt.html) | Digital counting and overflow handling |
| [RadiaCode specifications](https://radiacode.com/docs/en/100-series/devices/100-series-introduction/technical-specification), [Ludlum 44-2](https://ludlums.com/products/all-products/product/model-44-2) and [44-10](https://ludlums.com/products/all-products/product/model-44-10) | Commercial count-rate references |
| [IAEA Technical Reports Series 423](https://www-pub.iaea.org/MTCD/Publications/PDF/TRS423_web.pdf) | Dead-time models |

These external projects retain their own licenses. Consult the original revision and license when adapting a circuit or layout.

### Revision A component and assembly sources

- [onsemi MicroC-series data sheet](https://www.onsemi.com/pdf/datasheet/microc-series-d.pdf), page 10 for the 6 mm SMT pinout and paddle treatment.
- [Seeed module pinout](https://wiki.seeedstudio.com/xiao_esp32s3_pin_multiplexing/) and [XIAO mechanical and land-pattern sources](https://github.com/Seeed-Studio/OSHW-XIAO-Series).
- [MAX5026 boost](https://www.analog.com/en/products/max5026.html), [TLV755P LDO](https://www.ti.com/product/TLV755P), [TLV3201 comparator](https://www.ti.com/product/TLV3201).
- [PCBWay assembly capabilities](https://www.pcbway.com/assembly-capabilities.html) and [turnkey services](https://www.pcbway.com/pcb-assembly.html). Request specific terms for optical-sensor handling, programming and functional test.

### B.1 bias changes

- [TI LM4040-N](https://www.ti.com/lit/ds/symlink/lm4040-n.pdf), specifically the 10.0 V A-grade industrial SOT-23 option. Pin 1 is cathode, pin 2 anode and pin 3 floats on both independent strings.
- [Panasonic EEE-FK1H470P](https://industrial.panasonic.com/ww/products/pt/aluminum-cap-smd/models/EEEFK1H470P), polarized 47 µF / 50 V output reservoir.
