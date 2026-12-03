# OPERA–LVD timing protocol and proposed decision for Q-0001 / T-0001

Fixed on 2026-12-03 on the research branch for [task #20](https://github.com/clickbytes/time-matters-paradox-studies/issues/20).

## Question and prediction

Does the change in OPERA's fibre-to-master-clock delay measured at reconnection predict the sign and size of the 2011 to early-2012 change in the timing of cosmic muons shared by OPERA and LVD? The working hypothesis is that this local delay suffices within the precision of the published summaries. Assume a stable LVD time reference, comparable mean muon flight geometry, and an adequate OPERA oscillator-drift correction.

## Fixed inputs and contrasts

- Hardware prediction in ns. Use both December 2011 delay measurements in [OPERA, arXiv:1109.4897v4, §6.1](https://arxiv.org/pdf/1109.4897v4#page=19). Define H as delay before minus delay after reconnection. The published 73.2 ns change uses an earlier calibration.
- Muon observation in ns. Use the 2011 row (107 events) and January–March 2012 row (9 events) of [LVD and OPERA, arXiv:1206.2488v1, Table 2](https://arxiv.org/pdf/1206.2488v1#page=18). For d = t_LVD − t*_OPERA, define D as mean(d) in 2011 minus mean(d) in 2012. The star includes the authors' oscillator correction. A late timing reference makes the assigned OPERA event time earlier, so the local model predicts D = +H. A change confined to CERN neutrino propagation predicts D = 0 for cosmic muons.
- This is a retrospective model check (novelty `known`). The authors already reported −(73 ± 9) ns for their broader A-minus-B contrast. Its events overlap this check. Fix both selected rows before calculating.

## Decision and output

For each prediction, accept compatibility when the absolute residual is at most three times the sum of the quoted uncertainties entering that residual. Use D − H and all four uncertainties for the local model, D and the two muon errors of the mean for zero. Keep the two event RMS values separate. The sum conservatively accommodates unknown correlations among the reported terms. The factor three is the project's criterion.

Only +H passes: the control favors the local explanation. Only zero passes: the control counts against the working hypothesis. Both pass: insufficient sensitivity. Both fail: neither description suffices under the assumptions. A local residual outside its bound counts against sufficiency in either case.

Deliver an English report, a standard-library Python script with a synthetic OPERA timestamp sign check, and a generated table of contrasts, residuals, thresholds and decisions. Compute the smallest between-period LVD shift that changes the zero classification, and compare it with the stability evidence for these periods. Formal adoption and release await the version branch and the author's merge.

Records: Q-0001, T-0001 (formulation), Q-0004 (test question), T-0002 (research task), C-0004 through C-0006 (assumptions).
