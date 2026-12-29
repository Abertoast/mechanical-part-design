# Mechanical part design

A Claude skill for designing physical parts and assemblies that fit, go together, survive use and can actually be made. It covers what to design and why, not how to operate a CAD program, so use it alongside whatever tool builds the geometry.

## What it does

- Works in five stages: understand, concept, structure, detail, release.
- Ends each stage after the first with a checklist of design rules, checked against the model.
- Keeps a project record, so requirements and decisions survive a long conversation.
- Builds a 3D review page for comparing concepts and walking through a design.

## Install

**Claude app:** download this repo as a ZIP and upload it as a skill in Claude's settings.

**Claude Code:**

```
git clone https://github.com/Abertoast/mechanical-part-design ~/.claude/skills/mechanical-part-design
```

Then ask Claude to design, review or fix a part.

## What's inside

| Path | Contents |
|---|---|
| `SKILL.md` | The workflow and working rules |
| `references/` | Guidance for each stage, and the rule sets in `references/rules/` |
| `scripts/rule_pass.py` | Generates and checks the rule checklists |
| `scripts/build_review.py` | Builds the 3D review page |
| `assets/` | Template for the review page |

## Limits

- The only manufacturing process with a bundled rule set is filament (FDM) printing.
- The numbers are starting values and have not been validated on a printer. Test any fit that matters.

`references/sources.md` lists the sources and known gaps.

## Licence

MIT. See `LICENSE`.
