"""Step 1: V2 notched arm with the D-socket enlarged to fit the measured shaft.

Input : source/2507_push_arm_pickup.stp (Alumania; download separately, see source/README.md)
Output: build/v2/arm_with_notch_metal_fit_v2.{step,stl}, audit json, preview svg
Run from anywhere; paths are relative to the repo root.
"""
from pathlib import Path
import hashlib, json, sys
import cadquery as cq
import trimesh
from OCP.BRepAdaptor import BRepAdaptor_Surface

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'source' / '2507_push_arm_pickup.stp'
OUT = ROOT / 'build' / 'v2'
if not SRC.exists():
    sys.exit(f'Missing {SRC}. Download 2507_push_arm_pickup.stp from Alumania (see source/README.md).')
OUT.mkdir(parents=True, exist_ok=True)

# D-shaped socket. Measured shaft: 3.00 mm round diameter, 2.50 mm flat-to-opposite-curve.
# Socket: R = 1.525 (3.05 mm diameter) and flat plane at x = R - 2.55 = -1.025
# (2.55 mm flat-to-curve). Clearance is therefore 0.025 mm per side (0.05 mm total).
R = 1.525
FLAT = R - 2.55  # -1.025


def d_shape(radius, flat, z, height):
    return cq.Solid.makeCylinder(radius, height, cq.Vector(0, 0, z)).intersect(
        cq.Workplane('XY').box(10, 10, height, centered=(False, True, False)).val().translate((flat, 0, z)))


source = cq.importers.importStep(str(SRC)).val().rotate((0, 0, 0), (1, 0, 0), 90)
cutter = d_shape(R, FLAT, -1, 8)
arm = source.cut(cutter).clean()
b = source.BoundingBox(); shift = (-b.xmin, -b.ymin, -b.zmin)
placed = arm.translate(shift)
name = 'arm_with_notch_metal_fit_v2'
for ext in ['step', 'stl']:
    cq.exporters.export(placed, str(OUT / (name + '.' + ext)), tolerance=0.002, angularTolerance=0.03)

# Validate the exported file, not merely the in-memory model.
s = cq.importers.importStep(str(OUT / (name + '.step'))).val().translate(tuple(-x for x in shift))
assert s.isValid() and len(s.Solids()) == 1
assert s.cut(arm).Volume() < 1e-6 and arm.cut(s).Volume() < 1e-6
assert s.cut(source).Volume() < 1e-6
assert source.cut(s).cut(cutter).Volume() < 1e-6
bb = s.BoundingBox(); dims = [bb.xlen, bb.ylen, bb.zlen]
assert all(abs(a - b) < 1e-5 for a, b in zip(dims, [12.2, 17.4, 5.8]))
shaft = d_shape(1.5, -1.0, 0, 9.6)  # measured shaft 3.00 / 2.50 mm
assert s.intersect(shaft).Volume() < 1e-6
assert s.distance(shaft) > 0.0249
cyls = [BRepAdaptor_Surface(f.wrapped).Cylinder() for f in s.Faces() if f.geomType() == 'CYLINDER']
assert any(abs(c.Radius() - R) < 1e-8 for c in cyls)
assert any(f.geomType() == 'PLANE' and abs(f.Center().x - FLAT) < 1e-8 and f.Area() > 10 for f in s.Faces())
mesh = trimesh.load_mesh(OUT / (name + '.stl'))
assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume > 0

report = {'filename': name + '.step', 'sha256': hashlib.sha256((OUT / (name + '.step')).read_bytes()).hexdigest(),
 'units': 'mm', 'overall_mm': dims, 'volume_mm3': s.Volume(), 'bore_diameter_mm': 2 * R,
 'bore_flat_to_curve_mm': 2.55, 'measured_shaft_diameter_mm': 3.0, 'measured_shaft_flat_to_curve_mm': 2.5,
 'nominal_minimum_shaft_clearance_mm': s.distance(shaft), 'minimum_collar_wall_mm': 2.225 - R,
 'checks': ['valid single solid', 'STEP roundtrip equality', 'watertight consistently wound STL', 'outer bounds unchanged', 'all changes confined to socket', 'measured shaft clears model'],
 'status': 'Nominal clearance prototype. No manufacturing tolerance or physical fit approval implied.'}
(OUT / (name + '_audit.json')).write_text(json.dumps(report, indent=2))
cq.exporters.export(placed, str(OUT / (name + '_preview.svg')), opt={'width': 800, 'height': 550, 'projectionDir': (0.4, -1, 1.5), 'showAxes': False, 'showHidden': False})
print(json.dumps(report, indent=2))
