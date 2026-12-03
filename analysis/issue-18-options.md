# Issue #18 feasibility options

**Review date:** 2026-12-03  
**Question:** Which paradox provides a feasible way to distinguish a propagation-path contribution from a detector-local effect?  
**Decision state:** No physical hypothesis or paradox has been selected. Under the author's explicit instruction to proceed autonomously for one hour, D-0002 selected the published MINOS 2012 time-of-flight summary as a bounded model check; I-0002 and C-0003 record its completion. This selection reproduces a known calculation and does not determine the project's physical scope. Q-0001 and T-0001 remain open for the first physical hypothesis.

## Comparison cards

| Candidate | Closest precedent and actual readout | Mechanisms and local element | Independent control / feasibility | Novelty and decision needed |
|---|---|---|---|---|
| Reproduce the 2012 MINOS time-of-flight result | [S-0003](../sources/S-0003.md), [S-0004](../sources/S-0004.md). Readout: near/far neutrino arrival-time difference and auxiliary detector latency, in ns; derived (v/c-1), dimensionless. | Beam flight time can be distinguished from portable-detector/readout latency and clock-transfer terms. Local elements are the scintillator/PMT/electronics latency, clock transfer, and detector timing chains. | Auxiliary portable detectors were measured at near and far sites; near/far subtraction and GPS/two-way time-transfer checks were reported. A literature reproduction is feasible. Raw-data access and whether sufficient calibration tables are public were not established in this review. | Known measurement; reproduction is a model check, not a new effect. Best-defined option if the author wants the clearest path-versus-latency case. A novel proposal needs to name a predicted departure from this analysis. |
| Reproduce or extend Super-K solar day/night analysis | [S-0002](../sources/S-0002.md). Readout: solar-neutrino elastic-scattering event rate versus solar zenith angle and day/night asymmetry in percent. | Earth-matter propagation changes the expected rate; detector directional energy scale, backgrounds, water absorption, and reconstruction can also change the measured rate. | The published analysis models directional systematics and energy response. Distinguishability is conditional on independently validating direction-dependent response with enough precision. Data access and reanalysis requirements were not established here. | A 2.7σ indication is an existing precedent, not a new confirmation. A new claim needs a concrete local response and a predicted difference beyond the published uncertainty budget. |
| Reproduce the MINOS sidereal-rate search | [S-0007](../sources/S-0007.md). Readout: event rate per proton on target versus local sidereal phase, with Fourier amplitudes. | A specified SME propagation model predicts phase-dependent flavor transition probability and therefore rate; event selection/acceptance can also vary with time. | The paper reports phase bins, injection sensitivity and environment checks. Raw data and precision for an independently controlled reanalysis were not assessed. | Known model check with a null result at the reported sensitivity. It does not test a general local clock or CMB-linked mechanism. A proposal must predict a signal outside the already constrained model or provide a new independent control. |
| Use optical clock comparisons for a clock/potential question | [S-0005](../sources/S-0005.md), [S-0006](../sources/S-0006.md), [S-0010](../sources/S-0010.md), [S-0013](../sources/S-0013.md). Readout: oscillator or clock frequency ratio, dimensionless; potential difference may be inferred or independently measured. | Clock frequency response to motion or gravitational potential can be compared with modeled effects. The local elements are the clock transition, oscillator/maser, link, and readout. | Chou provides controlled motion/elevation comparisons; Grotti (2024) and Nosske et al. (2026 preprint) compare clock-derived frequency shifts with independent geodetic potential. Cost and expertise are materially higher for a new clock experiment; this review did not estimate a budget. | Relevant only if the scope is clock response or potential measurement. These precedents do not by themselves distinguish neutrino path propagation from detector-local response. |

## Candidate cards (issue #18-A)

### Chapter-scope check

On 2026-12-03 I fetched the current descriptions of P01–P14 (GitHub issues #1–#14). Each says only that the chapter identifier is a workstream whose scope and questions are to be added as the author defines them. None names a measurement, mechanism, or prediction. The chapter IDs therefore provide no basis for assigning a case or deriving a paradox; the options below remain source-based examples.

### Candidate 1 — MINOS 2012 time-of-flight model check (completed)

1. **Case and provenance.** MINOS near/far timing campaign, S-0003/S-0004; the project choice is D-0002, the question is Q-0003, and the completed calculation is I-0002/C-0003. It is a measurement example from #17, not an author-defined paradox.
2. **Closest precedent.** The 2015 MINOS paper reports a 2.4 ns near/far neutrino-versus-light residual with 0.1 ns statistical and 2.6 ns systematic uncertainty; the 2014 calibration report gives a 24 ± 1 ns relative auxiliary-detector latency. The papers describe the same March–April 2012 campaign.
3. **Readout.** The detector records neutrino interaction hit timestamps. The published summary reports `t_nu = 2,449,313.9 ns`, corrected light travel time `t_c = 2,449,316.3 ns`, and `delta = t_c - t_nu = 2.4 ns`; the speed ratio `(v/c)-1` is derived and dimensionless.
4. **Competing mechanisms.** Propagation changes the near-to-far flight time. A local timing contribution can arise from scintillator/PMT/electronics latency or from clock-transfer offsets. The project has not specified a new local mechanism or a parameter that predicts a departure.
5. **Comparison and controls.** Portable MINOS-style auxiliary scintillator/readout assemblies measured relative latency at the near site; one assembly was transported to the far site and the measurement repeated. GPS/atomic-clock links, two-way fiber/satellite transfer, and a surveyed baseline provide timing and distance references. These checks are described in the same campaign's technical paper.
6. **Predicted difference.** For the authorized reproduction, the pre-result prediction was that rounded timing values give about `9.8e-7` with uncertainty about `1.1e-6`, rounding to the published `(1.0 ± 1.1)e-6`; the calculation met that criterion. No distinct prediction for a new propagation or local mechanism was supplied.
7. **Feasibility.** The rounded published inputs are accessible and the script reproduces the summary. Table 1 lists the dominant ±1σ systematic terms as 2.3 ns (FD survey), 1.0 ns (relative latency), 0.6 ns (FD surface/underground TWTT), and 0.5 ns (GPS transfer); their quadrature, 2.63 ns, is consistent with the 2.6 ns reported in Section IV after rounding. The same-campaign calibration report S-0003 gives a 1.3-1.5 ns timing-only systematic contribution, consistent with quadrature of the three non-survey terms (1.27 ns). These agreements support quadrature as an inference, but neither checked text states the covariance assumptions or combination rule; S-0004 labels its entries dominant, while S-0003 does not state whether its table is exhaustive. Raw event data and an independent event-level analysis were not established as available.
8. **Difference from precedent.** This is a reproduction of known published arithmetic, novelty `known`; it is a model check and is not evidence for a new effect.

### Candidate 2 — Super-Kamiokande solar day/night rate

1. **Case and provenance.** The named published case is Super-Kamiokande's solar-neutrino day/night elastic-scattering analysis, S-0002. It is not assigned to an undefined project chapter.
2. **Closest precedent.** Renshaw et al. fit the solar-zenith-angle variation and report a day/night asymmetry of `(-3.2 ± 1.1(stat) ± 0.5(sys))%`, a 2.7σ indication of terrestrial matter effects.
3. **Readout.** The detector records electron recoil events; the analysis forms rates `r_D` and `r_N` and reports `A_DN=(r_D-r_N)/[(r_D+r_N)/2]` in percent. The amplitude fit is model-dependent on the expected zenith-angle shape and oscillation parameters.
4. **Competing mechanisms.** Earth-matter propagation changes flavor and the expected interaction rate. A local contribution could arise from directional energy scale, water transparency, backgrounds, event selection, or timing/reconstruction response.
5. **Comparison and controls.** Day events have `cos(theta_z) <= 0`; night events have `cos(theta_z) > 0` and include an Earth path. The same detector samples both, but direction and detector phase can change response; the paper estimates systematics by phase and explicitly models energy scale, resolution, backgrounds, selection, and Earth model.
6. **Predicted difference.** The published oscillation model expects about `-3.3%`; the measured amplitude fit is `-3.2%`. The project has no separate local-response model, so no new difference is predicted. An independent directional calibration with stated precision would be needed to test a new local mechanism.
7. **Feasibility.** The summary and systematic tables are public. Public raw-data access and the feasibility of a fresh reanalysis were not established. The published systematic uncertainty is 0.5 percentage point on the combined amplitude-fit result.
8. **Difference from precedent.** Reproducing the published result would be a known model check. Novelty of any new prediction remains `unknown`; same-detector day/night sampling alone does not establish identical response.

### Candidate 3 — MINOS sidereal-rate search

1. **Case and provenance.** The MINOS Far Detector search for Lorentz invariance and CPT violation, S-0007.
2. **Closest precedent.** The paper searches for sidereal modulation of the normalized event rate per proton on target using 16 phase bins and Fourier components, under specified SME oscillation terms.
3. **Readout.** Selected charged-current neutrino events produce a rate per proton on target; fitted Fourier amplitudes are fractional-rate quantities versus local sidereal phase.
4. **Competing mechanisms.** The tested SME terms modify a calculated flavor-transition probability. Time-dependent detector acceptance or event selection could also change the measured rate.
5. **Comparison and controls.** The analysis bins one detector's event sample in sidereal phase and performs site/environment checks; the paper uses simulated signal injections to characterize sensitivity.
6. **Predicted difference.** The published model predicts a phase-specific sinusoidal pattern. The project has no separate local-response prediction or independent time-matched detector control.
7. **Feasibility.** The paper reports 68% probability of detecting a sinusoid with amplitude 9% of the mean rate. Raw data and precision for an independently controlled reanalysis were not established in this review.
8. **Difference from precedent.** A reproduction is a known model check with a null result at the reported sensitivity. It does not test a general local clock or CMB-linked mechanism.

### Candidate 4 — Optical clock frequency/potential comparison

1. **Case and provenance.** Chou et al. (S-0006), Grotti et al. (S-0010), and Nosske et al. (S-0013, arXiv preprint v1, 2026).
2. **Closest precedent.** Chou et al. compare Al+ clock frequencies under controlled ion motion and a 33 cm table move. Grotti et al. and the 2026 preprint compare clock-frequency shifts with independent geodetic potential estimates over distant sites.
3. **Readout.** The observable is a fractional frequency ratio, dimensionless. The geodetic reference is a separately determined potential difference; Nosske et al. distinguish gravitational and centrifugal-potential terms.
4. **Competing mechanisms.** The physical model compares kinematic and gravitational contributions. Local elements include clock transition, oscillator/reference clock, fiber link, frequency comb, and frequency readout.
5. **Comparison and controls.** Chou uses one clock pair across controlled motion and height conditions. Grotti/Nosske use remote and co-located clock comparisons plus independent geodetic estimates; the 2026 article is a preprint and not neutrino measurement work.
6. **Predicted difference.** Published relativity models predict a fractional frequency shift tied to velocity or potential; no project-specific alternative prediction exists.
7. **Feasibility.** Existing measurement tables and controls are described in the papers. A new experiment would require optical clocks, stable long-distance fiber links, geodetic inputs, and specialized analysis; no project budget or apparatus access is known.
8. **Difference from precedent.** These are clock/redshift tests and model checks, not a path-propagation-versus-neutrino-detector comparison. Novelty for any proposed clock question remains `unknown`.

## Candidate challenge (issue #18-B)

- **Could a local parameter reproduce the signal?** Yes. A timing offset can shift a time-of-flight residual; directional detector response can shift a day/night rate. MINOS's auxiliary detector latency and clock-transfer work, and Super-K's directional-systematics budget, address specified nuisance terms. Neither paper tests every possible local mechanism.
- **Is the reference independent?** MINOS reports multiple synchronization methods and a portable latency measurement, but the result and calibration report concern the same campaign. Super-K's day/night comparison uses the same detector, with systematics modeled rather than an independent second detector. The optical-clock studies provide independent geodetic potential references, but measure another observable.
- **Would the difference be visible?** For the MINOS summary reproduction, the published total systematic uncertainty is 2.6 ns and dominates the 0.1 ns statistical term. Quadrature of the four dominant entries in Table 1 gives 2.63 ns, consistent after rounding; the 2014 calibration report's timing-only range is also consistent with quadrature of the three non-survey terms (1.27 ns). Neither checked paper states the combination rule or covariance, and the rounded-summary script cannot independently assess this budget. Super-K reports 0.5 percentage point systematic uncertainty and 2.7σ significance. The MINOS sidereal paper reports 9% of mean rate as its 68% detection threshold. A new project's signal size cannot be assessed until it is specified.

The selected MINOS calculation is therefore feasible as a model check. It does not by itself identify a new propagation/local-response distinction. The Super-K rate is the closest precedent for a path-dependent neutrino signal in an event-rate observable, but a new test would need a defined local response and an independent directional calibration whose uncertainty is small enough to separate the predictions. On current evidence, a new physical iteration is not identifiable.

## Feasibility assessment

The MINOS time-of-flight comparison has the most explicit measured split between path flight time and local detector latency in the reviewed set. Its timing controls are concrete and its result is reproducible in principle from the paper, but a reproduction would check an existing result and may be limited by access to raw data and detailed calibration inputs. It cannot be treated as evidence for a new mechanism.

The Super-K day/night analysis is a closer example of path-dependent neutrino propagation affecting a detector event rate, but the measured rate also depends on directional response. Its published systematics make the distinction conditional: another analysis can decide between mechanisms only if its independent calibration and precision separate the predicted rate patterns. Neither same-detector operation nor a sidereal/day-night pattern alone identifies a detector-independent cause.

The MINOS sidereal result tests a specified model with a reported sensitivity. It cannot settle an unspecified CMB or detector-local proposal. Optical-clock work provides examples of frequency comparison and independent potential checks, but measures a different observable and would entail a different project scope.

No reviewed candidate can be called novel for this project: the proposed readout and prediction have not been supplied, and this bounded search is not a priority search. Novelty remains `unknown` pending a specific hypothesis and literature search.

## Recommendation and remaining author choice (issue #18-C)

The autonomous one-hour work selected the reproduction route for the MINOS 2012 timing summary: success meant reproducing the published rounded central speed ratio and uncertainty. D-0002 fixed that choice, I-0002 fixed its prediction before calculation, and C-0003 records the reproduced result. This model check is complete.

For further work on the physical hypothesis, the recommendation is to **postpone a new physical iteration** until the author states the readout, conditions, local mechanism, independent reference, and predicted departure or falsifier. Super-K day/night is the closest reviewed neutrino-rate example, but the size of any distinct local response and the independent calibration needed to separate it remain unspecified. This boundary is recorded in Q-0001/T-0001; no new physical claim or novelty designation is made here.
