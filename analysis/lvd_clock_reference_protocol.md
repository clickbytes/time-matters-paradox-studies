# LVD timing-reference comparison protocol

Fixed on 2026-12-03 for task #21, before calculating the difference of the published residuals.

## Question and model

Can LVD’s independent CNGS neutrino time-of-flight checks at the end of 2011 and in May 2012 bound a persistent common LVD timing-reference shift of +37 ns, the amount that would bring the zero model to the acceptance boundary in Q-0005? Treat the published neutrino residual relative to light flight time as a timing-reference diagnostic, conditional on the source’s assumptions about neutrino propagation, the CERN timing system, the CERN–LNGS link, and the baseline.

The inputs are from S-0016, arXiv:1208.1392v2. At the end of 2011, the reported residual is +3.1 ns with uncertainties ±5.3 ns statistical and ±8 ns systematic. In May 2012, it is +0.9 ns with uncertainties ±0.6 ns statistical and ±3.2 ns systematic.

## Fixed comparison rule

Define E as the end-of-2011 residual minus the May 2012 residual. Use all four published uncertainty terms and the same conservative rule as the OPERA–LVD check: compatibility means the absolute residual is no greater than three times their sum. Compare E with both zero and +37 ns. If only one prediction passes, the endpoint measurements distinguish them. If both pass, they do not distinguish a persistent endpoint shift of this size. In either case, check whether these dates bound the 2011 and January–March 2012 muon periods. A May measurement cannot exclude a temporary shift in January–March that had ended by May.

## Inputs and provenance

- LVD Collaboration, arXiv:1208.1392v2, p. 2: end-of-2011 result for 32 beam events.
- LVD Collaboration, arXiv:1208.1392v2, pp. 2 and 4: May 2012 GNSS/Rubidium timing setup, 48-event result and systematic budget.
- The source version, PDF size and SHA-256 are in S-0016. Timing inputs remain in ns.

This is a review of published timing checks, not a new neutrino-velocity measurement. The publication gives the two endpoint results. The derived difference and threshold are to be recorded in the generated table and claim C-0008.
