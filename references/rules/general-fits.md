# General rules: fits, clearances and tolerances

Applies to every interface: between the parts being designed, and between them and anything bought or already made.

## Interfaces

- **FT1** {concept} Every interface is listed with what it must do: drop in freely, slide, locate without play, hold by friction, press permanently, seal, or never touch.
- **FT2** {structure} Each fit has a required smallest and largest gap, stated as per side or total.
- **FT3** {structure} The limits of each fit are worked out from both parts' size ranges, using the process's achievable tolerance and bias and the datasheet tolerance of bought parts, and both limits meet the requirement.
- **FT4** {structure} Every gap or alignment that depends on more than one dimension has a worst-case stack-up.
- **FT5** {structure} Both sides of each interface are driven by the same dimension in the model.
- **FT6** {structure} Critical features are dimensioned from the surface that physically locates the part.
- **FT7** {structure} Parts that must not touch stop a real distance apart, and parts that should seat do touch: no fit relies on two faces sharing a plane.
- **FT8** {structure} Close fits between different materials have been re-checked at both ends of the temperature range of use.
- **FT9** {structure} No clearance or fit value has been carried over from another fit class, another process or an earlier design without being verified for this one.

## Detail

- **FT10** {detail} Everything that inserts into something has a lead-in on one of the two parts.
- **FT11** {detail} Coatings, finishing and later operations that change a fit surface (paint, plating, inserts, machining after forming) are allowed for in the fit.

## Before making

- **FT12** {release} Every fit whose function depends on feel, friction, a press or a snap is on the physical test list with a pass criterion in observable terms.

## Supporting material

**The method.** Say what the joint must do: that is the fit class. Write the requirement as a smallest and largest gap (negative means interference). Then:

- smallest gap = smallest hole minus largest shaft
- largest gap = largest hole minus smallest shaft

A nominal that looks fine can have a worst case of zero. Correct for any systematic bias of the process first, then apply the clearance: these are two separate adjustments. State whether a value is per side or total, and whether it is the size as drawn or the size intended as made.

Standard fit tables for machined parts (H7/g6 and similar) apply to processes that can hold tens of micrometres. For anything coarser, the method transfers and the tables do not; they remain right for the precise bought parts a coarser part mates with.

**Stack-up.**

1. Name the gap and its limits.
2. Write the loop in words, from one side of the gap around to the other.
3. Give each dimension a sign: +1 if making it bigger opens the gap, -1 if it closes it.
4. Give each a tolerance: from the process rule set for made dimensions, from the datasheet for bought ones. Say which are assumed.
5. Worst case: add all the tolerances. Gap limits = nominal gap plus or minus that sum. This is the basis for accepting a design.
6. Root sum of squares only as a supplement, for long chains of independent dimensions, after removing known bias. Enter bias as a shift of the nominal, not as tolerance.
7. If worst case fails, act on the largest contributor first, or add adjustment: a slot, a shim, a compliant pad, more clearance where slop is harmless.

Bookkeeping that prevents wrong answers:

- A width controls size, not position. Two parts of the right width can still be offset.
- Do not assume a part sits centred in its clearance unless something centres it.
- The same dimension appearing twice in a loop cancels; two features that merely share a nominal size are separate variables.
- The distance between two features each located from the same datum carries only those two tolerances.
- Check the stack at both ends, not only the nominal.

**Thermal.** Length at temperature = length x (1 + coefficient x temperature change). Apply it to both parts and recompute the gap. Approximate coefficients per degree, x 10^-6: PLA 68, PETG 60, ABS 70 to 90, nylon 80 to 100, aluminium 23, steel 12, glass-epoxy circuit board 14.
