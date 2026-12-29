# The design process before geometry

The aim is not a ceremony. It is to make sure the decisions that are expensive to reverse are made on purpose, early, while they cost almost nothing to change. Keep each step as short as the problem allows.

The shape follows well-established design methods: first open up and then narrow down on the problem, then open up and narrow down on the solution. Engineering design practice describes the same thing as clarifying the task, then conceptual design, then working the chosen concept into real geometry, then detail.

## 1. Reading the brief

**Asked versus needed.** A brief usually names a solution. "A case for this board" could mean protection on a desk, a mount behind a monitor, or something that survives a backpack. Ask "what is this for?" once, and restate the need in your own words.

**Three kinds of statement.** Sort what the user said into:

- **Constraints:** must be true. This board, this machine, these screws.
- **Preferences:** wanted, but negotiable against other things. "A lid with a lip."
- **Assumptions:** things the user took for granted. Worth surfacing, because they are often wrong or unnecessary.

If a stated preference makes the design worse, say so and offer the alternative; do not silently obey or silently override.

**The interface list.** Everything the part touches. See `intake-and-measurement.md`.

**The life of the part.** Walk through each stage and ask what it demands:

| Stage | Questions |
|---|---|
| Making | By what process, on what machine? Does it fit? How is it held or oriented? How long and how much? |
| Assembling | In what order? With what tools? Can it only go together the right way? |
| Using | How is it held, placed, plugged, pressed? What is visible? What gets warm? |
| Servicing | What will be opened, swapped or reset? How often? |
| Going wrong | Dropped, cable yanked, left in a hot car, a screw overtightened |
| Changing | What is likely to be different next month: another board revision, an added module? |

This is where unstated needs appear: reaching a button, swapping a card, strain on a cable, somewhere to mount it.

**Priorities.** "Best" has no meaning until the user's ranking is known. Offer the usual candidates and ask which matter most: strength, making time and cost, appearance, ease of assembly, cost of hardware, compactness, ease of changing later. Two or three ranked priorities are enough. If the user does not say, state the ranking you assumed.

## 2. Research

Research closes specific unknowns. Name the unknown first.

- **Dimensions and envelopes** of everything on the interface list.
- **Existing solutions.** How do commercial products and published designs handle this? What do reviews and comments say goes wrong with them? This is the cheapest source of both ideas and warnings.
- **Context.** Where it sits, what is next to it, who handles it.
- **Standards and conventions** that apply: mounting patterns, connector keep-outs, thread sizes.

Stop when the remaining unknowns would not change which direction you take. Unknowns that only affect detail can wait.

## 3. Framing

Produce a short written frame. For a simple part this is four lines.

- **Problem statement:** one or two sentences, about the need, without naming a solution.
- **Requirements:** each with an id, marked hard or preference, and written as a test that can pass or fail. A wish such as "robust" or "easy to open" is turned into something checkable: a drop height, a number of tools, a time. These are what concepts are judged against, what the finished design is checked against, and what every later change is checked against. They go into the project record (`project-record.md`).
- **Hard parts:** the two or three questions that decide whether the design works at all. They are usually about how things get together, how they are held, or where two requirements collide. Name them explicitly; effort goes here first.
- **Open questions:** each tagged *ask* (the user knows), *research* (can be looked up), or *test* (needs a rough build or a physical test).
- **Out of scope:** what this design will not try to do.

Show the frame to the user before exploring solutions when the work is non-trivial. A wrong frame wastes everything that follows, and it takes a minute to correct.

## 4. Breaking the problem up

Split when the pieces can be solved mostly on their own. Typical sub-problems for an enclosure: locating and holding the contents; closing and opening; access to ports and controls; heat; mounting or standing; appearance.

- **Fix the interfaces between sub-problems first.** State each one as what one side presents to the other: fixing points, a datum face, an envelope. Each side can then be designed, changed or remade without the other.
- **Order by dependency and risk.** The sub-problem that constrains the others, or that is most likely to fail, goes first.
- **Watch for coupling.** If the answer to one keeps changing the answer to another, they are one problem; solve them together.
- Sub-problems can have their own alternatives and their own rough builds.

Do not split a problem that is small enough to hold in one view.

## 5. Concepts

See `configurations.md` for generating and comparing them, and `visual-review.md` for presenting them as block models.

## 6. Rough builds

When a choice depends on something unknown, do not argue about it and do not build the whole design to find out. Build the smallest thing that answers the question. State the question before building, and decide in advance what result would lead to which choice.

| Uncertainty | Cheapest test |
|---|---|
| Will it all fit; can it be assembled in this arrangement | Block model: plain boxes for each component and the envelope, placed and stepped through the assembly order |
| Does this mechanism or joint work geometrically | That one feature modelled alone, moved through its travel |
| Is it strong or stiff enough | Hand calculation with rough numbers |
| Can it be made this way | Check the block model against the concept rules of the process rule set, or make a small section |
| Will this fit feel right | A piece of the real part, or a gauge (`physical-tests.md`) |
| Which of two arrangements is better in the hand | Quick rough mock-ups of both |

Rules:

- One question per rough build.
- Spend minutes, not hours. No detail: detail belongs to its own stage, on a structure that has passed.
- Throw it away afterwards. Do not grow a rough model into the final one; its structure was not planned for that.
- Record the answer and the decision it led to.

## 7. Converging

Once the user has chosen, write the decision into the project record in a few lines:

- What was chosen.
- Why, in terms of the success criteria and priorities.
- What was rejected and why.
- What was traded away.
- What new information would reopen the choice.

Then move to detail. Keep decisions that are not yet forced open a little longer where it is cheap to do so: narrow by eliminating options that are shown to be worse, not by picking a favourite early.

## 8. Setting the model up for change

Major changes in CAD are costly mainly when the model was not built to absorb them. Before detailing:

- **Start from a layout.** A small set of driving dimensions, planes and positions: the envelope, where each component sits, where the split lines are, where the interfaces between parts lie. Everything else references this. Changing the layout then moves the design with it.
- **Ask what is likely to change** and make those the parameters: the board, the wall thickness, the clearance, the screw size. Things that will never change can be plain.
- **Keep parts that change at different rates separate,** joined at simple, generic interfaces.
- **Structure before detail.** Get the main volumes, splits, walls, supports and joints right and through their gate before any blends, lead-ins or edge treatments. Detail added to a structure that then moves is wasted; a structure that never receives its detail is unfinished.
- **Order features so late changes are local.** Main bodies first, then functional features, then openings, then the detail stage on top.

## 9. Iterating

- Review with the user where direction is set: after framing, at the concept review, and after each large implementation. A review at those points costs minutes; the same correction later costs a rebuild.
- Treat every piece of feedback as a change request and run the steps in SKILL.md: restate the aim, read the record, question the minimal edit, come back first if it is not trivial, re-verify, report.
- Classify feedback by reach: parameter, feature, concept, or frame. Go back as far as it actually reaches, and say that is what you are doing.
- Each iteration ends with something learned and written into the record.
- When the same problem returns after two or three fixes, the cause is upstream.

## Signs the early stages were skipped

- The first arrangement thought of is the one being modelled, and no other was named.
- Nobody can say what "good" means for this part.
- The assembly sequence has not been described in words.
- A hard part is being discovered during detailing.
- The user's corrections are about what the part is for, not about its dimensions.
- Blends and vents exist but the contents have no way in.
- The user is asking why features are the way they are, one by one.
- Nobody can say which requirements the latest change was checked against.
