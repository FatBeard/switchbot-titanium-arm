"""Step 2: remove only the projecting collar from the V2 arm, giving V3 (the part that was ordered).

Input : build/v2/arm_with_notch_metal_fit_v2.step (from build_v2_metal_fit.py)
Output: build/v3/arm_notched_collarless_metal_v3.{step,stl}, validation.json, preview.svg
Never writes to cad/: the committed cad/ STEP is the exact file ordered from JLC3DP.
"""
from pathlib import Path
import hashlib, json, sys
import cadquery as cq
import trimesh
from OCP.BRepAdaptor import BRepAdaptor_Surface

ROOT = Path(__file__).resolve().parent.parent
V2 = ROOT / 'build' / 'v2' / 'arm_with_notch_metal_fit_v2.step'
OUT = ROOT / 'build' / 'v3'
if not V2.exists():
    sys.exit(f'Missing {V2}. Run scripts/build_v2_metal_fit.py first (or scripts/build_all.py).')
OUT.mkdir(parents=True, exist_ok=True)

source = cq.importers.importStep(str(V2)).val()
# V2 is in print coordinates: flat face at Z=0, body top at Z=3.95.
# The 3.95 mm cut height removes the 1.85 mm collar above the body (5.8 - 1.85 = 3.95).
keep = cq.Workplane('XY').box(50, 50, 3.95, centered=(False, False, False)).val().translate((-10, -10, 0))
arm = source.intersect(keep).clean()
assert arm.isValid() and len(arm.Solids()) == 1
name = 'arm_notched_collarless_metal_v3'
for ext in ('step', 'stl'):
    cq.exporters.export(arm, str(OUT / (name + '.' + ext)), tolerance=0.002, angularTolerance=0.03)
s = cq.importers.importStep(str(OUT / (name + '.step'))).val()
assert s.isValid() and len(s.Solids()) == 1
assert s.cut(arm).Volume() < 1e-6 and arm.cut(s).Volume() < 1e-6
assert s.cut(source).Volume() < 1e-6
removed = source.cut(s); assert removed.Volume() > 0
assert removed.BoundingBox().zmin >= 3.95 - 1e-6
bb = s.BoundingBox(); dims = [bb.xlen, bb.ylen, bb.zlen]
assert all(abs(a - b) < 1e-5 for a, b in zip(dims, [12.2, 17.4, 3.95]))
assert 'SI_UNIT(.MILLI.,.METRE.)' in (OUT / (name + '.step')).read_text()
# Shaft axis from V2's circular bore (R = 1.525 mm), in its translated coordinates.
bore = None
for f in s.Faces():
    if f.geomType() == 'CYLINDER':
        cy = BRepAdaptor_Surface(f.wrapped).Cylinder()
        if abs(cy.Radius() - 1.525) < 1e-8: bore = cy
assert bore is not None
loc = bore.Location(); cx, cy = loc.X(), loc.Y()
flat = cx - 1.025  # D-socket flat, 2.55 mm flat-to-curve
assert any(f.geomType() == 'PLANE' and abs(f.Center().x - flat) < 1e-7 and f.Area() > 8 for f in s.Faces())
# Measured shaft (3.00 / 2.50 mm) must not touch the socket; clearance 0.025 mm per side.
shaft = cq.Solid.makeCylinder(1.5, 9.6, cq.Vector(cx, cy, 0)).intersect(cq.Workplane('XY').box(10, 10, 9.6, centered=(False, True, False)).val().translate((cx - 1, cy, 0)))
assert s.intersect(shaft).Volume() < 1e-6 and s.distance(shaft) > 0.0249
mesh = trimesh.load_mesh(OUT / (name + '.stl'))
assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume > 0
assert max(mesh.extents) < 180

report = {'filename': name + '.step', 'sha256': hashlib.sha256((OUT / (name + '.step')).read_bytes()).hexdigest(),
 'overall_mm': dims, 'volume_mm3': s.Volume(), 'body_and_socket_length_mm': 3.95,
 'socket_diameter_mm': 3.05, 'socket_flat_to_curve_mm': 2.55, 'removed_collar_height_mm': 1.85,
 'removed_volume_mm3': removed.Volume(), 'notch_unchanged': True,
 'checks': ['valid single solid', 'STEP roundtrip', 'mm units', 'watertight consistently wound mesh', 'only geometry above body removed', 'nominal shaft clearance'],
 'status': 'Collarless prototype for JLC review. Housing support/spacing must be restored and physically checked; separate collar not included.'}
(OUT / 'validation.json').write_text(json.dumps(report, indent=2))
cq.exporters.export(s, str(OUT / 'preview.svg'), opt={'width': 800, 'height': 550, 'projectionDir': (0.4, -1, 1.5), 'showAxes': False, 'showHidden': False})
print(json.dumps(report, indent=2))
