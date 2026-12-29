# Physical tests

Some things cannot be shown in CAD: how a fit feels, whether a snap holds, whether a press grips, whether a part is stiff enough in the hand, whether a device overheats. Each such item is marked `test` in a rule pass and goes on the physical test list in the project record. A test costs little; a failed full part costs a remake and teaches the same thing.

## What to test

- Every fit whose function depends on feel, friction, a press or a snap.
- Every strength or stiffness claim that matters.
- Anything thermal, acoustic, optical or tactile.
- Any dimension of the process that is assumed and not measured, if a fit depends on it.

## Two kinds of test piece

**A piece of the real part.** A small section around one interface, at full size, made from the real model by cutting it down, never modelled separately, so it cannot drift from the design. Include enough surrounding material for realistic stiffness and every feature that affects the result: the lip, the lead-in, the blend. For parts that mate with themselves, make two.

**A gauge.** For one unknown number, usually a clearance: a row of stepped sizes against one nominal mating piece. One variable per gauge. Mark the steps so the result can be read. A gauge gives a starting value; a piece of the real part is the final authority, because size and direction of making matter.

## Rules for a valid test

- Same process, material, settings and orientation as the final part.
- Nothing extra touching the surface under test.
- If the surface will be coated or finished, test it coated or finished.
- Use the real mating part where possible; otherwise a stand-in of measured size.
- If a result surprises you, look for something that confounded it before changing the design.

The process rule set says how test pieces are best made in that process.

## Telling the user what to check

Give each test a pass criterion in observable terms: what goes where, with how much force, and what should and should not happen. For a gauge, ask which step first gives the wanted feel.

## Feeding results back

- Results change parameters, never measurements.
- Change the one named value for that fit; regenerate; re-test only what is affected.
- Record every result as a Learning in the project record: the value, per side or total; what was tested; the conditions; the verdict in the user's words; anything that could have skewed it.
- Keep the scope honest. A result is valid for the conditions it was obtained in. A confounded result is replaced, not averaged in.
- If the result shows a rule was wrong or missing for this project, add it to the project's rule file so every later gate applies it.
- The full part is not released while an item on the list is untested, unless the user accepts that.

## When a test is not possible

Say so plainly at hand-over, list each untested item, and choose the forgiving option: clearance toward the loose end where slop is harmless, an adjustable feature, or a joint that tolerates variation.
