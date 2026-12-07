# Software Construction and Development (SWEN-3113)
## Assignment 2 — Group 3: Tennis Refactoring — Refactoring Report

Repository: https://github.com/umamabit/SCD-Group-3-Refactoring (public fork of
Kode-Rex/tddbuddy-reference-katas, scope: tennis-refactoring/python only).
Release: v1.0.0, https://github.com/umamabit/SCD-Group-3-Refactoring/releases/tag/v1.0.0.
Due 16 Dec 2026. Legacy code: the tennis scorer in
`tennis-refactoring/python/src/tennis_refactoring/tennis_scorer.py` — a clean
reference implementation whose scoring logic lived in one free function,
`get_score`, with three helpers. Our focus, as set in the assignment, was its
complex conditional logic: extract the scoring rules.

## 1. Group members and contributions

| # | Member | Roll | Contribution |
| --- | --- | --- | --- |
| 1 | Umama Tariq | SWEN241102062 | Project Lead — Part A: fork, README, develop, main protection, collaborators, Issues |
| 2 | Sheraz Ahmed | SWEN241102036 | Analyst — Part B: baseline analysis, 5 smells (PR #8) |
| 3 | Anza Amjad | SWEN241102044 | UML Designer — Part B: BEFORE/AFTER class diagram (PR #9) |
| 4 | Abdul Rehman | SWEN241102054 | Testing Lead — Part B: 16 characterization tests, run and recorded (PR #10) |
| 5 | Aqsa Asif | SWEN241102026 | Refactoring Dev 1 — Part C: R1 Extract Class, R2 Introduce Parameter Object (PRs #11, #12) |
| 6 | Fatima Akbar | SWEN241102057 | Refactoring Dev 2 — Part C: R3 Replace Conditional with Polymorphism, R4 Extract point-name lookup (PRs #13, #14) |
| 7 | Huzaifa | SWEN241102027 | SCM & Release Manager — Part D: Changelog, final PR, tag v1.0.0, Release (PRs #15, #16) |
| 8 | Abu Huraira | SWEN241102035 | Report Lead — Part E: this report (PR #17) |

## 2. Code smells, techniques, branches, PRs and commits

Five smells were found in the real code and fixed with one Fowler technique
each. Every refactoring has its own branch and its own pull request into
develop, as the statement requires.

| Code smell | Fowler technique | Branch | PR link | Commit hashes |
| --- | --- | --- | --- | --- |
| 1. No class / procedural design | Extract Class | refactor/extract-tennis-game-class | PR #11 | d684a82c, 134d7046 |
| 2. Long Parameter List (4 args) | Introduce Parameter Object | refactor/introduce-score-object | PR #12 | b79b482f, a7c32fec |
| 3. Primitive Obsession (plain ints) | Replace Primitive with Object | refactor/introduce-score-object | PR #12 | b79b482f, a7c32fec |
| 4. Complex Conditional (rule by if/else) | Replace Conditional with Polymorphism | refactor/polymorphism-scoring-rules | PR #13 | 0bd8625d, 41a094dd |
| 5. Duplicated point-name lookup | Extract Method | refactor/extract-point-names | PR #14 | 5cbe9238, 29613521 |

PR links (all merged into develop): https://github.com/umamabit/SCD-Group-3-Refactoring/pull/8
(baseline), /pull/9 (UML), /pull/10 (tests), /pull/11 (R1), /pull/12 (R2),
/pull/13 (R3), /pull/14 (R4), /pull/15 (Changelog), /pull/16 (final PR
develop → main). Commit hashes above are the first 8 characters; full hashes
are on each PR page.

Tests: the 16 characterization tests in
`tennis-refactoring/python/tests/test_tennis_scorer.py` passed before
refactoring (16 passed) and after every refactoring. At release, 23 tests
pass: the original 16 plus 7 new tests for the new classes (TennisGame 3,
Score 1, scoring rules 2, PointNames 1).

## 3. Before and after — UML class diagram

Before: one module, `tennis_scorer.py`, with the free function `get_score`
and three helpers, no class. After: `TennisGame` holds a `Score`, picks one of
three scoring-rule classes (`EqualScoreRule`, `EndgameRule`, `InPlayRule`),
and the rules use `PointNames` for the point words.

![BEFORE and AFTER class diagrams](design-model.png)

*Figure 1 — BEFORE (top) and AFTER (bottom) class diagrams (docs/design-model.png).*
## 4. Pull requests and Release

All nine Part B / Part C / Part D pull requests were merged, followed by the
final PR #16 (develop → main) and the v1.0.0 Release.

- Pull requests list (all merged): https://github.com/umamabit/SCD-Group-3-Refactoring/pulls?q=is%3Apr+is%3Aclosed
- PR #13, the scoring-rules focus (merged): https://github.com/umamabit/SCD-Group-3-Refactoring/pull/13
- Release v1.0.0 (Latest): https://github.com/umamabit/SCD-Group-3-Refactoring/releases/tag/v1.0.0

Screenshots of the pull-requests list, of PR #13 and of the Release page are
included in the submitted report document (SCD-Group-3-Refactoring-Report.docx).

## 5. Group reflection

Working branch by branch taught us more than the refactoring itself: each
change stayed small, the 16 tests caught any behaviour change at once, and the
review rule on main forced a second pair of eyes on the release. The hardest
part was not the code — the reference scorer was already clean — but proving,
with tests and pull requests, that every step kept the behaviour exactly the
same. Splitting the work so that each refactoring had its own branch and its
own review made that proof easy to check, and the group finished with a
releasable v1.0.0 that every member can point to.
