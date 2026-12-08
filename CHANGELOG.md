# Changelog

What changed in what a reader is given, by version. Every entry says which way it cut for the hypothesis: `[for]`, `[against]` or `[neutral]`. A reader is told to weigh the authors' judgement by that ratio, and `python research.py stat` counts it. An entry says what was overturned, not only what was added.

Version numbers: `0.Y.Z`, where `Y` is the iteration and `Z` an erratum to it. Whether the formulation in HYPOTHESIS.md changed is not in the number: a decision record says so, and [VERSIONS.md](VERSIONS.md) shows it. `1.0.0` is reserved for the first formulation with explicit assumptions, its core claims derived, and at least one falsifiable prediction that was not put in by hand. Tooling and rules take no number. A version is in progress until this file has a section for it.

## Unreleased

## 0.3.0 (2026-12-03)

- [neutral] I-0004 finds no independent calibration in the public records examined that bounds the common LVD offset across both muon samples. Q-0006 closes for this search. The abstract and hypothesis explain why the +100 ns contrast favors the fibre prediction only under C-0004 through C-0006.

## 0.2.0 (2026-12-03)

- [for] The fixed OPERA–LVD comparison passes the +74.5 ns fibre prediction and fails zero for the selected periods, overturning the zero-change prediction under the stated assumptions; the LVD endpoints still do not bound a January–March shift (C-0007, C-0008).
- [neutral] D-0003 adopts a bounded local-delay formulation with C-0004 through C-0006 explicit; it does not extend the conclusion to neutrino propagation or an unconditional OPERA attribution.

## 0.1.0 (2026-12-03)


- [neutral] The repository starts from the research boilerplate: records, one validator, generated views (D-0001). `main` is an index and each iteration is one branch `version/0.Y`; the README is compiled from the records and `VERSIONS.md` lists the released versions.
- [neutral] I-0002 reproduces the published MINOS 2012 speed result from rounded timing summaries; it does not add a physical hypothesis (C-0003).
