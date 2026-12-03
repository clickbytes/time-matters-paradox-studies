# Notes for Claude

- Read [AGENTS.md](AGENTS.md) before committing, branching or recording anything, and [build/BRIEF.md](build/BRIEF.md) for the state. This file adds nothing to them; it exists so that they are found.
- Everything in the repository is written in English. The user may write to you in Polish; answer in the language you are addressed in.
- `python build.py --check` before every commit. Never hand-edit a generated file.
- Every new result is a claim record with its evidence. Keep assumed and derived claims apart. Never delete or renumber a record.
- The procedures are written as skills under `.claude/skills/`, so that they are followed and not remembered: `record`, `iteration`, `version-bump`, `integrate-review`.
- Coordinate work through GitHub Issues in `clickbytes/time-matters-paradox-studies`: use epic labels for categories, separate linked task issues, and post dated progress comments. Transfer methods, sources, results and decisions into canonical repository records and link those records from the issue. An issue comment is a coordination log, not research evidence. State predictions and falsifiers before calculation; label reproduction of a known result as a model check.
- Manuscript or rendering changes also require a successful `python build.py --pdf` run with Pandoc and XeLaTeX, as configured in `.github/workflows/ci.yml`.
