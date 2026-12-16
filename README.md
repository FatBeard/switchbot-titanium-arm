# SwitchBot Bot titanium arm

A titanium (TC4, SLM) replacement push-and-pull-notch arm for the original battery SwitchBot Bot.

<img src="images/installed.jpg" width="420" alt="Titanium arm installed in a SwitchBot Bot on a light switch">

| As delivered (front) | As delivered (back) | Lining up with the D-shaped shaft | Fitted to the shaft |
|---|---|---|---|
| <img src="images/delivered.jpg" width="160" alt="Titanium arm, front face"> | <img src="images/delivered-back.jpg" width="160" alt="Titanium arm, back face"> | <img src="images/shaft-fit.jpg" width="200" alt="Arm next to the gearmotor's D-shaped output shaft"> | <img src="images/installed-angle.jpg" width="170" alt="Arm fitted on the shaft, gearmotor lifted out of the Bot"> |

<details><summary>CAD preview</summary>

![CAD preview](cad/preview.svg)

</details>

## Status

4 arms were printed in TC4 by JLC3DP in one batch. All 4 fit the Bot's shaft snugly, needed no collar or spacer, and work.

## Specs

- 17.4 x 12.2 x 3.95 mm, 0.69 cm3
- D socket: 3.05 mm round, 2.55 mm flat-to-curve; fits a shaft measured at 3.00 / 2.50 mm
- Pull notch with 0.45 mm entrance
- File: `cad/arm_notched_collarless_metal_v3.step` (the exact file ordered)

## How to order

SLM (Metal), Titanium TC4, Silver Gray, no finish, no thread, about 5 days. Full settings: [docs/ordering-jlc3dp.md](docs/ordering-jlc3dp.md).

## Fit warning

> **The snug fit is not guaranteed.** Designed clearance is only 0.025 mm per side, while JLC3DP's general TC4 tolerance is +/-0.3 mm and SLM surfaces are rough. 4 of 4 fitting from one batch is one data point. Another batch may be too tight or too loose. Do not force the arm on; order several. See [docs/fit-and-tolerance.md](docs/fit-and-tolerance.md).

## Installation

Remove the battery, line up the arm's flat with the shaft's flat, and press on gently while supporting the hub. Then test it moving with no load.
<!-- TODO(user): add steps specific to your unit. -->

## Rebuild from source

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
# download source/2507_push_arm_pickup.stp, see source/README.md
.venv/bin/python scripts/build_all.py
```

The build writes to `build/` and checks the result is geometrically identical to `cad/`.

## Credits and licence

Geometry derives from Alumania's work; see [NOTICE.md](NOTICE.md). Commercial use is banned by the original author. This project is not affiliated with SwitchBot. MIT applies only to the scripts and docs.

## Disclaimer

No warranty; use at your own risk. As the original author says, no responsibility is accepted for defects arising from repairs or modifications made with this data.
