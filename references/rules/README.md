# Rule sets

Each file here is a set of design rules. A rule is one line: an id, the stage at whose gate it is checked, and a statement that is either true of the design or not.

    - **ST17** {detail} Every inside corner on a load path is blended.

Text that is not a rule line (explanations, formulas, tables of starting values) is supporting material for applying the rules.

| File prefix | Applies | 
|---|---|
| `general-` | Every part, whatever it is and however it is made |
| `type-` | Parts of that kind |
| `process-` | Parts made by that manufacturing process |

`scripts/rule_pass.py` builds the checklist for a stage gate from these files and checks the filled checklist. Rules are never applied from memory; they are applied by going down that checklist.

Stages: **concept** (arrangement decided on block models), **structure** (main geometry at real dimensions), **detail** (blends, lead-ins, edge treatments and markings on a structure that has passed), **release** (the geometry is about to be made).

A rule belongs to the earliest stage at which it can be judged. Where a later rule needs space or material that an earlier stage could take away, there is an earlier rule that reserves it.

To add a rule, add a line with a new id in the right file. To add a process or a part type, add a file in the same format. Rules that hold only for one project go in that project's own rule file (see `../project-record.md`).
