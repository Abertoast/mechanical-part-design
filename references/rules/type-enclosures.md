# Rules for enclosures and housings

Use this set when the part houses something: a circuit board, a module, a battery, a display, a sensor, a mechanism.

## Arrangement

- **EN1** {concept} How the contents get in is decided and described as a path: straight in, tilted in, slid in from an end, or captured between two halves.
- **EN2** {concept} What holds the contents is named for every direction, including against the force of a plug being pushed in or pulled out.
- **EN3** {concept} What gives off heat inside, and roughly how much, is known, and there is a path for that heat to leave.
- **EN4** {concept} Things that will change at different rates are in different parts, joined at a simple interface.
- **EN5** {concept} Everything that must pass through the wall is listed: ports, cables, controls, indicators, light, sound, air, antennas' line of sight.

## Geometry

- **EN6** {structure} Every case feature is derived in the model from the enclosed item's own geometry (its hole positions, its connector positions), not typed in separately.
- **EN7** {structure} Mating plugs, removable cards part-way out, and any add-on are modelled as bodies along with the contents.
- **EN8** {structure} Supports sit at the contents' real mounting points, lift them clear of whatever is underneath, and clear nearby components on both faces.
- **EN9** {structure} No boss, post or lip collides with the contents or with their insertion path.
- **EN10** {structure} Each opening is sized for the mating plug's body, not for the socket, and is positioned from the contents' own datum.
- **EN11** {structure} Each plug can seat fully, given how far its socket sits behind the outer surface.
- **EN12** {structure} There is room behind each plug for its cable to bend, and each removable card or cell has access for fingers or a tool and room to travel.
- **EN13** {structure} Each control has matched travel and a stop; each indicator can be seen; each window is cut to the measured active area at its measured offset; each sensor's whole field of view is clear.
- **EN14** {structure} Air enters low and leaves high on opposite sides, passing the warm parts; any fan has a free intake and an exhaust path.
- **EN15** {structure} Openings are small enough for the setting: fingers, dust, water, dropped screws.

## Detail

- **EN16** {detail} Edges of openings that plugs, cables or fingers pass are eased, and ports and controls are marked where the user needs it.

## Before making

- **EN17** {release} If anything inside runs warm, the thermal design is stated as unverified and is on the physical test list with the real hardware.

## Supporting material

**Getting the contents in** is the question most often missed. Connectors usually overhang the board edge. If they must end up inside wall openings, the board cannot be lowered straight down past a closed wall. Options: open the wall above the overhanging connectors to the rim and let the lid close the gap (one opening for a row of adjacent connectors; rule ST15 covers what is left between openings); leave clearance opposite to tilt or slide the board in, and check that path; keep connectors behind the inner wall face and let plugs reach in; split the enclosure at the connector centreline.

**Holding a board.** A board that only sits in a pocket lifts when a cable is pulled. Stand it off the floor far enough to clear underside pins and slots, commonly 3 to 5 mm.

**Openings.** The plug's moulded body is what passes through the wall. A USB-C socket opening is about 8.3 x 2.6 mm; the plug body on many cables is 12 x 6.5 mm or more. Micro-HDMI and barrel plugs vary widely. If the socket face sits several millimetres behind the outer surface, the plug body must enter the opening: bring the socket forward, thin the wall locally, or widen the opening. Position openings from the board's own datum and port heights from the board's top face.

**Controls and windows.** Tactile switches travel about half a millimetre. A display's active area is usually not centred on its module; leave room behind for its flex cable. A sensor or camera needs a clear cone wider than the lens.

**Heat.** A closed housing of an insulating material only lets heat out by moving air. A few watts in a sealed plastic box can raise the inside by tens of degrees. Vents all at one height do little. A perforated area passes less air than its open fraction suggests. A fan pressed against a solid wall moves nothing. There is no simple reliable rule linking watts to vent area: say the thermal design is unverified and test it.

Standard axial fan hole spacing (square pattern): 25 mm fan 20; 30: 24; 40: 32; 50: 40; 60: 50; 80: 71.5; 92: 82.5; 120: 105 mm. Screws are M3 up to about 50 mm fans and M4 above.

**Shell and carrier.** The outer shell is slow to make and should be made once. Mounts for components whose dimensions are unverified or may change go on a small carrier that fixes into the shell at a few generic points; when a component changes, only the carrier is remade. Keep in the shell only what is tied to the outside.
