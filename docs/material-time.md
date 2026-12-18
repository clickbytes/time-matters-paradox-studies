# Material time — the anomaly review

Proposed work · 2026-12-17 · time-matters-paradox-studies

[Shared protocol and project map](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time.md) · [Tracking issue #36](https://github.com/clickbytes/time-matters-paradox-studies/issues/36)

## R09 · What did the instrument measure?

Extend the [issue index](ISSUES.md) through the linked task. For each case locate the initial report, correction or reanalysis and a genuinely independent replication. Record overlap in hardware, events and timing references.

| Candidate | Reconstruct first | Reason to keep separate |
| --- | --- | --- |
| OPERA | Flight path, synchronization chain and latency calibration | A propagation time alone does not measure a decay rate. |
| Mössbauer rotors | Absorption line profile, alignment, vibration and rotation history | Distinguish frequency shift from broadening and acceleration. |
| GSI | Exposure windows, charge state, event selection and modulation fit | A fitted periodic component differs from a mean lifetime ratio. |

Report the original estimate, uncertainty, corrected estimate, independent check and missing controls. Preserve unresolved disagreements. A candidate enters the differential test only with two clock channels at each of two matched boosts. Record independent single-clock tests separately. Keep the existing verdict until the local evidence review is complete.


## Material Time checkpoint MT-2026-12-18

**Status: exploratory research and handoff, not a promoted empirical claim.** Source snapshot: [STO @ 9e19539](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/9e1953938ad36d70dc777232de540513f7872fb1); [live programme index](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time.md).

| Shared finding | Evidence and limitation |
| --- | --- |
| Differential-clock contrast K | [40/40 synthetic checks](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/pilot-results.md); a physical channel offset and uncalibrated differential gain are indistinguishable. A common time factor cancels from K. |
| Branching rates | [Synthetic mixed-state example](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/branching-results.md), K≈1.0153 under the SR null due to selection/loss; single-state hazard assumptions matter. |
| Collider acceptance | [80 million generated synthetic events](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/collider-results.md); matched correction recovered injected effects in the specified toy model; real detector performance is not inferred. |
| NA62 and alternatives | [Kaon screen](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/kaon-anomaly-screen.md), [LEP/LHCb data plan](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/particle-scale-data.md); no event-level data acquired or new anomaly established. |
| Scale extension | [Clock design](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/scale-and-clock-design.md), [moving OH− molecules](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/molecular-beams.md); internal-state rates measured, but unmatched boost/conditions and insufficient precision. |

All four STO scripts were rerun with identical JSON output in the same environment; remote CI did not execute test steps. Neither local repeatability nor reuse in this project counts as independent validation. No empirical universality bound, biological exemption from relativity, or change of accepted physics follows.

### Local implications and next action

R09 candidate priority: historical CERN pion/kaon reports, the 2024 NA62 thesis and the neutron beam/bottle discrepancy. The NA62 selected interval 159–169.5 m yields 11.28 ± 0.25 ns; the wider fit has unacceptable fit quality. A 0.182% efficiency change across the selected interval reproduces the slope; this is a hypothetical confound, not evidence that the instrument had this fault. Freeze window selection, acceptance controls and uncertainty before testing. For neutron beam/bottle, distinguish loss/counting from speed (the SR shift at 2200 m/s is about 24 ns, far smaller than the seconds-scale discrepancy). Keep OPERA propagation separate. See [#36](https://github.com/clickbytes/time-matters-paradox-studies/issues/36); no verdict changed.

### Maintenance and provenance

At each local research handoff, compare the pinned checkpoint above with the live programme index. For a changed upstream result, record its immutable revision, evidence status, shared data roots, local applicability, affected assumptions and next test in this document or the project's canonical records. Keep prior checkpoints and negative results. If no local consequence exists, explicitly record that disposition rather than importing a claim. Use reviewed PRs; do not silently change dependency pins or accepted claims. The live link is a discovery path, not evidence that local synchronization has run automatically.


## Checkpoint MT-2026-12-18-R2 — source data and independent calibration

Pinned source revision [5f8afc7c515d](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time). [Actual data audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/readout.md) · [ALICE and nuclear scan design](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/followup.md) · [Molecular/nuclear/quantum bridge](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/bridge-clock-readout.md).

- Xe-124 RDDS: published summary reprofit gives one upstream flight-length scale, not two independent boost lifetimes; models with and without dilation cannot be distinguished from these data. Two-setting ideal Fisher/simulation design shows independent calibration is essential.
- Th-229: actual 2026 figure-source downloads, four clock-stability fits reproduced; fluorescence lifetime estimates depend on fit method/window; no boost contrast.
- CERN: LHCb educational ROOT has 91,583 candidates and four populated branches. Cut-sensitive diagnostics are not lifetime anomalies. ALICE V0 archive has 287 event directories and 346 V0 records, including 37 repeated fingerprints; full daughter momenta available but primary vertex and response absent. Neither file supports an unbiased boost test.
- Sr2 molecular vibration and Th nuclear clocks motivate matched-worldline tests; synthetic transport rank and quantum composite dispersion clarify differential sensitivity and coherence, not an observed deviation from SR or biological exemption.

**Local disposition:** Use the free two-level dispersion baseline and rotating-Earth east/west comparison to distinguish differing worldlines, reference frame and internal state; no biological exemption follows.

**Evidence status:** retrospective source/educational data checks and deterministic synthetic calculations; no accepted physical claim, release, dependency pin or canonical proof promotion. Reproduction in one environment is not independent replication. Prior checkpoint retained.


## MT-2026-12-18-R3 — calibrated geometry and selection audit

Source: [R13–R21 extended readout](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/545dab93765a710af8dbdcfac20875a67e86f2d2/docs/material-time/hour-data-audit/geometry-extended-readout.md) (immutable evidence revision `545dab93765a710af8dbdcfac20875a67e86f2d2`).

- LHCb educational record 400: 175 files / 5,250 events; full reconstructed momentum and production/decay display positions. A pooled plain joint mass/time model gives 619 fs versus 428 fs with a hypothetical logistic acceptance; PDG reference approximately 410 fs. The latter is not a calibrated detector correction. Velocity remains inferred from momentum and the relativistic mass relation.
- In 512 synthetic histograms, omitted selection caused 100% nominal rejection under the selected logistic simulation; matched logistic fit gave about 5.5%, while an unmodeled mixture still miscalibrates inference. This is a synthetic negative control, not a measured anomaly.
- Direct two-detector ion time-of-flight at moderate boost is a stronger route than high-gamma inferred speed. Require independent speed, synchronized timing, cause-labeled decay/loss or ground-state controls, calibrated efficiency, held-out checks and pre-registered null/alternative tests.
- Status: retrospective educational audit, literature and prospective synthetic design only. No accepted violation of special relativity, no biological ageing exemption and no cosmological correction established.

**Local disposition:** Use the fixed-momentum composite-clock derivation and separate path proper time from nonuniversal state evolution; no speed-sensing electron premise.


## MT-2026-12-18-R4 — scoped work packet

[Evidence matrix]( https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/2e22201cda49f7c61fa33dc80ef1825b8472cb8b/docs/material-time/evidence-matrix.csv ) · [eligibility and dictionary](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/2e22201cda49f7c61fa33dc80ef1825b8472cb8b/docs/material-time/evidence-matrix.md) · [draft acquisition protocol](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/2e22201cda49f7c61fa33dc80ef1825b8472cb8b/docs/material-time/two-speed-acquisition-r23-r27.md). Immutable evidence revision `2e22201cda49f7c61fa33dc80ef1825b8472cb8b`. The matrix contains 28 row-level observations in 18 lineage groups; no complete calibrated matched two-channel/two-speed design was identified. Structural validator passed locally; full project CI and independent evidence validation are not established. Only five Objectivity-family repositories may receive changes. All other labs are read-only sources. No accepted claim, paper or release change.
### R26 — anomaly adjudication (#36)

**Question:** Which timing anomalies can actually test the same-process kinematic lifetime law, after tracing detector and physical nuisance effects?

**Prediction:** Corrected independent measurements matching preparation and velocity should be consistent with SR within predeclared uncertainty; a residual must recur in independently calibrated observations. A propagation-time error or modulation is not a mean-lifetime violation.

| Case | Required first audit | Gate |
| --- | --- | --- |
| OPERA | timing calibration and correction timeline, independent timing experiments | propulsion/propagation timing only |
| Mössbauer rotors | full spectra, alignment, broadening, nuclear lighthouse and rotation | distinguish shift and instrument model |
| GSI | modulation model, run lineage, mean rates, independent replication | modulation ≠ average hazard |
| NA62 | thesis fit-window stability, efficiency, selection model and collaboration result | no promotion from selected fit |
| LHCb | 400/401 distinct schema, raw/inferred quantities, PV/SV, prompt/background and selection | educational samples insufficient |

Output: original estimate/uncertainty, source reading level, corrections, independent group, target observable, competing explanations and disposition (replicated residual / instrument or model issue / known local physics / unresolved). R3 synthetic selection controls illustrate bias only. No verdict change unless native records, version workflow, independent evidence and checks support it. This is a draft handoff to the next valid iteration, not a released record.
