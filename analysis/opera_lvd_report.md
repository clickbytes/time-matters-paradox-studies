# Does the OPERA fibre delay explain the change in cosmic-muon timing?

**Only the local-delay prediction passes the precommitted criterion.** The OPERA hardware measurement predicts a +74.5 ns change in the muon readout. The observed change from 2011 to January–March 2012 is +100 ns. The remaining +25.5 ns falls inside the local model’s 65.4 ns limit. A change confined to CERN neutrino propagation predicts zero for cosmic muons and misses its 63 ns limit. This retrospective check favors the fibre explanation for these periods under the stated assumptions. [Generated table](opera_lvd_table.md) · [Protocol fixed before calculation](opera_lvd_protocol.md)

## What the two measurements compare

OPERA measured the delay from the surface GPS output to the underground master clock. Less light at the fibre connection delayed the crossing of the electronics threshold and hence the clock reset. An event timed from that late reset receives an earlier OPERA timestamp. Subtracting it from LVD time therefore increases the measured difference. The hardware prediction uses the two **2011** rows, before and after the reconnection. The paper’s 73.2 ns comparison instead uses an earlier calibration. [OPERA §6.1, printed pp. 15–16, PDF pp. 18–19](https://arxiv.org/pdf/1109.4897v4#page=19)

For a cosmic muon recorded in both detectors, the readout is `d = t_LVD − t*_OPERA` in ns. The star denotes the authors’ event-level oscillator correction. We use their corrected summaries directly. Table 2 gives the means, their statistical errors, and the sample sizes. The corresponding RMS values come from the 2011 and 2012 histogram panels in Fig. 16. The RMS describes variation among events. Only the reported errors of the means enter the decision limits. [Definition, Eq. 1, p. 16](https://arxiv.org/pdf/1206.2488v1#page=16) · [Fig. 16, p. 17 and Table 2, p. 18](https://arxiv.org/pdf/1206.2488v1#page=17)

Both contrasts take the earlier value minus the later one. For each model the project accepts an absolute residual up to three times the sum of the quoted uncertainties entering that residual. The local comparison uses two hardware errors and two muon errors. The zero comparison uses only the muon errors. Summing accommodates unknown correlations conservatively among those reported terms. The multiplier defines a project decision rule and supplies no calibrated significance level. Every input, its unit, source row and spread appear in the [generated table](opera_lvd_table.md).

## How much LVD motion would change the decision?

Let L be the 2011 LVD timestamp offset minus its early-2012 offset. The corrected contrast is D − L. A **+37 ns** offset brings +100 ns down to +63 ns, exactly the inclusive zero-model boundary. Any smaller offset in magnitude leaves zero outside. This is the size and direction of a hypothetical correction. [Sensitivity calculation](opera_lvd_table.md)

LVD's standalone neutrino timing checks add two external-reference anchors. The end-of-2011 residual is +3.1 ±5.3 (stat) ±8 (syst) ns. The May 2012 residual is +0.9 ±0.6 (stat) ±3.2 (syst) ns. Their difference is +2.2 ns. Summing all four quoted errors gives 17.1 ns, and the fixed three-times-sum rule gives a 51.3 ns limit. Both a zero endpoint shift and +37 ns pass, so these checks do not distinguish them. The 2011 anchor is from year-end rather than the full 2011 muon mean, and the May 2012 anchor follows the January–March muon sample. They cannot exclude a temporary LVD shift during those three months. The paper reports a different, GNSS/Rubidium-referenced setup for May and monitoring during that May run, not a contemporaneous January–March calibration. Searches for a period-matched public log did not locate one. Attribution to OPERA therefore remains conditional on LVD reference stability, comparable mean muon flight geometry, and the adequacy of the published oscillator correction. [LVD timing system, p. 8](https://arxiv.org/pdf/1206.2488v1#page=8) · [Independent timing checks, pp. 2, 4](https://arxiv.org/pdf/1208.1392v2#page=2) · [Answer to Q-0005](../questions/Q-0005.md)

## Scope and reproducibility

The January–December 2011 sample contains 107 events. The January–March 2012 sample contains **nine**, which limits the precision after repair. Both sets of events enter the collaborations’ broader A-minus-B result of −(73 ± 9) ns, known before this check. That comparison pools additional periods and reverses the order of subtraction. The hardware measurement provides a separate prediction. The pooled muon result provides historical context and shares these events. This is a model check of a known mechanism using rounded published summaries, with no inference about neutrino speed. [Table 2 and pooled comparison, pp. 18–19](https://arxiv.org/pdf/1206.2488v1#page=18)

From the repository root, regenerate the table and run the synthetic timestamp sign check with

```sh
python analysis/opera_lvd_timing.py --write
```

Running the same script without `--write` checks the saved table against a fresh calculation. The script uses decimal arithmetic and has no random inputs. The pinned source PDFs and their SHA-256 checksums are recorded in [S-0014](../sources/S-0014.md) and [S-0015](../sources/S-0015.md). [Computed claim](../claims/C-0007.md) · [Research task #20](https://github.com/clickbytes/time-matters-paradox-studies/issues/20)
