# General rules: assembly, making and use

## Arrangement

- **AS1** {concept} The assembly sequence is written in words, with the direction each part moves, and every part can reach its place in that order.
- **AS2** {concept} Each part has a named manufacturing process and a way of being made by it that the process rule set allows.
- **AS3** {concept} For each part, what stops it moving in each direction is named.
- **AS4** {concept} Everything that must be reached in use or service is listed with how it is reached: ports, controls, fasteners, replaceable or adjustable items.
- **AS5** {concept} The environment of use is stated (temperature range, moisture, sunlight, impact, vibration, chemicals) and the material suits it.
- **AS6** {concept} Anything that stands or hangs by itself is stable in every state of use, including with cables pulled, controls pressed and doors open.
- **AS7** {concept} The effect of the most likely future change has been considered: which parts would have to be remade.

## Geometry as built

- **AS8** {structure} Every bought or existing item is in the model as a body with its full envelope, from measured or datasheet dimensions: connectors, mating plugs, cable bend room, moving ranges.
- **AS9** {structure} Each designed part is one valid closed body whose size and volume match the plan, in sane units.
- **AS10** {structure} No two bodies interfere, bought items included; the check was shown able to fail with a planted fault; every intended overlap is named.
- **AS11** {structure} Every part has been stepped along its real insertion path with only the parts present at that stage of assembly.
- **AS12** {structure} Every moving part has been swept through its full travel to its physical stops, for collision and for smallest running gap.
- **AS13** {structure} No part can be fitted the wrong way round or in the wrong place, unless it makes no difference.
- **AS14** {structure} Every hole and passage is open along its real axis, and every wall expected to be solid is solid.
- **AS15** {structure} Every requirement in the project record has a current status with its evidence.

## Detail

- **AS16** {detail} Each part has been looked at alone from two opposite corners, and in a section through its busiest plane, with the fixed questions in `verification.md`.
- **AS17** {detail} Parts that look alike can be told apart, and parts whose orientation matters are marked.

## Before making

- **AS18** {release} The interference and insertion-path checks have been re-run on the final geometry, after all detailing.
- **AS19** {release} Assembly instructions exist, in order, including anything that must be done before finishing.
- **AS20** {release} What is exported for making matches the model that passed: the same version, the right units, every part present once.

## Supporting material

**Five questions that catch most bad arrangements** without any modelling: Can every part reach its place in a simple motion? What stops each part moving in each direction? Does every part have a sensible way to be made? Can every fastener be reached, every port used, every serviceable item removed? If the most likely change happens, how much is remade? An arrangement that cannot answer the first is not an arrangement.

**Insertion path.** A part that fits in its final position may have no way to get there. Overhanging features on the entering part, lips, bosses and neighbouring parts all sit in the path. Step the part in increments along the direction it really moves, and repeat after any change to what it passes.

**Positive control.** An interference check that reports nothing proves little until it has been seen to report something. Move one body into another once and confirm it is caught.
