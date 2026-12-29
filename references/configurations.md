# Choosing a configuration

A configuration, or concept, is the overall arrangement of a design, decided before any detail: how many parts there are, where they split, how they come together, how they are held, and how each is made. The manufacturing process of each part is part of the concept (`manufacturing-processes.md`). It is the decision that is hardest to change later, so it deserves a few minutes of deliberate thought.

## When to explore several

| Explore two to four options | One is enough |
|---|---|
| The arrangement is not obvious | A familiar part with a standard form |
| A wrong choice is expensive: long making times, many parts, a mechanism | Quick to redo |
| Priorities pull against each other | One clear priority |
| The user seems unsure, or asks | The user specified the arrangement, and it is workable |
| A hard part from the framing has no clear answer | No hard parts |

Even when only one is developed, write one line on what else was considered and why it lost.

## Generating options

Options should differ in kind. Three boxes with different wall thicknesses are one option.

Ways to produce real alternatives:

- **Vary one fundamental at a time:** the number of parts; where the split is; the direction of assembly; how it is retained; how each part is made.
- **Start from each priority in turn.** What would the design be if only making time mattered? Only ease of opening? Only strength? The extremes suggest arrangements a balanced start would miss.
- **Start from the hard part.** Let the most difficult requirement dictate the arrangement, and fit the rest around it.
- **Combine answers to sub-problems.** List two or three ways to solve each sub-problem (hold the board: standoffs, rails, clips; close the case: screws, snaps, slide), then pick combinations that go together.
- **Borrow.** How do existing products of this kind do it?

Take each option only as far as needed to see its problems. Do not detail options that will be discarded.

## Block models

For anything beyond a simple part, each concept is built as a block model, because an arrangement is judged by looking at it, and a paragraph cannot show whether a board can get past a wall.

- Plain boxes, cylinders and plates at real size: one body per designed part, one per bought component with its full envelope, connectors and plugs included.
- Splits, openings and the direction of assembly are shown; detail and exact wall thickness are not.
- Name the bodies the same way in every concept, so they can be coloured and compared together.
- Run the concept rule pass on each block model (`rule_pass.py start concept`), and check each hard requirement: passed, failed, or unknown with what would settle it.
- Minutes per concept. Block models are thrown away once a concept is chosen; the detailed model starts from a fresh layout.

## Comparing options

Use the success criteria from the framing, with the user's priorities deciding ties.

A simple comparison is usually enough: pick one option as the reference, and for each criterion mark every other option better, same or worse than it. This is deliberately coarse; at this stage there is not enough information for precise scores, and false precision misleads. Then:

- Look at the pattern, not the totals. One "worse" on a top priority can outweigh several "better" on minor ones.
- An option that fails a hard constraint is out, however well it does elsewhere.
- Ask whether the strengths of two options can be combined into a better one. The comparison often produces a new option.
- If two remain close, the deciding question is usually an uncertainty; resolve it with a rough build.
- State what the chosen option gives up.

## Presenting concepts

Show the block models side by side in the review viewer (`visual-review.md`): one step with all of them together, then one step per concept showing how it assembles, where it is strong and weak, and its result against each hard requirement, and a last step with the comparison and your recommendation. Do the comparison yourself and say which you would choose and what it gives up; the user makes the choice. Do not start detailed modelling until they have.

## Common configurations by part type

Starting points, not a complete list.

### Enclosures for a board or module

| Configuration | Suits | Watch |
|---|---|---|
| Tray with a flat lid | Simple; contents load from above; easy to make | Connectors overhanging the board need the wall opened to the rim, or a tilt-in path |
| Clamshell split at the connector centreline | Boards with ports on several sides; each half captures half of every opening | Two detailed halves; alignment between halves; each half must be makeable by itself |
| Sleeve the contents slide into, with an end cap | Long narrow boards; few side ports | Everything must pass through one end; side ports need slots open to that end |
| Frame with flat panels | Large cases; panels are flat and quick to make; easy to revise one face | More parts and fasteners |
| Fixed shell with a removable carrier | Contents that will change; bench assembly of the carrier | An extra part; interface between carrier and shell must be defined first |
| Open frame or bumper | Maximum cooling and access; least material | Little protection |

Decide alongside: how the board is held (standoffs and screws, rails, clips, clamped between halves), how it closes (screws, snap, slide, friction rim), and how it mounts or stands.

### Brackets and mounts

| Configuration | Suits | Watch |
|---|---|---|
| Flat plate | Loads in the plane of the plate; simple to make | Little stiffness out of plane |
| L or U with gussets | Loads at a distance from the mounting face | The corner must not fall on the material's weak direction |
| Clamp around the object | No holes available in the object | Clamp strain and creep; needs a screw or a stiff snap |
| Two-piece through-bolted | High load; object captured between halves | Access to both sides |
| Hook or cradle the object rests in | Frequent removal; gravity does the retention | Only holds in one direction |

### Holders, docks and stands

Decide what locates the object (a pocket, a ledge, pins), what retains it (gravity, friction, a clip, a magnet), and how it is put in and taken out with one hand. A ring and legs often does the job of a solid tray with a fraction of the plastic.

### Lids, covers and doors

Lift-off with screws; lift-off with a friction rim; snap-on; sliding in grooves; hinged. Choose by how often it is opened and whether tools are acceptable: daily without tools points to a slide, latch or hinge; rarely points to screws.

### Joining two parts

Screws into inserts or pilot holes; snap hooks; a sliding dovetail; a bayonet twist; pegs and glue; a press fit. Choose by whether it must come apart, how often, the load direction relative to the material's weak direction, and whether hardware is available.

### Large parts

One piece on a bigger machine; split with a hidden seam; panels on a frame. Decide the split together with how each piece is made, not afterwards.

## Checking a configuration before committing

Run each surviving option through five quick questions. They catch most bad arrangements without any modelling.

1. **Assembly:** can every part reach its place, in some order, in a straight or simple motion? Describe it.
2. **Retention:** what stops each part moving in each direction?
3. **Making:** can every part be made by its process, with fit faces well formed and loads along the material's strong direction?
4. **Access:** can every fastener be reached, every port used, every serviceable item removed?
5. **Change:** if the most likely change happens, how much has to be remade?

An option that cannot answer the first question is not an option.
