# Removable insulated cover for a garage door

A removable, three-panel PIR cover that closes a recessed sectional garage door from the outside, with a Venice-style flood barrier in front of its lower part. Designed to be built by one person on a garage floor, with no fixings in the floor, lintel or reveal.

*Habillage isolant amovible de porte de garage — le guide de fabrication existe aussi en français (voir `docs/`).*

![Fitting sequence](drawings/en/ikea_H_fitting.png)

## What it is

- **Three interlocking panels**, 967 × 2080 × 160 mm each: PIR 160 mm (R 7.25) in a timber frame, with a 3 mm aluminium composite facing on the outside.
- **Tongue and groove joints:** an aluminium tube on the middle panel slides into a built-up groove in each side panel. Three draw latches per joint keep it closed. No router needed.
- **Sealing:** hollow EPDM bulb seals on the sides, the top and the bottom. The facings overlap the facade by 30 mm.
- **Flood barrier:** two thin aluminium U rails on the facade and two rows of 20 mm HDPE planks resting against the cover, good for about 30 cm of water. The bottom row stays in all year and holds the cover in place.
- **Reference opening:** 2965 × 2120 mm (a Ryterna 276.5 × 202 cm sectional door plus 10 cm on each side and on top), 200 mm deep. Measure your own opening and adapt.

## Repository layout

| Path | Contents |
| --- | --- |
| `docs/Garage door cover - DIY build guide.pdf` | Full build guide in English: measurements, bill of materials, tools, cutting list, steps A–I, fitting, flood barrier, use and maintenance |
| `docs/Habillage isolant porte de garage - Guide de fabrication.pdf` | The same guide in French, written for craftsmen asked to quote or build it |
| `drawings/en/`, `drawings/fr/` | IKEA-style assembly drawings, one per build stage |
| `cad/garage_door_cover.scad` | Parametric OpenSCAD model: assembly, fitting, exploded, section and cut-plan views, with the cut list printed in the console |
| `cad/ikea.py`, `cad/ikea_fr.py` | Scripts that generate the English and French assembly drawings (matplotlib) |

## Using the model

Open `cad/garage_door_cover.scad` in OpenSCAD 2021.01 or later. Set the door size and the margins (`extra_left`, `extra_right`, `extra_top`), then choose a view with `mode` (`assembly`, `fitting`, `exploded`, `section`, `cutplan`, `facings`, `panel`). The console prints panel sizes, PIR core sizes, board count and the facing pieces.

> **Note:** the model still shows the earlier routed grooves and threshold clamps. The built-up grooves and the flood barrier are described in the guide; follow the guide where the two differ.

## Status

Design and documentation complete; not yet built. Feedback, photos of builds and corrections are welcome as issues or pull requests.

## Disclaimer

This is a personal project shared as is, without any warranty. The flood barrier is sized for about 30 cm of water and transfers the load through the cover to the facade and the garage door; check your own door, facade and threshold before relying on it. Prices and products mentioned were current in Belgium in December 2026.

## License

© 2026 Raimondo Giammanco

- **Documentation and drawings** (`docs/`, `drawings/`): [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/). You may copy, adapt and use them, including commercially, as long as you credit the author, link the license, indicate changes and share modified versions under the same license.
- **OpenSCAD model and scripts** (`cad/`): [CERN Open Hardware Licence Version 2 – Weakly Reciprocal (CERN-OHL-W v2)](https://ohwr.org/cern_ohl_w_v2.txt). Changes to these source files must be shared under the same licence; designs that only use them may be licensed as you wish.

Suggested attribution: *"Removable insulated garage door cover" by Raimondo Giammanco, CC BY-SA 4.0.*

The full licence texts are in `LICENSE-CC-BY-SA-4.0` and `cad/LICENSE` (CERN-OHL-W-2.0).
# externaldoor
