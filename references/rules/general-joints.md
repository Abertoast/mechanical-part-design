# General rules: joints and fasteners

## Every joint

- **JN1** {concept} For each joint four things are named: what locates it, what retains or clamps it, what carries the load and in which direction, and how it is assembled and reached.
- **JN2** {concept} Each joint's type suits how often it is opened and whether tools are acceptable.
- **JN3** {concept} Each separate part is justified: it moves relative to the rest, must be a different material, or must be separate for assembly, making or service. Otherwise it is merged into its neighbour.

## Threaded joints

- **JN4** {structure} Each screw's length covers the clamped stack plus full thread engagement without bottoming out.
- **JN5** {structure} Each thread bites something suited to the load and the number of times it will be undone: thread in the parent material, an insert, a nut or a through bolt, as the process rule set advises.
- **JN6** {structure} Every nut and insert can be physically installed once the surrounding geometry exists, and something keeps it in place.
- **JN7** {structure} A driver reaches every head along a straight clear line, nothing intrudes on the head circle, and the head seats flat.
- **JN8** {structure} At a loaded joint, hole centre to free edge is at least 2 to 2.5 times the screw diameter, and a countersunk head's full cone fits inside the material with a rim left around it.
- **JN9** {structure} Each boss is about 2 to 2.5 times the screw diameter across and is tied to a wall or floor; none stands tall and free.
- **JN10** {structure} Clearance holes follow the standard series for the screw, adjusted only by the process's stated bias.
- **JN11** {detail} Hole entries are relieved and head recesses are complete, so that forming a thread or seating a head does not raise or crush the surrounding surface.

## Snap-fits and flexing features

- **JN12** {structure} Each flexing feature is judged by the strain at its root during assembly, against the allowable for its material and process.
- **JN13** {structure} There is room behind each flexing arm for its full deflection, and the whole engagement path has been checked, not only the engaged position.
- **JN14** {structure} Once engaged, each flexing arm returns to rest, unless a preload is intended and its relaxation over time has been allowed for.
- **JN15** {detail} Each snap has a blended root, a lead-in ramp, and a retaining face angle chosen for release or for permanence.

## Press, torque and adhesive

- **JN16** {structure} Torque is carried by a shape (a flat, key, hex or spline), never by friction on a round bore.
- **JN17** {structure} No part that matters is held only by a press or friction fit, unless that fit is on the physical test list.
- **JN18** {structure} Adhesive joints load the adhesive in shear over an area, are located by a spigot or step, and are protected from peel.

## Lids, covers and panels

- **JN19** {structure} Each lid or cover is located by one named feature and held by another; nothing is counted as held because it rests on a ledge.
- **JN20** {structure} Every set of engaging features can be engaged by the motion that is actually available.

## Before making

- **JN21** {release} A hardware list exists: every fastener and bought fixing with its size, length, quantity and tool.

## Supporting material

**Screw arithmetic.** A screw that passes only through clearance holes, or bottoms before clamping, looks fine in CAD and holds nothing. For each screw write: clamped thickness + engagement = length needed; depth available below.

Clearance holes (ISO 273 medium series) and socket-head sizes:

| Screw | Clearance hole | Head diameter | Head height | Counterbore dia x depth |
|---|---|---|---|---|
| M2 | 2.4 mm | 3.8 | 2.0 | 4.4 x 2.2 |
| M2.5 | 2.9 mm | 4.5 | 2.5 | 5.0 x 2.7 |
| M3 | 3.4 mm | 5.5 | 3.0 | 6.5 x 3.3 |
| M4 | 4.5 mm | 7.0 | 4.0 | 8.0 x 4.4 |
| M5 | 5.5 mm | 8.5 | 5.0 | 10.0 x 5.4 |
| M6 | 6.6 mm | 10.0 | 6.0 | 11.0 x 6.5 |

A countersunk head is about twice the screw diameter across. A driver channel longer than about 50 mm suggests the joint is in the wrong place. Screws clamp; they locate poorly. Friction on a face is not retention.

**Snap strain.** For a straight cantilever of constant rectangular section:

> strain at the root = 1.5 x y x t / L^2

where y is how far the tip must deflect to clear the catch, t is the arm thickness in the bending direction and L is its length. Lower the strain by lengthening the arm, reducing the catch depth or thinning the arm. A length of five times the thickness is a useful minimum but does not by itself make a snap safe. Allowable strain depends on material and process: take it from the process rule set.

Three things to budget separately: the deflection needed during assembly, the overlap left holding once engaged, and any gap or preload when seated. If both parts flex they share the deflection according to their stiffness. Do not multiply one hook's holding force by the number of hooks unless they clearly engage together. Overlap in the engaged CAD position may be intended or may be an impossible assembly; work out which.

**Press fits** in plastics relax, so the grip fades. If a press fails on the first try, a slightly different interference rarely fixes it: change the approach to a glued slip fit, a clamp or a metal sleeve. Give a bearing a shoulder to locate it axially. Never thin a loaded shaft to pass it through something.

**Lids.** Locate with a lip inside the walls, a groove or pegs; hold with screws, a latch or a friction rim. Opposed pockets cannot both be engaged by one sliding motion. A second part can lock a first: a cover that traps a sliding retainer saves a fastener. For something opened daily, prefer a latch, slide or hinge to anything that wears.
