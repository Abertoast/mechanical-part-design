# Sources and how they were used

This skill was assembled from nine published agent skills, each reviewed in full for design and engineering content only. Tool operation was left out. Nothing was copied; the guidance was restated and reorganised. Where sources disagreed, the choice made is recorded here so it can be revisited.

Its numbers have not been validated on a printer by us.

## Reading the numbers

Numeric starting values in the process rule sets carry a tag saying how well supported they are:

- `[guide]` published manufacturing guides agree on it.
- `[practice]` common practice across several independent sources.
- `[single]` one source's experience on one machine; treat as an indication.
- `[calc]` follows from a formula given in the text.

None of them outranks a measurement from the user's own machine. When a value will decide whether parts fit, gauge it.

## What each source contributed

| Source | Licence | Read | Main contribution | Caution |
|---|---|---|---|---|
| earthtojake/text-to-cad (cad skill and manufacturing references) | MIT | Full | Evidence discipline: passed / failed / not checked; verdict = measured fact + cited rule; numbers from geometry not pictures; per-process printing limits with their published sources | Almost nothing on layer strength, hole compensation or assembled fits |
| rahutchinson/3d-modeling-skill | MIT | Full | Provenance tags on every number; lab notebook; fit classes; coupons and gauge sweeps; design order (interfaces, load path, orientation, section, budget); positive controls | All measurements from one printer in PETG; headline redesigns not yet printed |
| m-esm/3d-print-modeling | MIT | Full | Assemblability as its own property; insertion path stage by stage; three levels of contact checking; named load and retention at each joint; shell-and-base split; splitting and rejoining parts; failure-mode list | Self-tapping pilot sizes conflict internally; "press fit" used loosely |
| tamer-afifi/3d-print-design-skill | MIT | Full | Interface list as backbone; measurement definitions; three readings used by direction; slices cut from the real model; clearance gauge; lessons log | Its worked enclosure appears to block its own assembly path and overstrain its snaps |
| parhamdb/3d-print-skill | MIT | Full | Fixed / minimum / free dimension tags; fit class before clearance; full envelope of bought parts; written assembly sequence and tool line; cross-section sketch; probing holes | Tables uncited and inconsistent in places; aimed at brackets, not enclosures |
| BaratiLab/mechanical-engineering-skills | MIT | Focus skills | Printability decision order; orientation comparison; teardrop geometry; "never state uncomputed geometry"; stack-up procedure; part-count test; risk table | Orientation ranking ignores load direction; no printed-fit content |
| RamunasSab/cad-design-review | MIT | Full | Finding categories (fail / risk / needs input / note); fit limits from both parts' ranges; worst case as the acceptance basis; size is not position; snap-fit review sequence | A review method; almost no FDM numbers; machining tolerance tables do not suit prints |
| Evaporion mech-engineer | Not stated | Full (from user upload) | Checks computed from the model's own parameters and re-reported on every change; snap strain formula; beam formulas; thermal expansion check; reference dimensions for fans and bearings | Press-fit, self-tapping, snap strain-limit and heat-sink tables contain errors and were not used |
| "solidcraft 3d print DfM" (Agensi listing) | Not stated | Listing only | Feature / requirement / measured / fix table | Rule text unreadable; key clearance self-declared unverified |

No licence is stated for two sources; only ideas and general facts were taken from them, not text or tables.

## Where the design process came from

The front half of the workflow (reading the brief, framing, breaking the problem up, exploring configurations, rough builds, converging, iterating) was added at the user's direction and shaped by established design methods. Only their general structure was used.

| Method | What was taken |
|---|---|
| Double Diamond (UK Design Council, 2005): discover, define, develop, deliver | Open up then narrow down, once on the problem and once on the solution |
| Systematic engineering design (Pahl and Beitz): task clarification, conceptual design, embodiment, detail | Clarify the task and settle the concept before working out geometry; a requirements list as the yardstick |
| Pugh concept selection (the datum method) | Compare alternatives coarsely against one reference using better / same / worse; look for hybrids; avoid false precision |
| Set-based design (described from Toyota's practice) | Consider several distinct alternatives, and narrow by eliminating the ones shown to be worse instead of fixing on one early |
| Top-down or skeleton modelling in CAD (Autodesk, PTC, Onshape guidance) | Start from a layout that holds product structure, interfaces and space claims; decide what is likely to change and make that easy |

The methodology is deliberately light. Its purpose is to make sure direction-setting decisions are made before detailed geometry, not to add stages for their own sake.

## Where the working rules, the record and the reviews came from

These were added after two long design sessions run with earlier drafts were analysed. The engineering content held up; the failures were of process. Hard requirements were never written as tests; a concept was chosen from text alone; discussion was taken as a go-ahead; late change requests were carried out literally without being checked against what had been agreed and learned; nothing held that knowledge once the conversation grew long; and finished work was handed over without its reasoning, so the user had to ask about each feature in turn. The working rules, the project record, the change-request steps, the block-model concept review and the visual design review each answer one of those.

**Why rules are checked from generated lists.** A later project showed a plainer failure: a basic rule (blend loaded inside corners) was in the skill in three places and was still not applied, because it sat in reference prose that nothing forced the agent to consult at the right moment, and the workflow treated it as finish. Making that one rule more prominent would have left every other rule exposed to the same failure. So all rules were rewritten as single checkable lines tagged with the stage at which they apply, and each stage ends with a checklist generated from them. Detail became a stage of its own, applied to a structure that has already passed.

**Why the skill is process-neutral.** The source skills were almost all about filament printing, and earlier drafts carried that bias into the workflow itself. The workflow and the general rule sets now hold only what is true of any mechanical part; everything specific to a process sits in that process's rule set, and a process without one gets a rule set written from its maker's guide before real geometry starts.

The review viewer grew out of a single-file 3D assembly viewer written during one of those sessions, generalised so that all project content comes from a description file.

## Where sources disagreed, and what this skill does

| Topic | Range found | Choice here |
|---|---|---|
| Minimum wall, FDM | 0.8 mm (two lines) to 1.2 mm (three lines) | 0.8 mm as the printable floor; 1.2 to 1.6 mm for light structure; 2.0 to 2.4 mm for enclosures |
| Bridge length | 5 mm (published guide, cautious), 10 mm, 20 to 25 mm (measured on one PETG machine) | Three bands: 10 mm without thought, 25 mm on non-fit faces, beyond that redesign or test |
| Horizontal hole without teardrop | 5, 6 and 10 mm | Small holes under about 5 to 6 mm bridge; teardrop above |
| Overhang angle convention | Some measure from horizontal, some from vertical | Defined once: tilt of a downward face away from vertical, limit 45 degrees |
| Print-in-place gap | 0.3 to 0.5 mm (hobby sources), 0.76 mm (service guide) | At least 0.3 to 0.4 mm, noting the higher service figure |
| Sliding and drop-in clearances | Broadly consistent, 0.15 to 0.4 mm per side | Table in rules/process-fdm.md; long-perimeter fits need more |
| Press fit | "0 to 0.05", "0.05 to 0.10 interference", "0.10 to 0.15 clearance that prints to line-to-line" | Stated as unpredictable; 0 to 0.1 mm per side as a start; gauge or change approach |
| Hole undersize | 0.1 to 0.2 mm general; 0.15 to 0.25 PETG; more for ABS | Given as a first guess, separated from fit allowance, to be measured |
| Self-tapping pilot | Four conflicting rules in one source; another conflates screw families | About 0.8 to 0.85 x thread diameter as a start, marked low confidence; ladder test |
| Heat-set insert hole | 4.0 to 4.2 mm for M3 in several; other sizes vary by brand | Take from the insert maker; M3 and M2 examples only |
| Snap-fit allowable strain | Moulded values 1.5 to 8 % by material; one source reports 1 to 3 % across layers | Conservative in-plane starting values well below moulded figures, marked low confidence; test print required |
| Rib and boss proportions | Moulding ratios (0.6 x wall) repeated in several sources | Stated as not applying to printing; printing-appropriate guidance given instead |
| Tolerance stack-up | Some lead with statistical methods | Worst case is the basis; statistical only as a supplement; printing bias entered as a shift |
| Support | "Support is a design failure" versus "tree support is the safe default" | Design it out first; if any remains, say why and keep it off fit surfaces |
| Free dimensions | "Be generous" versus "use the least plastic" | Neither by default; give a reason |
| Elephant-foot chamfer | 0.5, 0.6, 0.8, up to 1.5 mm | About 0.5 mm |

## Known gaps in this draft

- **Vent sizing.** No source linked dissipated power to vent area in a usable way. The enclosure reference gives placement principles only and says so.
- **Printed tolerances.** No source had measured tolerance data for printed dimensions; the stack-up default of plus or minus 0.2 to 0.3 mm is an assumption.
- **Snap-fit strain limits and self-tapping pilot sizes** are the least certain numbers here and are marked as such.
- **Materials beyond PLA, PETG, ABS/ASA and TPU** are barely covered.
- **Seams, infill and perimeter count** as design inputs are not covered.
- **Living hinges, threads printed in plastic, gears and mechanisms** are mentioned only in passing.
- **Seals, gaskets and retention against vibration or impact** are not covered.
- **Only one process rule set is bundled** (filament printing). The general rule sets were separated from it by judgement and have not been tried on a machined, moulded or sheet-metal part.
- **The rule pass has not yet been run on a real project.** The number of rows at the structure gate (about 70 for a printed enclosure) may prove too many or too few.
- The review viewer has been tested on synthetic geometry only, not yet on a real project export.
