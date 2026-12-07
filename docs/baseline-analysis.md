# Baseline Analysis — SCD Group 3, Tennis Refactoring

## The code we are refactoring

- Source (as the teacher asked): fork of Kode-Rex/tddbuddy-reference-katas,
  renamed SCD-Group-3-Refactoring. Our project is only `tennis-refactoring/python`.
- File: `tennis-refactoring/python/src/tennis_refactoring/tennis_scorer.py`
- Function: `get_score(p1_score, p2_score, p1_name, p2_name) -> str`
- It already has three named branches — equal score, endgame, in-play — and a
  named point-name lookup `POINT_NAMES = ("Love", "Fifteen", "Thirty", "Forty")`.
  It is the clean reference version, not the old messy TennisGame1, so we do
  NOT claim magic numbers or nested if/else are still there. The smells below
  are the real ones left in this code.
- Tests (the safety net): `tennis-refactoring/python/tests/test_tennis_scorer.py`,
  16 tests, one for each scenario in `tennis-refactoring/SCENARIOS.md`.
  Run: `cd tennis-refactoring/python && python -m pytest` — expected: 16 passed.
  These 16 tests must pass BEFORE and AFTER every refactoring.

## The 5 code smells

### Smell 1 — Procedural design: no class, no object
- **Where:** `get_score` is a free function in a module. There is no `TennisGame`
  class, no object that owns the score.
- **Why it is a smell:** in simple words — the score has no home. Everything is
  passed in and passed out each time, so the code cannot grow (a real game needs
  `won_point()` and a score that lives inside the game).
- **Fowler technique:** Extract Class — make a `TennisGame` class.
- **Fixed by:** Refactoring 1 (Aqsa, branch `refactor/extract-tennis-game-class`).

### Smell 2 — Long Parameter List: 4 separate values
- **Where:** `get_score(p1_score, p2_score, p1_name, p2_name)` takes 4 arguments.
- **Why it is a smell:** every caller must remember the order of 4 things, and
  every new rule needs the same 4 things passed again. Easy to mix up.
- **Fowler technique:** Introduce Parameter Object — one `Score` object holding
  both players' points (and names).
- **Fixed by:** Refactoring 2 (Aqsa, branch `refactor/introduce-score-object`).

### Smell 3 — Primitive Obsession: scores are plain numbers
- **Where:** scores are plain `int` values passed everywhere; the meaning of
  "3 means Forty, 4 means endgame" lives only in the reader's head.
- **Why it is a smell:** a plain number can be anything — negative, 99, mixed up
  with the other player's score — and nothing stops that. The code does not say
  what a score is.
- **Fowler technique:** Introduce Parameter Object / Replace Primitive with Object
  — the `Score` object from Smell 2 carries the meaning, not a bare int.
- **Fixed by:** Refactoring 2 (Aqsa, branch `refactor/introduce-score-object`).

### Smell 4 — Complex Conditional: the rule is picked by if/else
- **Where:** `get_score` picks the scoring rule with if/else — equal, endgame,
  or in-play — inside one function.
- **Why it is a smell:** this is the group's focus ("complex conditional logic,
  extract scoring rules"). Adding one more rule means editing the same if/else
  again, and the three rules are tangled in one place.
- **Fowler technique:** Replace Conditional with Polymorphism — each rule
  (EqualScoreRule, EndgameRule, InPlayRule) becomes its own small class with
  one `score()` method; `get_score` only picks the rule.
- **Fixed by:** Refactoring 3 (Fatima, branch `refactor/polymorphism-scoring-rules`).

### Smell 5 — Duplicated point-name lookup
- **Where:** `POINT_NAMES` is indexed in two places — the equal-score branch
  and the in-play branch both look up a point name by number.
- **Why it is a smell:** the same lookup written twice means a change (for
  example a different word for a point) must be made twice, and can be missed
  in one place.
- **Fowler technique:** Extract Method / Replace Array with Object — one small
  PointNames helper used in one place only.
- **Fixed by:** Refactoring 4 (Fatima, branch `refactor/extract-point-names`).

## Summary table

| # | Smell | Fowler technique | Refactoring / branch |
|---|-------|------------------|----------------------|
| 1 | No class / procedural design | Extract Class | R1 — `refactor/extract-tennis-game-class` (Aqsa) |
| 2 | Long Parameter List (4 args) | Introduce Parameter Object | R2 — `refactor/introduce-score-object` (Aqsa) |
| 3 | Primitive Obsession (plain ints) | Replace Primitive with Object | R2 — `refactor/introduce-score-object` (Aqsa) |
| 4 | Complex Conditional (rule by if/else) | Replace Conditional with Polymorphism | R3 — `refactor/polymorphism-scoring-rules` (Fatima) |
| 5 | Duplicated point-name lookup | Extract Method | R4 — `refactor/extract-point-names` (Fatima) |

## Target design (for the UML, Member 3)

- BEFORE: one module, free function `get_score` + 3 helper functions
  (`_equal_score`, `_endgame_score`, `_in_play_score`).
- AFTER: `TennisGame` class + a `Score` value object + three scoring-rule
  classes (EqualScoreRule, EndgameRule, InPlayRule) + one PointNames helper.

## Verification (7 Dec 2026)

Checked against the fork before committing:
- File `tennis-refactoring/python/src/tennis_refactoring/tennis_scorer.py` exists
  on the fork and `get_score` has the 4 parameters above.
- Test file `tennis-refactoring/python/tests/test_tennis_scorer.py` contains
  16 test functions, one for each scenario in `tennis-refactoring/SCENARIOS.md`.
- The 16 tests are the safety net for every refactoring that follows; they must
  pass before and after each one (test run is Member 4's work).
