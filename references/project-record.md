# The project record

One file, `design-record.md`, kept beside the CAD file or in the working folder. It is the project's memory. Conversations get long, are summarised, or are picked up by a different session; anything that lives only in the conversation will be lost at exactly the moment it is needed, which is when a change is requested late in the job.

## Rules for keeping it

- Create it at framing, before any geometry, and tell the user where it is. Every requirement starts as "not checked"; a status changes only when a check has been run.
- When the skill is brought into a project that is already under way, create the record first: reconstruct the requirements, decisions and learnings from the conversation, the files and the user, mark what is uncertain, and have the user confirm it before any change is made.
- Write to it at the moment something is decided, learned or promised. A record written from memory at the end is missing the things that were forgotten.
- Read it before every change request, before every new piece of work, and whenever the conversation has been summarised.
- Keep it short. One or two lines per entry. It is a list of facts to check against, not a diary.
- Never delete an entry because it has become inconvenient. A requirement that the user has relaxed is marked as changed, with the date and their words.
- If no file can be written, keep the record as a clearly headed block in the conversation and repost the whole block each time it changes.

## Layout

```markdown
# Design record: <project name>

Need: <one or two sentences, in terms of what the part is for>
Priorities: <ranked, two or three>
CAD file: <path>     Current version: <v3>
Manufacturing: <process, machine or supplier, material, per part if they differ>
Rule sets: <general (always)> + <type-... > + <process-... or the project process file>
Project rules file: <path, if any>

## Requirements
| Id | Requirement, as a pass or fail test | Kind | Source | Status | How checked |
|----|-------------------------------------|------|--------|--------|-------------|
| R1 | <test>                              | hard / preference | <user, date; datasheet; derived from R2> | passed / failed / not checked / needs test | <rule id, measurement, or physical test> |

## Decisions
| Id | Decision | Why | Rejected alternatives | Reopen if |
|----|----------|-----|-----------------------|-----------|
| D1 | <what was chosen> | <which requirements and priorities it serves> | <what else, and why not> | <what new fact would change it> |

## Learnings
| Id | What was learned | From | Affects |
|----|------------------|------|---------|
| L1 | <a fact that constrains later work> | <measurement, physical test, user remark, failed attempt> | <parts or features> |

## Open items
| Item | Kind | Raised | Closes when |
|------|------|--------|-------------|
| <text> | question / deferred check / promise / risk / placeholder dimension | <when> | <what settles it> |

## Versions
| Version | What changed | Why | Re-checked |
|---------|--------------|-----|------------|
| v1 | <summary> | <request or finding that caused it> | <requirement ids and rule passes re-run> |

## Rule passes
| Stage | File | Result | Date | By |
|-------|------|--------|------|----|
| concept | rule-pass-concept.md | passed: <n> ok, <n> n/a, <n> test | <date> | <builder / fresh reviewer> |

## Physical test list
| Item | From rule or requirement | Pass criterion | Result |
|------|--------------------------|----------------|--------|
```

## What belongs in each list

**Requirements.** Everything that must be true of the finished part, including what was added part-way through. A requirement has a test: a dimension, a count, a load, a named action that either can or cannot be done. Record where it came from, because "the user said so on this date" and "I assumed it" carry different weight. Status is updated every time the requirement is re-checked, and reset to "not checked" when a change touches the features it depends on.

**Decisions.** The concept the user chose, and each later choice that would be costly to reverse: where the split is, how the board is held, how each part is made, which fastener. The rejected alternatives matter most; without them, a discarded idea gets proposed again thirty messages later.

**Learnings.** What the project has taught that was not in the brief. A clearance that turned out too tight on the user's machine. A cable that is stiffer than assumed. The fact that the part is handled with gloves. A mention that a second unit will be made with a different board. These are the entries most often violated by a later literal change, because nobody wrote them as requirements.

**Open items.** Every question not yet answered, every check deferred, every "I'll come back to that", every placeholder dimension, every risk accepted for now. Nothing is handed over while an open item is unmentioned.

**Versions.** One line each time geometry is exported or presented. Keep the exported files of the previous version, so that the next change can be shown against it.

## Project rules

A project collects rules of its own: a correction from the user about how something should be designed, a lesson from a failed test, a constraint of the user's machine. Left in the conversation, each is applied once and then forgotten. Written as a rule, it is applied at every later gate.

Keep them in `project-rules.md` beside the record, in the rule format (`rules/README.md`), with ids starting `P`:

    - **P1** {detail} <statement that is true or false of the design>   (source: <who, when>)

Add a rule whenever the user corrects the design in a way that would apply again, and say that you have. Pass the file to `rule_pass.py` with `--extra` at every gate. At the end of a project, tell the user which project rules look general enough to belong in the skill itself.

## Using it for a change request

Before touching the model, go down the Requirements, Decisions and Learnings lists and mark each entry that the request could affect. For each marked entry, say whether the request is compatible with it. If any is not, that is the thing to bring to the user before building. After building, re-run the test for each marked requirement and update its status and the Versions list.
