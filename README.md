# SCD-Group-3-Refactoring

## Project Description
Group 3 refactoring assignment for Software Construction and Development (SWEN-3113).

We refactor the legacy Tennis Refactoring code in Python to improve its internal design
while preserving its external behaviour. No behaviour is changed, only the code
structure is cleaned up.

Source (as given by the teacher): https://github.com/Kode-Rex/tddbuddy-reference-katas
— the `tennis-refactoring/python` folder. This repository is a fork of that repo,
renamed to SCD-Group-3-Refactoring. Our project is only the
`tennis-refactoring/python` folder; the other katas in the fork are not part
of this assignment.

## What the code does
`get_score` gives the score of one tennis game: it takes both players' point
counts and names and returns the score as a word.

- 0 = Love, 1 = Fifteen, 2 = Thirty, 3 = Forty
- Equal scores below 3: "Love-All", "Fifteen-All", "Thirty-All"
- Equal scores at 3 or more: "Deuce"
- One player at 4 or more and ahead by 1: "Advantage Player1" / "Advantage Player2"
- One player at 4 or more and ahead by 2 or more: "Win for Player1" / "Win for Player2"
- Otherwise: "Fifteen-Love", "Thirty-Fifteen", "Forty-Thirty", and so on.

The full rules are in `tennis-refactoring/SCENARIOS.md` (16 scenarios).

## How to run
Prerequisite: Python 3.11+.

```
cd tennis-refactoring/python
python3.11 -m venv .venv
.venv/bin/pip install -e '.[dev]'
.venv/bin/pytest
```

Expected: **16 passed.** These 16 characterization tests must pass before and
after every refactoring.

## Files (our project)
- `tennis-refactoring/python/src/tennis_refactoring/tennis_scorer.py` — the code we refactor
- `tennis-refactoring/python/tests/test_tennis_scorer.py` — 16 characterization tests
- `tennis-refactoring/SCENARIOS.md` — the 16 scenarios the tests check
- `docs/baseline-analysis.md` — at least 5 code smells + Fowler technique for each
- `docs/design-model.png` — before/after UML class diagram

## Branches
- `main` — protected, main branch. Only Pull Requests can merge into it.
- `develop` — main working branch. All feature branches merge here first.
- `refactor/*` — one feature branch for each refactoring.

## Group Members
| No. | Name | Roll No. | GitHub | Role |
| --- | --- | --- | --- | --- |
| 1 | Umama Tariq | SWEN241102062 | umamabit | Project Lead |
| 2 | Sheraz Ahmed | SWEN241102036 | sheraz8091 | Analyst |
| 3 | Anza Amjad | SWEN241102044 | anzaamjad | UML Designer |
| 4 | Abdul Rehman | SWEN241102054 | MANII-54 | Testing Lead |
| 5 | Aqsa Asif | SWEN241102026 | aqsaaasif | Refactoring Dev 1 |
| 6 | Fatima Akbar | SWEN241102057 | fatim-akbar | Refactoring Dev 2 |
| 7 | Huzaifa | SWEN241102027 | Zaify605 | SCM & Release Manager |
| 8 | justhuraira | SWEN241102035 | justhuraira | Report Lead |

## Changelog

### v1.0.0 — 7 Dec 2026

First release. Tennis scoring refactored from one free function into an
object-oriented design, with the same behaviour throughout.

- **R1 — Extract Class (Aqsa Asif):** added `TennisGame` with `won_point()`
  and `score()`. It owns the two players' points and names.
- **R2 — Introduce Parameter Object (Aqsa Asif):** added a `Score` object
  carrying both players' points and names. The scoring helpers take one
  `Score` instead of 4 loose values; `get_score` keeps its old form as a
  thin wrapper.
- **R3 — Replace Conditional with Polymorphism (Fatima Akbar):** the three
  scoring rules are now classes — `EqualScoreRule`, `EndgameRule`,
  `InPlayRule` — each knowing when it applies and how to score. The if/else
  that picked the rule is gone.
- **R4 — Extract point-name lookup (Fatima Akbar):** added `PointNames`;
  `PointNames.name(points)` is the one place that turns a point count into
  its word (Love, Fifteen, Thirty, Forty).

Tests: 16 characterization tests at baseline (all passed); 23 tests passing
at release — the original 16 plus 7 new tests for the new classes.
