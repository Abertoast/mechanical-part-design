# Intake and measurement

## What to ask, and what not to

Settle intake in one short exchange. Ask about function and interfaces, which only the user knows. Decide wall thickness, radii, orientation and process settings yourself and state them; asking the user to make engineering choices wastes their time and hides your reasoning.

Ask:

1. **Function.** What does it hold, protect, mount or connect? What does it attach to?
2. **Interfaces.** List every place the part touches something real. Read the list back.
3. **Mating parts.** Model or part numbers, so a datasheet can be found. A reference photo if the shape is unusual.
4. **Loads.** Size, direction, steady or shock, and how long. "A phone resting on it" and "someone will lean on it" are different parts.
5. **Installed orientation.** Which way is up, where gravity and cables pull.
6. **Assembly.** Which fasteners are available, from which side they go in, whether it must be opened again and how often.
7. **Environment.** Temperature (car interior, sun, warm electronics), outdoors, moisture.
8. **Making it.** The manufacturing process and the machine or supplier, its size limits, the material, how many will be made, and any finishing afterwards. See `manufacturing-processes.md`.
9. **Appearance.** Visible and cosmetic, or purely functional. Which faces show.

Do not ask for anything a physical test answers better. The clearance a particular machine needs is found with a gauge, not by asking.

If inputs conflict or a missing dimension changes the result, ask. If you choose a value instead, it is an assumption and is reported as one.

Restate spatial instructions in axis terms before acting ("the USB port faces -Y, the lid lifts off in +Z"). If the user corrects the same placement twice, stop and ask which faces or edges mate.

## Measurement requests that cannot be misread

Most failed first parts come from a measurement that was taken correctly but meant something different from what the model assumed. A definition is part of the measurement.

- Give the user a numbered list, one dimension per line. Each line says what, where on the part, and between which reference points.
- State the reference explicitly: outer edge to outer edge; centre to centre; from a named board edge to the port centre; height of the port centre above the top face of the board; thickness at the thickest point including any cable bulge.
- Offer the measurement that is physically easy. Hole centres cannot be caliper-measured; ask for outer edge to outer edge of the two holes plus the hole diameter, and subtract one diameter in visible arithmetic.
- Ask for a photo with the caliper in place for anything that could be defined two ways.
- Ask for three readings of each critical dimension. Use the **largest** for something that must go inside the part and the **smallest** for something the part must go inside. A wide spread between readings means the measurement itself is unreliable.
- Tape or ruler measurements are good to about half a millimetre. Record that.

## Sources and how to rank them

1. The user's measurement of the actual object.
2. The manufacturer's mechanical drawing or datasheet.
3. A published 3D model of the part (may be illustrative only; check key dimensions).
4. A value from memory: not acceptable for geometry. Mark it a placeholder.

When a measurement and a datasheet differ by more than about half a millimetre, ask for a re-measure and record both. Datasheets give nominal sizes and often leave out bulges, flex cables, solder joints and manufacturing variation. Clones of popular boards vary; re-measure.

## The full envelope of a bought part

A motor is not a cylinder and a board is not a rectangle. Collect:

- The outline, and the height of the tallest component on each side.
- Everything that overhangs the outline: connectors, antennas, buttons, heat sinks.
- What sticks out underneath: through-hole pins, a card slot, solder tails.
- The mating half of every connector: the plug body and overmould, plus cable bend room behind it. The plug sets the size of the opening, not the socket.
- Mounting holes: diameter, positions from a named corner, and any keep-out around them.
- For anything that moves or is inserted later (a memory card, a battery): the space it sweeps through.
- For motors, sensors and displays: body diameter behind the face, rear sections, wire exits, shaft offset from the body centre, active area offset from the module centre.

Cross-check before modelling: hole spacing must be smaller than the board dimension it lies along; a port position plus its width must lie inside the edge. If two numbers cannot both be true, stop and ask.

## Recording

Keep three layers, in this order, and never mix them:

1. **Measurements**: value, definition in words, source. Never adjusted.
2. **Parameters**: your design choices. Walls, clearances per fit class, radii, fastener sizes, process limits.
3. **Derived dimensions**: computed from the first two. No literal numbers below this point.

Tag each real-world number `MEASURED`, `DATASHEET`, `STANDARD` or `PLACEHOLDER`. Keep an open-items list of every placeholder and unverified fit until it is closed. A placeholder that silently feeds a fit is one of the most common ways a design goes wrong.

Tag each design dimension **fixed**, **minimum** or **free**, with its reason. Free dimensions are where judgement goes; do not default them to "as compact as possible" or "as chunky as possible" without a reason.

Useful scale references when working from a photo: a bank card is 85.60 x 53.98 mm; a USB-C socket opening is about 8.3 x 2.6 mm; a USB-A plug is 12.0 x 4.5 mm; an AA cell is 14.5 x 50.5 mm. Photos do not give heights.
