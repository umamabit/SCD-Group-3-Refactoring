# UML design model — notes (Member 3, Anza Amjad)

Diagram: `docs/design-model.png` (BEFORE on top, AFTER below), drawn with
PlantUML. Corrected 2026-12-09 to match the final code exactly (field
names, `applies_to`, return types).

## BEFORE — what the code looks like now

- One module, `tennis_scorer.py`. No class.
- One free function, `get_score(p1_score, p2_score, p1_name, p2_name)`, picks
  the scoring rule with if/else and calls three helpers (`_equal_score`,
  `_endgame_score`, `_in_play_score`).
- Point names come from a tuple, `POINT_NAMES`, looked up by index.

## AFTER — the design the refactorings build

- `TennisGame` holds a `Score` and picks one scoring rule. It has
  `won_point(player_name)` and `score() -> str`.
- `Score` holds both players' points and names (Refactoring 2).
- `ScoringRule` is the abstract rule. `EqualScoreRule`, `EndgameRule` and
  `InPlayRule` each implement `applies_to(score: Score) -> bool` and
  `score(score: Score) -> str` (Refactoring 3).
- `PointNames.name(points)` turns a point count into its word
  (Love, Fifteen, Thirty, Forty) in one place (Refactoring 4).

## How this maps to the refactorings

| Part of AFTER diagram | Refactoring | Member |
| --- | --- | --- |
| `TennisGame` class | R1 Extract Class | Aqsa (Member 5) |
| `Score` object | R2 Introduce Parameter Object | Aqsa (Member 5) |
| `EqualScoreRule`, `EndgameRule`, `InPlayRule` | R3 Replace Conditional with Polymorphism | Fatima (Member 6) |
| `PointNames` helper | R4 Extract point-name lookup | Fatima (Member 6) |

Tests: no code changed, only documentation. The 16 characterization tests
in `tennis-refactoring/python/tests/test_tennis_scorer.py` were run on the
fork code and all 16 passed.
