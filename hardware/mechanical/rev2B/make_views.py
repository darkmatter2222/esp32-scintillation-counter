"""Export CAD layers, check rigid motion, and render the engineering views."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import subprocess
import sys
here = Path(__file__).resolve().parent
build = Path(sys.argv[1]).resolve()
build.mkdir(parents=True, exist_ok=True)
parts = 'carrier cup plate hood spring caps can crystal window sipm analog digital sleeve pad'.split()
jobs = [(n, cut) for n in parts for cut in ('full', 'cut')]
jobs += [(n, 'detail') for n in ('carrier', 'hood', 'spring', 'sleeve', 'caps')]
def export(job):
    name, cut = job
    mode = 'detail' if cut == 'detail' else 'view'
    filename = name + ('' if cut == 'full' else '-' + cut) + '.stl'
    subprocess.run(['openscad', '--export-format', 'binstl', '-o', str(build/filename),
                    '-D', f'part="{mode}"', '-D', f'item="{name}"',
                    '-D', 'section='+str(cut == 'cut').lower(), str(here/'view-parts.scad')], check=True)
with ThreadPoolExecutor(4) as pool:
    list(pool.map(export, jobs))
subprocess.run(['/usr/bin/python3', str(here/'footprints.py'), str(build)], check=True)
subprocess.run(['blender', '-b', '--python-exit-code', '1', '-P', str(here.parents[2]/'verification/rev2B/motion.py'), '--', str(build)], check=True)
subprocess.run(['blender', '-b', '--python-exit-code', '1', '-P', str(here/'render.py'), '--',
                'installed', 'frame', 'xray', 'rear', 'section', 'spring', 'detail', 'side', 'outside'],
               env=dict(os.environ, VIEW_MESHES=str(build), VIEW_OUTPUT=str(build/'renders')), check=True)
