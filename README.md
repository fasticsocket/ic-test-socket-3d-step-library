# IC Test Socket 3D STEP & Keep-Out Reference Library

Parametric **STEP (AP214)** 3D reference models and dimensioned top-view **PCB keep-out blueprints** for common JEDEC & power IC packages, generated cleanly with FreeCAD OpenCASCADE solid modeling.

Maintained by **Fast IC Socket** ([fasticsocket.com](https://fasticsocket.com/footprints)) — custom IC test sockets for programming, open/short checks, burn-in/HTOL chambers, and 4-wire Kelvin power validation.

> **Engineering Notice:** Models in this repository provide **preliminary mechanical keep-out and actuator envelope guidance** for early PCB layout and fixture planning. Exact probe array coordinates, seating heights, and mounting-hole patterns are always verified against your specific IC package outline drawing (POD) and board Gerber before fabrication.

---

## Included Reference Models (12 Standard Packages)

| Package Code | Pins | Body (mm) | Pitch (mm) | Indicative Keep-Out (mm) | Mounting Holes | STEP File |
|---|---:|---|---|---|---|---|
| QFN-32 (5x5 mm) | 32 | 5.0 x 5.0 | 0.50 | 21.0 x 21.0 | 4x M2 (15.0x15.0) | [`models/qfn-32-5x5mm-0-5mm-pitch-socket.step`](models/qfn-32-5x5mm-0-5mm-pitch-socket.step) |
| QFN-48 (7x7 mm) | 48 | 7.0 x 7.0 | 0.50 | 23.0 x 23.0 | 4x M2 (17.0x17.0) | [`models/qfn-48-7x7mm-0-5mm-pitch-socket.step`](models/qfn-48-7x7mm-0-5mm-pitch-socket.step) |
| QFN-64 (9x9 mm) | 64 | 9.0 x 9.0 | 0.50 | 29.0 x 29.0 | 4x M2.5 (23.0x23.0) | [`models/qfn-64-9x9mm-0-5mm-pitch-socket.step`](models/qfn-64-9x9mm-0-5mm-pitch-socket.step) |
| BGA-144 (10x10 mm) | 144 | 10.0 x 10.0 | 0.80 | 26.0 x 26.0 | 4x M2 (20.0x20.0) | [`models/bga-144-10x10mm-0-8mm-pitch-socket.step`](models/bga-144-10x10mm-0-8mm-pitch-socket.step) |
| BGA-256 (17x17 mm) | 256 | 17.0 x 17.0 | 1.00 | 37.0 x 37.0 | 4x M2.5 (31.0x31.0) | [`models/bga-256-17x17mm-1-0mm-pitch-socket.step`](models/bga-256-17x17mm-1-0mm-pitch-socket.step) |
| BGA-484 (23x23 mm) | 484 | 23.0 x 23.0 | 1.00 | 43.0 x 43.0 | 4x M3 (37.0x37.0) | [`models/bga-484-23x23mm-1-0mm-pitch-socket.step`](models/bga-484-23x23mm-1-0mm-pitch-socket.step) |
| FCBGA-1156 (35x35 mm) | 1156 | 35.0 x 35.0 | 1.00 | 55.0 x 55.0 | 4x M3 (49.0x49.0) | [`models/fcbga-1156-35x35mm-1-0mm-pitch-socket.step`](models/fcbga-1156-35x35mm-1-0mm-pitch-socket.step) |
| WLCSP-36 (3x3 mm) | 36 | 3.0 x 3.0 | 0.40 | 23.0 x 23.0 | 4x M2 (17.0x17.0) | [`models/wlcsp-36-0-4mm-pitch-socket.step`](models/wlcsp-36-0-4mm-pitch-socket.step) |
| TO-247-4L Kelvin | 4 | 16.0 x 21.0 | 2.54 | 38.0 x 43.0 | 4x M3 (32.0x37.0) | [`models/to-247-4l-kelvin-sic-mosfet-socket.step`](models/to-247-4l-kelvin-sic-mosfet-socket.step) |
| TO-247-3L Power | 3 | 16.0 x 21.0 | 5.45 | 38.0 x 43.0 | 4x M3 (32.0x37.0) | [`models/to-247-3l-high-current-power-socket.step`](models/to-247-3l-high-current-power-socket.step) |
| LQFP-64 (10x10 mm) | 64 | 12.0 x 12.0 span | 0.50 | 28.0 x 28.0 | 4x M2 (22.0x22.0) | [`models/lqfp-64-10x10mm-0-5mm-pitch-socket.step`](models/lqfp-64-10x10mm-0-5mm-pitch-socket.step) |
| SOIC-8 150 mil | 8 | 4.9 x 6.0 span | 1.27 | 21.0 x 22.0 | 4x M2 (15.0x16.0) | [`models/soic-8-150mil-1-27mm-pitch-socket.step`](models/soic-8-150mil-1-27mm-pitch-socket.step) |

## Repository Structure

- `models/*.step` — Solid B-Rep STEP AP214 assemblies (base housing, Pin-1 orientation chamfer, IC pocket with corner reliefs, 4x corner PCB mounting holes, and clamshell / screw-down / Kelvin anti-creepage actuator geometry)
- `previews/*.svg` — Dimensioned top-view PCB keep-out blueprints
- `catalog.json` & `catalog.csv` — Machine-readable dimensions, actuation force estimates, and SHA256 hashes
- `generate_step_library.py` — Parametric FreeCAD generator script (`freecadcmd generate_step_library.py`)
- `Fast-IC-Socket-Capability-One-Pager.pdf` — 1-page technical overview & second-source capability sheet

## Interactive Tools & Custom Drawings

- **Online Footprint & STEP Library**: [fasticsocket.com/footprints](https://fasticsocket.com/footprints)
- **Interactive Keep-Out & RFQ Builder**: [fasticsocket.com/specs#rfq-pack-builder](https://fasticsocket.com/specs#rfq-pack-builder)
- **Actuation Force & Stiffener Estimator**: [fasticsocket.com/specs#force-estimator](https://fasticsocket.com/specs#force-estimator)
- **Need a drop-in match for an existing PCB footprint?**: [fasticsocket.com/second-source](https://fasticsocket.com/second-source)
- **Engineering CLI Tools**: [github.com/fasticsocket/ic-test-socket-engineering-tools](https://github.com/fasticsocket/ic-test-socket-engineering-tools)
