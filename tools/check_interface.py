"""Desk check only: no substitute for ERC, DRC or physical acceptance."""
import subprocess,tempfile,xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as t:
    nets={}
    for board in ['analog','digital']:
        out=Path(t)/f'{board}.xml'
        subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',str(out),str(root/f'hardware/{board}/{board}.kicad_sch')],check=True)
        tree=ET.parse(out)
        nets[board]={(n.attrib['ref'],n.attrib['pin']):net.attrib['name'] for net in tree.findall('.//nets/net') for n in net.findall('node')}
    for board in nets:
        for pin,name in [('1','GND'),('2','HEAD_5V'),('3','EVENT'),('4','BIAS_MON'),('5','GND')]:
            assert nets[board]['J1',pin]=='/'+name,(board,pin)
    for pin,name in [('1','GND'),('2','OLED_3V3'),('3','OLED_SCL'),('4','OLED_SDA')]:
        assert nets['digital']['J2',pin]=='/'+name,pin
    for pin,name in [('1','BIAS_ADC'),('2','GPIO2'),('5','OLED_SDA'),('6','OLED_SCL'),('12','D3V3')]:
        assert nets['digital']['U1',pin]=='/'+name,pin
    for pin,name in [('1','CMP'),('2','GND'),('3','CMP_IN'),('4','THRESH'),('5','QUIET_3V3')]:
        assert nets['analog']['U4',pin]=='/'+name,pin
print('PASS: PH-5 straight-through nets, OLED order, XIAO assignments, comparator pin map')

for ref, pins in {'D1': {'1':'GND','2':'CLAMP_3V0','3':'EVENT_CLAMP'}, 'D2': {'1':'GND','2':'CLAMP_3V0','3':'BIAS_CLAMP'}, 'U4': {'1':'CLAMP_3V0','2':'GND'}, 'U5': {'1':'D3V3','2':'EVENT_CLAMP','3':'GPIO2','4':'D3V3','5':'BIAS_CLAMP','6':'BIAS_ADC','7':'GND','14':'D3V3'}}.items():
    for pin, net in pins.items():
        assert nets['digital'][ref,pin]=='/'+net,(ref,pin,net)
print('PASS B.3 diode, shunt and powered-off isolation pin mapping')
