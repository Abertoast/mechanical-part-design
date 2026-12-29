# General rules: loads, structure and junctions

Applies to every part. A part that "carries no load" is still handled, dropped, plugged into and leaned on: handling is a load.

## Loads and load path

- **ST1** {concept} Each load is stated as a number with a direction and a duration, including handling and foreseeable misuse.
- **ST2** {concept} The load path is traced from where each load enters to where it leaves, and at every joint the feature that carries it is named.
- **ST3** {concept} The weakest link on each path is identified, including whatever the part is fixed to.
- **ST4** {concept} The material's weak direction or weak zone, as the process rule set defines it, does not lie across the main stress in any loaded feature.
- **ST5** {structure} Each loaded section is sized for stiffness first and strength second, against a stated allowable, and a hand estimate accompanies any computed or simulated result.
- **ST6** {structure} Sustained load, temperature and repeated loading are allowed for with the material's long-term properties, not its short-term strength.

## Shape

- **ST7** {structure} Stiffness comes from shape (a rim, rib, flange, curve or closed section), not from solid thickness.
- **ST8** {structure} Wall thickness is as uniform as function allows, and every change of thickness is gradual.
- **ST9** {structure} Load passes through solid material: there is material directly under every seat, pad and anchor.
- **ST10** {structure} Every anchor point is stronger than the wall it is set in, or spreads its load over a larger area.
- **ST11** {structure} Holes and cut-outs keep a stated margin from edges and from each other, sized to the load they pass.
- **ST12** {structure} No loaded member narrows abruptly between two larger features.

## Slender features and what cuts leave behind

- **ST13** {structure} Every free-standing, thin, tall or one-side-attached feature is listed with its purpose and what supports it; one with no purpose has been removed or merged.
- **ST14** {structure} Every feature that is free at one end and taller than about five times its thinnest dimension is tied, merged, thickened or justified by a root calculation at handling load.
- **ST15** {structure} For every pair of neighbouring cuts, and every cut next to an edge, the width, thickness and free height of the material left between them have been computed and are sound.

## Junctions

- **ST16** {structure} Room is reserved for a blend at every inside corner on a load path and at the root of every boss, post, rib, arm and tab: no neighbouring part or feature occupies that space.
- **ST17** {detail} Every inside corner on a load path, and the root of every boss, post, rib, arm and tab, is blended with a radius or a taper whose size is stated against the wall it joins.
- **ST18** {detail} No blend, chamfer or edge treatment has removed material from a seat, a mating face, a sealing face or a minimum section; sections and fits touched by detailing have been re-measured.
- **ST19** {detail} Outside edges that are handled, or that meet cables, seals, fabric or skin, are broken.

## Before making

- **ST20** {release} A risk line exists for each part and joint: how it could fail, what would cause it, what prevents it, ranked by consequence first and likelihood second.
- **ST21** {release} Every strength or stiffness claim that matters is on the physical test list with the load to apply.

## Supporting material

**Why blends.** Stress concentrates at a sharp inside corner; in brittle or layered materials that is where cracks start. A radius spreads it. As a starting point, use a radius of a quarter to a half of the thinner wall at a static junction, and as much as there is room for at a root that flexes. The process rule set may set a lower limit or a preferred form (a radius, a chamfer or a cone). A blend that is too small to be made is no blend.

**Root check for a slender feature.** Treat it as a cantilever with a sideways force at its free end. For a rectangular section of width b and thickness t bending about the thin direction, root stress per newton = 6 x height / (b x t^2). Compare with the allowable in the direction the process makes weak.

**Reasoning order for a loaded part.** State the load; trace the path; find the weakest link (often a tape, a screw in soft board or a magnet, not the part); align the material's strong direction with the main stress; size by stiffness, then strength; allow for time and heat; report the result with its criterion. A safety factor means nothing without saying against what: yield, a deflection limit, a creep allowable.

How a part is mounted sets the load case: resting on its support puts fasteners in shear; hanging from them pulls them out of the material, which is weaker and needs more fasteners, more engagement and more edge distance.

**Quick formulas.** Forces in N, lengths in mm, stress and modulus in MPa.

- Rectangle b x h: I = b h^3 / 12; outer fibre distance c = h / 2
- Solid round, diameter d: I = pi d^4 / 64; c = d / 2
- Tube, outer D, inner d: I = pi (D^4 - d^4) / 64

| Case | Peak stress | Deflection |
|---|---|---|
| Cantilever, load F at the tip, length L | F L c / I | F L^3 / (3 E I) |
| Cantilever, uniform load w per mm | w L^2 c / (2 I) | w L^4 / (8 E I) |
| Supported both ends, load F at centre | F L c / (4 I) | F L^3 / (48 E I) |
| Supported both ends, uniform load | w L^2 c / (8 I) | 5 w L^4 / (384 E I) |

Axial stress = F / A. Bearing stress under a bolt = F / (bolt diameter x wall thickness). Hoop stress in a thin ring under internal pressure = pressure x radius / wall. A hole in a plate under tension roughly triples the local stress; a sharp inside corner does similar. Stiffness goes with the cube of thickness, so a rim or rib adds far more than uniform thickening.

These assume small deflection. If the answer is a deflection comparable to the thickness, the formula no longer applies and the part is too flexible anyway.

**Sanity checks.** A hand estimate and a computed result should agree within about 20 %. A passed stress check with a large deflection is not a pass. A stress peak at a sharp corner in a simulation is an artefact of the corner: add the real blend and read the stress there. A simulation that treats the material as uniform does not represent a directional material; say so.

Material properties and design allowables come from the process rule set or the material's datasheet.
