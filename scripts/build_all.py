"""Run the full build chain, then check the result is geometrically identical to cad/.

SHA-256 is not compared: the STEP header contains a timestamp.
"""
import subprocess, sys
from pathlib import Path
import cadquery as cq

ROOT = Path(__file__).resolve().parent.parent
for script in ('build_v2_metal_fit.py', 'build_v3_collarless.py'):
    subprocess.run([sys.executable, str(ROOT / 'scripts' / script)], check=True)

built = cq.importers.importStep(str(ROOT / 'build/v3/arm_notched_collarless_metal_v3.step')).val()
ordered = cq.importers.importStep(str(ROOT / 'cad/arm_notched_collarless_metal_v3.step')).val()
d1, d2 = built.cut(ordered).Volume(), ordered.cut(built).Volume()
b1, b2 = built.BoundingBox(), ordered.BoundingBox()
bbox_ok = all(abs(getattr(b1, a) - getattr(b2, a)) < 1e-5 for a in ('xmin', 'xmax', 'ymin', 'ymax', 'zmin', 'zmax'))
print(f'built-ordered volume={d1:.3e}  ordered-built volume={d2:.3e}  bbox_match={bbox_ok}')
assert d1 < 1e-6 and d2 < 1e-6 and bbox_ok, 'Rebuilt arm differs from cad/ (the ordered file)'
print('OK: rebuilt arm is geometrically identical to cad/arm_notched_collarless_metal_v3.step')
