"""Package PlatformIO output with correct filenames and explicit flash offsets."""
import json,hashlib,shutil,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1];B=R/'firmware/.pio/build/xiao_esp32s3';O=R/'firmware/dist/revB3';O.mkdir(parents=True,exist_ok=True)
for name in ['bootloader.bin','partitions.bin','firmware.bin']:shutil.copyfile(B/name,O/name)
flasher=json.loads((B/'flasher_args.json').read_text())
settings=flasher['flash_settings']
assert flasher['extra_esptool_args']['chip']=='esp32s3'
flash_files={flasher[role]['offset']:name for role,name in [
    ('bootloader','bootloader.bin'),('partition-table','partitions.bin'),('app','firmware.bin')]}
assert flash_files=={'0x0':'bootloader.bin','0x8000':'partitions.bin','0x10000':'firmware.bin'}
assert set(flasher['flash_files'])==set(flash_files)

assert settings=={'flash_mode':'dio','flash_size':'8MB','flash_freq':'80m'},settings
manifest={'chip':'esp32s3','flash_settings':settings,'flash_files':flash_files,'sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in O.glob('*.bin')},'source_sha256':{str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'firmware').rglob('*')) if p.is_file() and '.pio' not in p.parts and 'dist' not in p.parts and (p.suffix in ['.c','.h','.ini','.txt'] or p.name=='sdkconfig.defaults')}}
(O/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
(O/'FLASH.txt').write_text('''REV B.3 ENGINEERING FIRMWARE - HARDWARE NOT QUALIFIED
Install Python esptool 4.9.0, connect a data USB cable and identify the serial port.
From this folder (replace PORT with the real port, e.g. COM5 or /dev/ttyACM0):
python -m esptool --chip esp32s3 --port PORT write_flash --flash_mode dio --flash_freq 80m --flash_size 8MB 0x0 bootloader.bin 0x8000 partitions.bin 0x10000 firmware.bin
Do not flash these images to a different ESP32 variant. B.3 ADC scaling is incompatible with earlier board pairs.
Alternatively build/upload with PlatformIO as described in firmware/README.md.
''')
with zipfile.ZipFile(R/'firmware/dist/revB3-firmware.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in O.iterdir():z.write(p,p.name)
print('Packaged',len(manifest['sha256']),'images; flash offset/file mapping verified')
