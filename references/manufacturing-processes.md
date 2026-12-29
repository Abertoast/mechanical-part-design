# Manufacturing process

How a part is made shapes what it can be. The process is a design decision, made at the concept stage for each part and written in the project record, because it selects the process rule set that every later gate is checked against.

## Choosing and recording

- Ask the user how the part will be made, and on what machine or by which supplier, if they have not said. Do not assume.
- If the choice is open, compare processes as part of the concepts: quantity, size, material, accuracy needed, strength direction, surface, cost and lead time.
- An assembly can mix processes. Record the process per part.
- Record the specifics that set limits: machine and its working volume, tool or nozzle size, material and grade, supplier's stated tolerances.

## Process rule sets

| Process | Rule set |
|---|---|
| Fused filament 3D printing (FDM) | `rules/process-fdm.md` |
| Anything else | None is bundled. Write a project rule set before the structure stage, as below. |

## When there is no rule set for the process

Do not design for a process from general impressions, and do not carry another process's numbers across. Before the structure stage:

1. Find the design guide of the supplier or machine that will make the part, or a recognised guide for the process.
2. Write a short rule set in the project folder, in the format described in `rules/README.md`, with ids that start with a prefix of your own, and with each rule's source noted.
3. Show it to the user; they often know their process better than any guide.
4. Pass it to `rule_pass.py` with `--extra` at every gate.

A process rule set answers at least these, each at the stage where it bites:

| Stage | What the set must settle |
|---|---|
| Concept | What the process cannot make at all (undercuts, enclosed voids, unreachable faces, sizes beyond the machine); how the part is held, oriented or parted; the material's weak direction or zone; whether the part must be split |
| Structure | Minimum and preferred wall and feature sizes; achievable tolerance and any systematic bias; depth-to-width and length-to-thickness limits; what needs support, draft, relief or tool access; how threads and fits are produced |
| Detail | Which inside and outside corners must or cannot be sharp, and the radii the process imposes or prefers; edge treatments; marking and text limits; surface finish and what follows forming (coating, machining, heat treatment) |
| Release | What the maker needs: file formats, orientation or datum notes, critical dimensions to inspect, finishing instructions |

## Reminders that rules do not transfer

These are prompts to look the process up, not rules.

- **Resin printing:** finer detail and thinner walls than filament; hollow parts need drain holes; parts are more brittle; large flat faces are tilted.
- **Powder-bed printing:** no supports; enclosed volumes need powder escape holes; long thin flat parts warp.
- **Machining:** inside corners take the cutter's radius; deep narrow pockets and unreachable faces cost setups; thin walls chatter.
- **Injection moulding:** uniform walls; draft on every face along the pull; ribs thinner than the wall; undercuts cost tooling; gate and weld lines are the weak zones.
- **Sheet metal:** bend radius and relief; minimum flange length; hole distance from bends; grain direction.
- **Laser or router cut sheet:** kerf; inside corner radius; tab and slot fits depend on sheet thickness tolerance.
