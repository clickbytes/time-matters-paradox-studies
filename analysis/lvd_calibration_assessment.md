# Can calibration of the LVD clock change the shared-muon result?

**Answer to Q-0006.** The public candidates reviewed on 2026-12-03 do not provide either two comparable mean offsets with uncertainties or a bound covering the selected events. The signed difference L has no calibrated interval from this search. Consequently +37 ns remains possible, and the search cannot exclude any part of the +37 to +163 ns range that would admit zero. The data also leave open offsets outside that range. Attribution to OPERA remains conditional on the stability assumption C-0004. [Search log and candidate measurements](lvd_calibration_search.md) · [C-0004](../claims/C-0004.md)

## What the calibration must measure

The observable for a shared muon is its LVD timestamp minus its oscillator-corrected OPERA timestamp. A positive offset in the LVD clock increases that observable. Let L be the mean LVD offset for the 2011 events minus the mean for the January–March 2012 events, both measured against an independent reference. The corrected contrast is therefore D − L. The two samples contain 107 and nine events respectively. [S-0015, Eq. 1, Fig. 15 and Table 2](../sources/S-0015.md)

To estimate L from monitoring, one needs offsets at the selected event times, or enough coverage and a justified bound on variation to represent those events. A calendar average requires justification when there are gaps or the events cluster in time. A change of timing hardware requires a measured transfer between configurations before combining readings. For eligible means with quoted uncertainties, the protocol takes their signed difference and extends it on each side by three times the sum of those uncertainties. [I-0004, prediction and method](../iterations/I-0004.md)

## Signed decision boundary

The published means give D = 667 − 567 = +100 ns. The inclusive residual limit for zero is 3 × (5 + 16) = 63 ns. Thus zero passes for +37 ≤ L ≤ +163 ns. Both boundaries matter. [Published inputs and fixed criterion](opera_lvd_table.md)

At L = +37 and +163 ns, the residuals are +63 and −63 ns respectively. Both pass. Moving 0.01 ns outward at either boundary gives a residual magnitude of 63.01 ns, which fails. A hypothetical calibration interval from +40 to +50 ns would exclude +37 ns and still admit zero throughout. A measured interval wholly outside the pass range would exclude zero throughout. An interval crossing either boundary would leave the classification dependent on the true offset.

## Coverage of the selected events

The published run bounds overlap from 1 January through 7 December 2011 and from 9 January through 2 March 2012. The corresponding common live times were 336.9 and 50.8 days. A monitoring average over all calendar days would give weight to times when the detectors were not running together. The individual tower clocks share one external master, so a change common to all three cancels when tower times are subtracted. Their relative stability and the approximately 50 ns accuracy per event cannot supply a common-clock uncertainty for either sample mean. [S-0015, pp. 8 and 10, Table 1](https://arxiv.org/pdf/1206.2488v1#page=8)

The end-of-2011 beam test measures a short run. The later LVD beam test used upgraded counters and the new High Precision Time Facility on 10–24 May 2012, after the last common live day. Its 1.5 ns RMS describes repeated LED measurements of one counter during the May run. The note added in proof revises the May beam residual after a CERN delay calibration. Both the main-text and revised values describe that same May run. [S-0016, pp. 2, 4 and 5, Fig. 4 and note added in proof](https://arxiv.org/pdf/1208.1392v2#page=2)

The Borexino facility paper dates operation there to March 2012. Its published fibre-delay trace starts on 21 March, after the shared-muon run ended, and measures variations in the Borexino optical paths. OPERA also monitored an ESAT receiver against a PolaRx2e. Applying those readings would require a documented timing connection to the LVD master and values representative of the two LVD samples. [S-0017, abstract and Fig. 3](https://arxiv.org/pdf/1207.0591v2#page=6) · [S-0014, §6, Fig. 6](https://arxiv.org/pdf/1109.4897v4#page=15)
