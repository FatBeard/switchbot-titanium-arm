# Fit and tolerance

**The 4-of-4 fit is one data point, not a guarantee.**

## Designed clearance

- Socket: 3.05 mm across the round side, 2.55 mm flat to opposite curve.
- Measured shaft: 3.00 / 2.50 mm.
- Clearance: **0.025 mm per side (0.05 mm total)**.

## Why it is fragile

- JLC3DP publishes **+/-0.3 mm** as its general tolerance for TC4 parts under 100 mm (https://jlc3dp.com/help/article/titanium-tc4), about 6x the designed clearance.
- SLM parts are rough as printed, roughly Ra 5-15 um. Small holes tend to come out undersized, depending on build orientation, supports, machine and powder batch.
- Parts from one build share those conditions, which is why all 4 matched. A different batch could be too tight to fit, or loose enough to slip.

## What to do

- Do not force the arm onto the shaft.
- Tight: carefully dress the bore or flat with a fine needle file or reamer.
- Loose: a drop of thread-locker, or a larger socket design, may be needed.
- Order several parts.

## Please report results

Open a GitHub issue with: batch/order date, whether it fit, and caliper measurements of the shaft and socket.
