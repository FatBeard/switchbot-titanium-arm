# Design history

1. **Original:** alumania's `2507_push_arm_pickup.stp` (in `source/`). This is their arm with the T-shaped pull notch (0.45 mm entrance), a D-socket of 3.00 mm / 2.40 mm flat-to-curve, and a projecting shaft collar. Overall 12.2 x 17.4 x 5.8 mm.
2. **V2, socket enlarged:** the D-socket is enlarged to 3.05 / 2.55 mm, giving 0.025 mm of clearance per side on a shaft measured at 3.00 / 2.50 mm. Nothing else changed. Script: `scripts/build_v2_metal_fit.py`.
3. **V3, collar removed:** the 1.85 mm projecting collar is cut off, leaving 12.2 x 17.4 x 3.95 mm. The outline and notch are unchanged. This is the part ordered in TC4 (`cad/`). Script: `scripts/build_v3_collarless.py`.

On the original, the collar sits in a recess in the housing. Removing it was expected to need a spacer to hold the arm in place along the shaft, but in use the arm stayed put without a collar or spacer.
