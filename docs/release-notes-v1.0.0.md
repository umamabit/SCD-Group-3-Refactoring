# Release notes — v1.0.0 (Member 7, Huzaifa)

## SCD-Group-3-Refactoring v1.0.0

Tennis Refactoring — the legacy tennis scorer is now an object-oriented
design, with identical behaviour before and after.

### What changed

- **TennisGame class** (R1): the game is now an object you play point by point.
- **Score object** (R2): points and names travel together as one object.
- **Scoring-rule classes** (R3): EqualScoreRule, EndgameRule, InPlayRule —
  the "extract scoring rules" focus. No if/else picks the rule any more.
- **PointNames helper** (R4): one place turns a point count into its word.

### Verification

- 16 characterization tests at baseline: all passed.
- 23 tests at release (16 original + 7 new): all passed.
- All 7 Part B / Part C pull requests merged into `develop` (PRs #8–#14),
  then `develop` merged into `main` in the final PR.

### Links

- Repo: https://github.com/umamabit/SCD-Group-3-Refactoring
- Source: Kode-Rex/tddbuddy-reference-katas, tennis-refactoring/python
