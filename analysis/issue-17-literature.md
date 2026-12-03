# Issue #17 literature inventory

**Review date:** 2026-12-03  
**Question:** What precedents distinguish propagation-path, environmental, and detector-local contributions, and what do they actually measure?  
**Scope:** Issue #17 is a bounded literature review. It does not select or support the project's first hypothesis. The author retains that choice under T-0001.

## Search journal

The exact queries below were run on 2026-12-03 using the configured internet search tool. No date or other query filters were applied. The search interface returned ranked result lists but did not expose a stable total-hit count in the captured results. The returned lists were not systematically screened end to end; no screening denominator is claimed. Primary papers were opened directly where available. Counts are therefore recorded as unavailable rather than inferred.

| Topic | Exact query | Results screened / total |
|---|---|---|
| CMB motion | `"CMB dipole" observer velocity measurement aberration modulation` | Total unavailable; selected primary result opened; no exhaustive screen |
| Gravity | `gravitational redshift optical clocks geopotential difference independent height measurement` | Total unavailable; selected primary results opened; no exhaustive screen |
| Clock comparisons | `"Optical Clocks and Relativity" velocity height frequency comparison` | Total unavailable; selected primary result opened; no exhaustive screen |
| Matter effect | `neutrino oscillation matter effect electron density original paper` | Total unavailable; selected primary abstracts/sections opened; no exhaustive screen |
| Solar day/night | `solar neutrino day night Earth matter effect measurement detector` | Total unavailable; selected primary paper opened; no exhaustive screen |

No inclusion filters were set. Sources were selected when their primary paper directly addressed one of the four themes (CMB motion, gravitational potential, clock comparison, or matter effects), or when a named plan item supplied a direct comparison case. Search-result snippets were used only to locate papers, not as evidence. Excluded from the source inventory: the unrelated PDF surfaced by a NIST search for the Chou paper, secondary summaries, and theoretical or measurement papers outside the stated question. The Chou article was located through its DOI instead.

## Source inventory and topic status

| Topic | Sources | What the reviewed material establishes | Status for this question |
|---|---|---|---|
| CMB motion | [S-0009](../sources/S-0009.md) | Planck estimates observer motion relative to the CMB through higher-multipole modulation and aberration, with beam, mask, noise, calibration, and pointing limitations. | A cosmic observer-velocity precedent; no evidence here of a local laboratory clock or detector readout response. |
| Gravitational potential | [S-0006](../sources/S-0006.md), [S-0010](../sources/S-0010.md) | Chou et al. compare optical-clock frequency ratios across controlled motion and an elevation change. Grotti et al. compare chronometric leveling with independent geodetic potential determination. | Frequency-ratio and potential measurements have independent checks; neither tests a propagation-path signal against a detector-local effect. |
| Clock comparison | [S-0005](../sources/S-0005.md), [S-0006](../sources/S-0006.md), [S-0010](../sources/S-0010.md) | Clock comparisons search for modeled frequency variations or test controlled motion/potential changes. Shared apparatus and noise models matter. | Relevant calibration precedents, but no author-defined local readout and no proposed differential prediction yet. |
| Matter effects | [S-0001](../sources/S-0001.md), [S-0002](../sources/S-0002.md), [S-0011](../sources/S-0011.md), [S-0012](../sources/S-0012.md) | Neutrino propagation through matter is an established model; one global NSI analysis distinguishes propagation from detection cross sections within that model. Super-K reports a 2.7σ day/night indication with directional systematics treated. | Closest precedents to path-dependent flavor propagation versus rate/detection response, but the reviewed result does not identify a general detector-local mechanism. The matter-density papers S-0011 and S-0012 are theoretical; S-0011 was read only at abstract/intro level and S-0012 only at abstract level. |

## Plan items A1–A7: observable and control comparison

| Item / source | Observable and unit | Mechanism separated or tested | Conditions and controls | What it does not establish |
|---|---|---|---|---|
| A1 — [S-0001](../sources/S-0001.md) | Oscillation probability (calculated, dimensionless) and measured event/interacting rates or cross sections (e.g. events per exposure; cross section in area units) | Effective NSI in propagation versus NSI in neutrino interaction cross sections | Combines oscillation and CEνNS data on multiple targets; model-specific global fit | Not a generic detector-local effect or an independent measurement of detector response. |
| A2 — [S-0002](../sources/S-0002.md) | Solar-neutrino day/night elastic-scattering rate asymmetry, percent; fitted versus solar zenith angle | Earth-matter path dependence in event rate, alongside directional detector response | Energy threshold/resolution, directional energy scale, backgrounds, water absorption, and detector changes are treated as systematics | The result is a 2.7σ “indication”; one detector does not guarantee identical response in all directions. |
| A3 — [S-0003](../sources/S-0003.md) and [S-0004](../sources/S-0004.md) | Auxiliary-detector latency and near/far time-of-flight residuals in ns; final velocity result is dimensionless (v/c-1) | Neutrino path flight time versus detector/readout latency and clock-transfer delays | Portable matching detectors, near/far subtraction, GPS and two-way time-transfer checks, survey and latency uncertainty budgets | The calibration report and final result concern the same 2012 campaign, not independent replications; latency calibration does not test cross-section or arbitrary local effects. |
| A4 — [S-0005](../sources/S-0005.md) | Oscillator/maser beat or fractional-frequency variation (dimensionless); derivative used in analysis | Modeled sidereal/annual local-Lorentz and potential-related variations | Long comparison record; derivative analysis and noise treatment; earlier work used the same comparison apparatus | A CMB-frame model parameter is not a direct test of a local readout response; overlapping data are not replication. |
| A5 — [S-0006](../sources/S-0006.md) | Optical-clock frequency ratio / fractional frequency shift (dimensionless) | Controlled ion motion and elevation-related gravitational redshift | Two clocks linked by stabilized fiber; controlled motional energy and platform elevation | It is not a path-flight-time versus detector-local-response comparison. Height is platform displacement; potential is inferred. |
| A6 — [S-0007](../sources/S-0007.md) | Normalized neutrino event rate per proton on target versus local sidereal phase; rate-per-exposure observable | Specified SME propagation terms that can modulate calculated flavor-transition probability | 16 phase bins, Fourier analysis, injection sensitivity, and site/environment checks | Null result bounds the analyzed SME signal and sensitivity; sidereal variation alone would not identify a CMB mechanism or all detector effects. |
| A7 — [S-0008](../sources/S-0008.md) | Neutrino timing residual in ns | 2012 path timing with TT and RPC/TB timing-channel comparisons | New dedicated narrow-bunch data; White Rabbit monitored fiber delay; several GPS, calibration, baseline, trigger, and clock references remained shared | Monitoring was not a wholly independent end-to-end timing reference; shared terms constrain claims of independent validation. |

These quantities are not interchangeable: an event timestamp or time residual is measured in time units; a rate per exposure is an event count divided by exposure; a frequency ratio is dimensionless; an oscillation/transition probability is calculated and dimensionless. A comparison must name which one is proposed.

## Reading limits

Source records state the exact version, access date, locator, reading level, and limits. Most papers were read selectively (`extract`), not cover to cover. The Wolfenstein and Mocioiu–Shrock records are limited to abstract or abstract-plus-introduction text. No local PDFs were retained, so no file checksums are available. An abstract or search snippet is not used to support details beyond its own text.

## Result for issue #17

The literature supplies precedents for separating propagation parameters from detection cross sections in a specified neutrino model, for controlling timing latency and clock-transfer terms, and for testing clock or potential changes with frequency comparisons. It does not supply the project's not-yet-authored proposal or identify its observable. No hypothesis is adopted, and no new finding is claimed. The next decision depends on the author naming the proposed readout and the departure it predicts from the closest precedent.
