# Working hypothesis

**Version:** 0.2.0

## Statement

The change in delay in the OPERA GPS-fibre-to-master-clock path caused by the improperly connected fibre is sufficient, within the published measurement uncertainties, to explain the difference between the corrected means of OPERA–LVD cosmic-muon timing in 2011 and January–March 2012.

## Assumptions

- [C-0004](claims/C-0004.md): the mean LVD time-reference offset is stable between the selected periods at the precision needed for the contrast.
- [C-0005](claims/C-0005.md): the selected muon samples have comparable mean flight paths.
- [C-0006](claims/C-0006.md): the published OPERA oscillator-drift correction is adequate for the period contrast.

These are assumptions, not findings. The available endpoint timing checks do not bound an LVD shift specific to January–March 2012 ([C-0008](claims/C-0008.md)); attribution to OPERA therefore remains conditional.

## Falsifier and scope

For `H`, the 2011 OPERA fibre delay before reconnection minus its value after reconnection; and `D`, the 2011 mean minus the January–March 2012 mean of `t_LVD − t*_OPERA`, the fixed compatibility criterion counts the sufficiency claim against if `|D − H| > 65.4 ns`, provided C-0004 through C-0006 hold. The result currently recorded in [C-0007](claims/C-0007.md) is within that limit. If one of the assumptions fails, the attribution remains unresolved rather than passing or failing this conditional hypothesis.

The statement concerns only this OPERA timing path and these two cosmic-muon periods. It makes no claim about neutrino propagation. The mechanism is known in the literature; this project's result is a retrospective model check, not an independent replication or a claim of novelty. [D-0003](decisions/D-0003.md) adopts this formulation.
