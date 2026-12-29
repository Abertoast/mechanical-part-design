# Verification: rule passes, proof and hand-over

## Why rules are checked from a list

Design guidance fails in a predictable way: the rule is known, and it is simply not thought of at the moment it applies. Remembering harder does not fix that. So no rule in this skill is applied from memory. Each stage ends with a rule pass: a checklist generated from the rule sets, gone through row by row against the model as it actually is.

A rule that is not on a checklist will be missed sooner or later. If a rule matters and is not in a rule set, add it (`rules/README.md`, or the project rule file).

## The rule pass

At the end of each stage:

```
python3 scripts/rule_pass.py start <stage> --sets <type and process sets> [--extra <project rule file>] --out rule-pass-<stage>.md
```

1. Go down the table. For each row, look at the design and decide: `ok`, `n/a`, `fail`, `accepted` or `test`. Write a few words of evidence: the measured value, the check that was run, the view that shows it, or what is absent that makes the rule not apply.
2. A row is `ok` only on evidence obtained now, from the geometry. Intending to comply is not evidence, and neither is a check run before the last change.
3. Fix each `fail` in the design and re-check that row and any row the fix could disturb.
4. A deviation the user wants to keep is `accepted`, with who agreed, when and why. Only the user accepts a deviation.
5. A row that cannot be shown in CAD is `test` and goes on the physical test list.
6. Run `python3 scripts/rule_pass.py check rule-pass-<stage>.md`. The stage is finished when it reports PASSED. Record the pass in the project record.

For anything beyond a simple part, the structure and detail passes are done by a **fresh reviewer**: a person or a separate agent given the model, the measurements, the requirements and the empty checklist, but not the builder's reasoning. The builder believed the part was right while building it.

A pass is redone, not restarted: after a change, re-check the rows the change could affect, at every stage from the one the change reaches. A moved wall reopens rows in structure, detail and release. A changed radius reopens rows in detail and release.

For a large design, the structure pass can be run area by area as each area is built, with a final run over the whole.

## What counts as evidence

| Claim | Proof |
|---|---|
| A size the user gave | Assert it on the built solid |
| A size the design implies (clearance, section, mass) | Measure it on the built model |
| Parts do not collide | Exact interference check, at every position that matters |
| Parts can be assembled | Insertion path check, stage by stage |
| A hole is open, a wall is solid | Probe the model along the real axis |
| It can be made | The process rule set's rows, in the stated orientation or set-up |
| Shape and arrangement are right | Pictures from several sides plus a section |
| A fit, snap, press or friction joint works | A physical test. Nothing else. |

- **Three outcomes, not two:** shown true, shown false, not shown. A check that crashed, timed out or could not decide has shown nothing.
- **A verdict is a measured value compared with a stated rule.** Give both, with units and location.
- **Numbers come from the geometry, never from a picture.**
- **Never check a dimension against the parameter that produced it.** Measure the as-built geometry.
- **Prove a check can fail.** Plant the fault it guards against once and confirm it is caught.
- **Never state geometry you did not compute:** rotation angles, which face is down, whether something clears.
- **A guide value is a starting point, and a departure from it is still settled.** A row that departs from a guide value is closed in one of two ways: the design is brought within it, or the user accepts the departure with the reasoning. It is not left open, and it is not marked `ok`.

## Looking

Looking and computing do different jobs. A picture shows everything at once, including what nobody thought to ask about; it is how unintended features are found. It cannot give a verdict: 2 mm and 3 mm look the same. Once something is noticed, measure it.

- Each part alone, shaded, from two opposite corners, with other parts hidden. This is the view that catches leftovers. Then the assembly from each side, each part a distinct colour.
- Sections are for internals: fastener stacks, engagement of lips and hooks, junctions. A section shows only what it cuts through.
- Translucent views hide exactly the defects being looked for; use them for layout only.
- Look with fixed questions, or you will confirm what you expect:
  - Which features are free-standing, or attached on one side only? What supports each?
  - Is anything thin, tall and unbraced?
  - Is anything floating, stranded or buried?
  - Is every requested feature present, and on the correct side?
  - Do the counts of holes, bosses and openings match the plan?
  - Is there any feature with no purpose?
  - Is any inside corner on a load path still sharp?
- If something could not be seen clearly, say "unclear", not "fine".
- If no picture can be obtained, ask the user for one and wait for it. The rows that need only measurement are done regardless.

## When a check keeps failing

If a fix does not work after two or three attempts, stop adjusting numbers and change the approach, or reconsider the decision that made it hard. Never delete or loosen a rule to make a design pass; the user can accept a deviation, and that is recorded.

Once a part has been made, treat it as fixed: check new parts against it and redesign only what has not been made.

## Finding format

When reporting problems to the user, one row per finding:

| Feature | Rule or requirement (id) | Measured | Status | Fix |
|---|---|---|---|---|

Status is **fail** (breaks a requirement, or cannot be made or assembled), **risk** (departs from a guide value; give the reasoning), **needs input**, or **note**. A proposed fix is re-checked before it is offered.

## Hand-over

Lead with what the user needs to act on. Keep it short.

1. **What was made:** parts, overall sizes, mass or volume, the process and how each part is made.
2. **Requirements:** each one from the project record with its status.
3. **Rule passes:** each stage, with counts, who did it, and every `accepted` and `test` row listed.
4. **Open items** from the project record: assumptions, placeholders, anything changed or left out.
5. **Physical test list,** with a pass criterion for each item.
6. **Assembly steps,** in order, and the hardware list.
7. **Notes for making,** from the process rule set's release rows.

Do not describe a design as verified when part of it was not measured, and do not say that a part has been made or has worked unless you can observe it.

## Failure modes to check for in your own work

Collected from real failures of agent-made parts.

**Process**

- A rule that was known and not applied, because nothing asked for it at the time.
- Detail skipped because it was treated as finish: sharp junctions, no lead-ins, raw edges.
- Detail added before the structure was settled, then lost or left inconsistent when the structure moved.
- A rule pass filled in from intention, or from checks run before the last change.
- A late change carried out literally and minimally, without checking it against the requirements and what had been learned.
- Building while the user was still asking questions; treating "OK" as approval of the next step.
- A feature added, moved or removed without the user being told.
- A promised check or follow-up that was never done.
- New work handed over with no account of why it was done that way.
- A correction from the user applied once and not recorded, so the same mistake returned.
- Numbers or habits of one manufacturing process carried into another.

**Design**

- A valid, good-looking solid that cannot be assembled: no insertion path, a sealed pocket, a lug wider than its slot.
- A leftover nobody designed: a thin post between two cuts, a sliver beside a cut, a stranded tab.
- A feature with no purpose kept because it was never noticed.
- A component modelled from memory, or as a bare outline without its connectors.
- A measurement used with the wrong definition (edge to edge taken as centre to centre).
- One clearance value used for every fit; clearance swallowed by process bias.
- Parts that do not overlap but are pressed together with zero gap.
- A screw that bites nothing, bottoms out, or cannot be reached by a driver.
- A hole or driver path refilled by material added later.
- A feature silently shrunk or removed so the model would build.
- A cover "held" by resting on a pad.
- A flexing or slender feature loaded in the material's weak direction; a snap never checked for strain.
- A round bore where torque must be carried.
- A check that could never have failed.
- A collision that only happens part-way through a movement.
- Dimensions judged from a picture.
- Something that tips over when a cable is plugged in.
