# Characterization tests — baseline run (Member 4, Abdul Rehman)

Run on 7 Dec 2026, before any refactoring, on the fork code.

## How to run

```bash
cd tennis-refactoring/python
python3.11 -m venv .venv
.venv/bin/pip install -e '.[dev]'
.venv/bin/pytest tests/ -v
```

(Also works with the Python in this workspace: `pip install -e .` then
`pytest tests/ -v`.)

## Result: 16 passed, 0 failed

```
tests/test_tennis_scorer.py::test_love_all_at_the_start_of_a_game PASSED
tests/test_tennis_scorer.py::test_fifteen_all_when_both_players_have_one_point PASSED
tests/test_tennis_scorer.py::test_thirty_all_when_both_players_have_two_points PASSED
tests/test_tennis_scorer.py::test_deuce_when_both_players_have_three_points PASSED
tests/test_tennis_scorer.py::test_deuce_persists_past_forty_all PASSED
tests/test_tennis_scorer.py::test_fifteen_love_when_player_1_leads_by_one_at_the_start PASSED
tests/test_tennis_scorer.py::test_love_fifteen_when_player_2_leads_by_one_at_the_start PASSED
tests/test_tennis_scorer.py::test_thirty_fifteen_when_player_1_has_two_and_player_2_has_one PASSED
tests/test_tennis_scorer.py::test_forty_fifteen_when_player_1_has_three_and_player_2_has_one PASSED
tests/test_tennis_scorer.py::test_advantage_to_player_1_when_they_lead_by_one_in_the_endgame PASSED
tests/test_tennis_scorer.py::test_advantage_to_player_2_when_they_lead_by_one_in_the_endgame PASSED
tests/test_tennis_scorer.py::test_advantage_persists_at_higher_equal_gap_scores PASSED
tests/test_tennis_scorer.py::test_win_for_player_1_when_they_lead_by_two_in_the_endgame PASSED
tests/test_tennis_scorer.py::test_win_for_player_2_when_they_lead_by_two_in_the_endgame PASSED
tests/test_tennis_scorer.py::test_player_names_are_passed_through_verbatim_into_advantage PASSED
tests/test_tennis_scorer.py::test_player_names_are_passed_through_verbatim_into_win PASSED

16 passed
```

Each test covers one of the 16 scenarios in `tennis-refactoring/SCENARIOS.md`.
No test was added or changed: these are the characterization tests that
already existed in the fork. They lock in the current behaviour, so every
refactoring that follows must keep all 16 passing.

## Rule for every refactoring after this one

After each refactoring (R1, R2, R3, R4), run the same command again:

```bash
.venv/bin/pytest tests/ -q
```

It must still say `16 passed`. If any test fails, the refactoring is wrong
and must be fixed before its PR is merged. The result of each run is written
in that refactoring's PR description.
