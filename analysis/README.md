# Analysis guide

How a reader reproduces each number. Every calculation the records or the manuscript quote has a row here: the claim, the script, its inputs, the command and what a run verifies. For a new or revised calculation, update its row in the same change.

## Rules for a calculation

- **Every random computation takes an explicit seed**, written in the script and in the iteration's method.
- **A table is written by its script and never typed.** A test regenerates it and compares it with the saved file; where a second implementation can check the result, it checks the newly generated table, not the saved one.
- **A figure that displays data is generated from the data**, not drawn.
- **An input records where it came from**: its source, its version or access date, and a checksum. Inputs that are not committed are listed in [`data/inputs.tsv`](../data/inputs.tsv).
- **A number is quoted with its denominator, its unit and its date.** A number with a time in it names what the time was.
- **Examples and self-tests are labelled as such**, and a missing input is named, not worked around.

## Guide

One table row per calculation, with these columns: the claim, the script, its inputs, the command, and what a run verifies.

| Claim | Script | Inputs | Command | What a run verifies |
|---|---|---|---|---|
| C-0003 | [`minos_tof_model_check.py`](minos_tof_model_check.py) | S-0004, arXiv:1507.04328v2, Sec. IV, lines 167–170; accessed 2026-12-03 | `python analysis/minos_tof_model_check.py` | Recomputes the fractional speed ratio from the published rounded timing values and scales the reported statistical/systematic timing uncertainty; model check only, no event-data reanalysis. |
| C-0007 | [OPERA–LVD timing script](opera_lvd_timing.py) | S-0014 §6.1, S-0015 Table 2 and Fig. 16 | `python analysis/opera_lvd_timing.py --write` | Regenerates the [input and decision table](opera_lvd_table.md) and checks the timestamp sign. The [report](opera_lvd_report.md) gives the LVD sensitivity and scope. |
| C-0008 | [OPERA–LVD timing script](opera_lvd_timing.py) | S-0016, arXiv:1208.1392v2, pp. 2, 4 | `python analysis/opera_lvd_timing.py --write` | Adds the end-of-2011 versus May-2012 independent LVD timing comparison, checks zero and +37 ns with the fixed uncertainty rule, and records the January–March date gap. |


## Simulations

A simulation lives in `simulations/<model>/` with a README that states the question it answers, its parameters, the command and the check. Report what the model shows and how sensitive that is to its parameters separately from empirical support: a simulation changes the status of no observation.
