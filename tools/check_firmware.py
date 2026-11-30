"""Verify B.3 binary/source provenance and flash offsets; no physical flash claim."""
import hashlib,json
from pathlib import Path
from zipfile import ZipFile
R=Path(__file__).resolve().parents[1];O=R/'firmware/dist/revB3'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((O/'manifest.json').read_text())
assert m['chip']=='esp32s3'
assert m['flash_files']=={'0x0':'bootloader.bin','0x8000':'partitions.bin','0x10000':'firmware.bin'}
assert m['flash_settings']=={'flash_mode':'dio','flash_size':'8MB','flash_freq':'80m'}
for name,digest in m['source_sha256'].items():assert sha(R/name)==digest,name
for name,digest in m['sha256'].items():assert sha(O/name)==digest,name
with ZipFile(R/'firmware/dist/revB3-firmware.zip') as z:
 assert set(z.namelist())=={p.name for p in O.iterdir() if p.is_file()}
 for name in z.namelist():assert z.read(name)==(O/name).read_bytes(),name
print('PASS B.3 current source hashes, binary hashes, flash settings/offsets and firmware ZIP.')
