# Visual reviews

A review is how the user judges the work. It has to be visual, because a design is a shape; and it has to carry the reasoning, because a shape does not explain itself. Three kinds are made the same way:

| Review | When | What the user decides |
|---|---|---|
| Concept review | At the concept gate, before any real geometry | Which arrangement to develop |
| Design review | After the structure gate, and again before release when detail changed anything that matters | Whether the reasoning is sound, and what to change |
| Change report | After a change request | Whether the change did what was wanted and broke nothing |

## What every step must contain

A review is a sequence of steps. Each step shows one thing on the model and answers the questions the user would otherwise have to ask:

- **What this is.** One or two sentences.
- **Why this solution.** The reasoning, in terms of the requirements and priorities.
- **Which requirements and learnings it answers,** by id from the project record.
- **What was considered and rejected,** where there was a real alternative.
- **How it was checked,** with the measured values and the rule ids it was checked against.
- **What is open or uncertain.**

Leave a field out only when it truly does not apply. A step with a picture and no "why" is a screenshot, not a review.

Rules:

- **Numbers come from CAD measurements,** never read off the viewer. The viewer's mesh is for looking.
- **One thing per step.** If a step needs more than three or four annotations, split it.
- **Show it the way it is best understood:** hide or ghost what is in the way, cut a section for internals, explode for how things stack.
- **Include the weak points.** A review that shows only what went well teaches the user not to trust it. Open items and risks get their own steps.
- **Do not grade your own work in it.** State what was measured and what was not; the status of a step is verified, not checked, needs test, failed or open.

## Structure

**Concept review**

1. All concepts side by side.
2. One step per concept: how it assembles and how each part is made, where it is strong and weak, and its result against each hard requirement.
3. Comparison and recommendation, with what the recommended concept gives up.

**Design review**

1. Overview: the whole assembly, then exploded, with the parts named.
2. One chapter per area or sub-problem, one step per feature or decision: how each component is located and held, how the case closes, each opening, each joint, each feature the user asked for, and each feature they did not ask for.
3. Assembly sequence, one step per operation, in order.
4. Making: the process for each part, how it is oriented or held, anything that needs care.
5. Open items and risks: what was not checked, what needs a physical test, what you are unsure about.

Every hard requirement is answered by at least one step. The build script warns about any that is not.

**Change report**

1. What was asked, and what you understood the aim to be.
2. Before and after, with changed, new and removed parts marked.
3. Each changed feature: why this way, and why not the smallest literal edit if that was not chosen.
4. What was re-checked, and anything else that moved as a consequence.

## Building the page

```
python3 scripts/build_review.py review.json review.html
```

Needs Python 3 only. The page loads its 3D library from a public CDN, so the user needs to be online to open it; pass `--three-base <url>` to point at a local copy instead. Send the resulting HTML file to the user, or publish it where the session allows, and say in one line what it contains.

### Exporting geometry

- Export the assembly in its assembled position, all parts in one coordinate system, in millimetres: either one 3MF containing every body, or one STL per body in a folder.
- Body names become part names. Name bodies in CAD before exporting; the description file selects parts by name.
- Include bought components (boards, screws, batteries) as bodies. They are what make fit and access visible.
- Export into a folder per version (`review/v1/`, `review/v2/`) and keep the old ones, so versions can be compared.
- Exporting must not disturb the user's file: do not leave bodies hidden, moved or renamed.

### The description file

All project content lives in one JSON file. Nothing in the script or the template is edited.

```json
{
  "title": "<project name>",
  "subtitle": "<Design review, version 3>",
  "status": "<shown as a badge, such as: For review>",
  "up": "z",
  "models": [
    {"id": "v3", "label": "Version 3", "note": "<optional short line>", "source": "review/v3/assembly.3mf"},
    {"id": "v2", "label": "Version 2", "source": {"dir": "review/v2"}}
  ],
  "parts": [
    {"match": "<regular expression on part names>", "group": "Made", "color": "#aab4c2", "look": "plastic", "explode": [0, 0, 20]}
  ],
  "requirements": [
    {"id": "R1", "text": "<the test>", "kind": "hard", "status": "verified", "note": "<how>"}
  ],
  "chapters": [
    {"title": "<chapter>", "type": "review", "steps": [
      {
        "id": "<unique-id>", "title": "<step title>",
        "model": "v3",
        "camera": {"view": "iso", "focus": ["<part pattern>"], "zoom": 1.2},
        "show": [], "hide": [], "ghost": [], "highlight": [],
        "section": {"axis": "y", "at": 33.0, "flip": false},
        "explode": 0,
        "what": "", "why": "", "answers": ["R1"], "rejected": "", "checked": "", "open": "",
        "status": "verified",
        "notes": [
          {"type": "callout", "at": [x, y, z], "text": ""},
          {"type": "pin", "at": {"part": "<pattern>", "side": "top"}, "text": ""},
          {"type": "dimension", "from": [x, y, z], "to": [x, y, z], "text": "<measured value from CAD>"},
          {"type": "region", "min": [x, y, z], "max": [x, y, z], "text": ""},
          {"type": "arrow", "from": [x, y, z], "to": [x, y, z], "text": ""}
        ]
      }
    ]}
  ]
}
```

**Models.** `source` is a 3MF path, an STL path, a list of paths, or `{"dir": "<folder>"}`. The first model is the default. Paths are relative to the description file.

**Parts.** Rules are tried in order; the first whose `match` fits a part name applies. `look` is one of plastic, board, metal, steel, brass, rubber, wrap, mesh, glass. `explode` is the offset in millimetres at full explode; without it, parts move outward from the centre. `"hidden": true` keeps a part out of view unless a step shows or highlights it. Parts matched by no rule get a colour automatically.

**Requirements.** Copied from the project record. `status` is one of verified, not checked, needs test, failed, open. A requirement is linked to the first step that lists its id under `answers`, or to the step named in its own `"step"` field.

**Steps.**

| Field | Meaning |
|---|---|
| `camera` | `view` is one of iso, iso2, front, back, backiso, left, right, top, bottom, under; `focus` fits the view to the named parts; `zoom` above 1 moves closer. Or give `position` and `target` in model coordinates, which the "Copy view" button in the page produces. |
| `show` | Only these parts are visible (plus any ghosted or highlighted). |
| `hide`, `ghost`, `highlight` | Hidden; transparent; emphasised. Ghost what is in the way of the thing being explained. |
| `section` | Cut on an x, y or z plane at a position in millimetres; `flip` keeps the other side. |
| `explode` | 0 to 1. |
| `side` | A list of model ids shown next to each other, each labelled with its `label` and `note`. For concept reviews. |
| `compare` | A model id to compare the step's model against. Changed parts are orange, new green, removed red, unchanged ghosted. Parts are matched by name. |
| `add` | In a chapter with `"type": "assembly"`: the parts fitted in this step. Parts added in earlier steps stay, later ones are hidden. |
| `what`, `why`, `answers`, `rejected`, `checked`, `open`, `changed`, `status` | The text beside the model. |

**Notes.** Points are `[x, y, z]` in model millimetres, or `{"part": "<pattern>", "side": "top|bottom|left|right|front|back"}` for the centre or a face centre of a part's bounding box. A callout is a label with a leader; `"offset": [dx, dy]` moves the label in screen pixels. A pin is a numbered marker whose text is listed beside the model. A dimension draws a line between two points with the text you give it. A region is a highlighted box. An arrow points from one place to another, for directions of assembly, load or airflow.

**Chapters.** `"type": "review"` makes the script warn about steps with no `why`. `"type": "assembly"` turns on the cumulative `add` behaviour.

The script checks the file and prints warnings: a pattern that matches no part, a hard requirement that no step answers, a review step without reasoning. Clear the warnings before sending the page.

### Checking the page before sending it

Open it, or render it headless if a browser is available, and go through every step. Confirm that the thing being explained is visible and not hidden behind another part, that callouts point at what they name, and that sections cut where intended. A review whose pictures do not show what the text says is worse than none.

## After the review

The page lets the user click the model and leave comments tied to a step, a part and a position, and copy them all as text. Ask for them. Each comment is a change request: handle it with the steps in SKILL.md, and add what it reveals to the project record.

Do not continue building on a large implementation until the user has responded to its review.

## When the viewer cannot be used

If meshes cannot be exported or Python is not available, make the same review as a document: one screenshot per step from the CAD tool, set up the same way (hidden, sectioned or exploded as needed), with the same fields beside it. For a concept review, one image per concept from the same viewpoint, side by side. The structure and the reasoning are the requirement; the viewer is the convenient way to meet it.
