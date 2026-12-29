# Process rules: fused filament 3D printing (FDM)

Use this set for parts made on a desktop filament printer. Starting values assume a 0.4 mm nozzle, 0.2 mm layers, PLA or PETG. Each value carries a tag explained in `../sources.md`; none outranks a measurement from the user's own printer.

The weak direction of this process (rule ST4) is across the layers: a print has roughly a third to a half of its in-plane strength when layers are pulled apart or bent across.

## Orientation and material

- **FDM1** {concept} Each part has a stated build orientation, chosen by comparing candidates on load direction against layers, overhanging area, accuracy of fit faces, bed contact and height.
- **FDM2** {concept} No snap arm, thin peg, hook, slender post or boss in tension is oriented so that its load pulls layers apart or bends across them.
- **FDM3** {concept} Each part fits the build volume in its orientation with real margin, or a split is planned with its plane and its rejoining method.
- **FDM4** {concept} The filament suits the temperature, load duration and flexing the part will see.
- **FDM5** {concept} Which face is down and what overhangs have been computed from the geometry, not asserted.

## Walls and features

- **FDM6** {structure} Standing walls are at least 0.8 mm; walls that are handled or lightly loaded 1.2 to 1.6 mm; enclosure walls 2.0 to 2.4 mm; thin walls are whole numbers of line widths.
- **FDM7** {structure} Floors and roofs are at least 4 to 5 layers thick.
- **FDM8** {structure} No feature is under about 0.6 mm; pins are at least 1 mm, and upright pins under about 2.5 mm are not relied on.
- **FDM9** {structure} Solid sections over about 5 mm thick are deliberate load paths; ribs are about as thick as the wall.

## Overhangs and support

- **FDM10** {structure} Every downward face is within 45 degrees of vertical, or has been resolved in this order: reorient, change local geometry, accept support away from fit surfaces, split.
- **FDM11** {structure} Bridges are under about 10 mm, or under about 25 mm where the underside is neither a fit nor a visible face.
- **FDM12** {structure} Horizontal holes over about 5 to 6 mm are teardropped or otherwise roofed, without spoiling a bore that must locate on its full circle.
- **FDM13** {structure} No closed cavity has a flat ceiling, and no fit pocket needs support inside it.
- **FDM14** {structure} Wherever an opening was taken to an edge to avoid an overhang, the material left on each side has been checked under rule ST15.
- **FDM15** {structure} A flat face sits on the bed; a solid footprint longer than about 120 to 150 mm, or with sharp bed corners, has been treated for warp.

## Fits, threads and strength in this process

- **FDM16** {structure} Stack-ups use about plus or minus 0.2 mm per printed dimension, 0.3 mm for large or height dimensions, unless measured, and holes are taken as printing 0.1 to 0.2 mm small.
- **FDM17** {structure} Each clearance starts from the table below for its fit class, is stated per side and as drawn, and is marked measured or assumed.
- **FDM18** {structure} Hole compensation and fit allowance are applied separately, with the arithmetic shown.
- **FDM19** {structure} Threads: a plain pilot only for light joints opened rarely, with engagement of 2 to 2.5 screw diameters; an insert, captive nut or through bolt otherwise; insert holes sized from the insert maker's data.
- **FDM20** {structure} Snap arms lie in the layer plane, and their root strain is within the printed allowables below.
- **FDM21** {structure} Stresses are within the printed design allowables below, halved again for any load across layers.
- **FDM22** {structure} Any split passes through thick material, gives each piece a good bed face, and rejoins with two or more locating features.

## Detail

- **FDM23** {detail} Edges that touch the bed have a 45 degree chamfer of about 0.5 mm, and no fit feature sits unadjusted in the first few millimetres above the bed.
- **FDM24** {detail} Blends on downward-facing edges are chamfers or cones, not fillets; blends on loaded inside corners are at least 0.5 to 1 mm; no blend is smaller than a line width.
- **FDM25** {detail} Text is engraved at least 0.4 to 0.6 mm deep with strokes of about 1 mm; nothing is raised on the bed face.
- **FDM26** {detail} Convex edges sharper than 45 degrees of material are blunted.

## Before printing

- **FDM27** {release} Overhangs, bridges, floating regions and horizontal holes have been re-checked on the final geometry in the stated orientation, and the part has been sliced and stepped through if a slicer is available.
- **FDM28** {release} Test pieces for the physical test list are cut from the real model and will print in the same material, settings and orientation as the part.
- **FDM29** {release} Each part is delivered with its bed face named, where support is and is not allowed, the material assumed, and its mass and print time.

## Supporting material

### Orientation

Orientation decides strength, support, accuracy and stability at once, and they often pull in different directions. For functional parts strength comes first. Compare each large flat face down, plus upside down and on its side. Holes are roundest with a vertical axis. Curves in the bed plane print smoothly; curves up the print show steps. After any reorientation, re-check every fit. Typical good choices: boxes with the cavity opening upward; lids outer face down; flat panels with many openings flat on the bed.

### Overhangs

Angle convention: the tilt of a downward-facing surface away from vertical. A vertical wall is 0 degrees; a flat ceiling is 90. The 45 degree limit is a conservative convention `[guide]`. Bridge figures: 5 to 10 mm clean in guides `[guide]`, 20 to 25 mm acceptable on real machines `[single]`. A cantilevered ledge is not a bridge. A teardrop has flanks tangent to the circle at 45 degrees meeting 1.414 x radius above the axis, pointing up in the print orientation `[practice]`.

| As first drawn | Fix |
|---|---|
| Flat ceiling over a gap | Print upside down so the gap opens upward |
| Ledge sticking out sideways | 45 degree underside, or flip so it sits on the bed |
| Seat that must be flat | Ask if a 45 degree seat will do; otherwise short bridged tabs |
| Hole through a vertical wall | Teardrop or peaked roof |
| Opening in a vertical wall | Open it to the top edge, or arch it |
| Blind recess on a downward face | Make it a through cut, or delete it |
| Boss hanging off a wall | 45 degree cone underneath |

Function comes first: do not alter a mating face, a locating bore or a sealing face to fix an overhang without saying so.

### Edges

| Edge | Treatment | Why |
|---|---|---|
| Touching the bed | 45 degree chamfer, about 0.5 mm | Absorbs first-layer flare; a fillet here starts as an overhang |
| Downward-facing | Chamfer or cone | Holds a constant printable angle |
| Loaded inside corner | Fillet, 0.5 to 1 mm or more | A sharp inside corner starts cracks along layers |
| Vertical edges | Round them in the outline | Free and exact |
| Top edges | Small chamfer, or fillet up to 2 to 3 mm | Larger top fillets show layer steps |

### Starting clearances

Per side, as drawn, before hole compensation. `[practice]` unless tagged. Every value is a starting point for a gauge.

| Fit class | Per side | Typical use |
|---|---|---|
| Press | 0 to 0.1 mm | Locating peg, bearing pocket. Very printer-dependent |
| Snug, holds by friction | 0.1 to 0.15 mm | Lid that stays on by itself |
| Sliding | 0.15 to 0.25 mm | Board in rails, plate in a groove |
| Drop-in | 0.25 to 0.4 mm | Component that must drop in with no force |
| Board edge to wall | 0.4 to 0.5 mm | More if the wall does not locate the board |
| Long perimeters (over about 80 mm) | 0.4 to 0.8 mm | Lid over a box `[single]` |
| Running | at least 0.2 to 0.3 mm at every position | Hinges, sliders |
| Printed together in place | at least 0.3 to 0.4 mm | Below this they fuse |
| Shaft turning in a printed hole | 0.5 mm or more | |

Compensation arithmetic, written out: M5 bolt, static clearance fit; need about 0.15 mm per side after printing, so 5.3 mm; holes print about 0.2 mm small, so draw 5.5 mm. Under clips, allow measured thickness plus 0.2 to 0.3 mm. Paint adds roughly 0.05 to 0.15 mm per surface. A heat-set insert shrinks the bore a peg must enter.

### Threads in printed plastic

| Method | Use when | Notes |
|---|---|---|
| Screw into a plain pilot hole | Light load, opened rarely | Strips after several cycles |
| Heat-set brass insert | Opened often, or needs clamp force | Hole from the maker's datasheet; depth = insert + 1 mm; wall around it 1.6 to 2 mm |
| Captive nut | No insert on hand | Pocket = across-flats + 0.2 mm, depth = thickness + 0.2 mm |
| Through bolt and nut | Highest strength | Needs access to both sides |

Pilot holes for thread-forming: start near 0.8 to 0.85 x thread diameter and test a ladder of sizes if the joint matters `[practice]`, low confidence. Typical M3 inserts want about 4.0 to 4.2 mm, but sizes vary by brand. An insert pulled from the side it was installed relies on the plastic alone; where pull-out matters, install it from the far side.

### Strength

Approximate, for a first estimate. `[practice]`

| | PLA | PETG | ABS |
|---|---|---|---|
| Modulus, MPa | 2500 to 3500 | about 2000 | about 2100 |
| Short-term strength along layers, MPa | 40 to 60 | 40 to 50 | 30 to 40 |
| Softens from | 50 to 55 C | about 70 C | about 90 C |

Design allowables as starting points: short-term load along layers, half the short-term strength; sustained load, about a fifth (8 to 12 MPa) `[single]`; shock or repeated load, a further factor of 2 to 3.

Snap strain for an arm bending along its layers, used a few times: PLA 1 to 1.5 %, PETG 2 to 2.5 %, ABS about 2 %; for repeated use about 60 % of that. Derived from moulded data, not measured; low confidence. PLA is a poor snap material.

### Material

| Material | Use for | Watch |
|---|---|---|
| PLA | Indoor parts, fit checks, shells, jigs | Softens in cars and sun; creeps; brittle in snaps |
| PETG | Loaded parts, snaps, mild heat, damp | Still creeps under a sustained hold |
| ABS / ASA | Heat to about 90 C; ASA outdoors | Warps; wants an enclosed printer |
| TPU | Feet, bumpers, gaskets | Walls at least 1.2 mm |
| Nylon, PC | Tough, hot | Moisture, warp |

### Warp, cost and splitting

Warp is worst for long solid footprints, sharp bed corners and high-shrink materials: round bed-outline corners generously, break a large footprint into a frame, keep heavy sections off the first layers.

Lean structure: open the middle of a floor into a ring or frame; follow a cavity with a constant wall; put material at corners and along load lines. Windows only save plastic in wide faces. Lower infill hollows a solid better than hand-carving.

Splits rejoin with plugs, loose dowels, dovetails or a screwed flange. One round pin lets a joint spin. Starting sizes: connectors 5, 8 or 10 to 12 mm by face size; depth 0.6 to 1 x size; 0.15 to 0.25 mm per side; 1.6 to 2 mm of solid around each pocket `[single]`.

### Test pieces

A slice is cut from the real model around one interface, with 2 to 3 mm of surrounding wall and every feature that affects the fit. A gauge is a row of stepped clearances (0.10 to 0.30 mm per side) against a nominal peg, one variable per gauge, round and flat fits gauged separately. No support may touch a surface under test. Put all test pieces on one plate.
