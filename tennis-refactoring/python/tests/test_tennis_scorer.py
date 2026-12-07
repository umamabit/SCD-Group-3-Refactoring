from tennis_refactoring import get_score


def test_love_all_at_the_start_of_a_game():
    assert get_score(0, 0, "Player1", "Player2") == "Love-All"


def test_fifteen_all_when_both_players_have_one_point():
    assert get_score(1, 1, "Player1", "Player2") == "Fifteen-All"


def test_thirty_all_when_both_players_have_two_points():
    assert get_score(2, 2, "Player1", "Player2") == "Thirty-All"


def test_deuce_when_both_players_have_three_points():
    assert get_score(3, 3, "Player1", "Player2") == "Deuce"


def test_deuce_persists_past_forty_all():
    assert get_score(4, 4, "Player1", "Player2") == "Deuce"


def test_fifteen_love_when_player_1_leads_by_one_at_the_start():
    assert get_score(1, 0, "Player1", "Player2") == "Fifteen-Love"


def test_love_fifteen_when_player_2_leads_by_one_at_the_start():
    assert get_score(0, 1, "Player1", "Player2") == "Love-Fifteen"


def test_thirty_fifteen_when_player_1_has_two_and_player_2_has_one():
    assert get_score(2, 1, "Player1", "Player2") == "Thirty-Fifteen"


def test_forty_fifteen_when_player_1_has_three_and_player_2_has_one():
    assert get_score(3, 1, "Player1", "Player2") == "Forty-Fifteen"


def test_advantage_to_player_1_when_they_lead_by_one_in_the_endgame():
    assert get_score(4, 3, "Player1", "Player2") == "Advantage Player1"


def test_advantage_to_player_2_when_they_lead_by_one_in_the_endgame():
    assert get_score(3, 4, "Player1", "Player2") == "Advantage Player2"


def test_advantage_persists_at_higher_equal_gap_scores():
    assert get_score(5, 4, "Player1", "Player2") == "Advantage Player1"


def test_win_for_player_1_when_they_lead_by_two_in_the_endgame():
    assert get_score(5, 3, "Player1", "Player2") == "Win for Player1"


def test_win_for_player_2_when_they_lead_by_two_in_the_endgame():
    assert get_score(3, 5, "Player1", "Player2") == "Win for Player2"


def test_player_names_are_passed_through_verbatim_into_advantage():
    assert get_score(4, 3, "Serena", "Venus") == "Advantage Serena"


def test_player_names_are_passed_through_verbatim_into_win():
    assert get_score(5, 3, "Serena", "Venus") == "Win for Serena"


# Refactoring 1 — tests for the new TennisGame class (Member 5, Aqsa Asif).
# The 16 tests above still call get_score directly and are unchanged.
from tennis_refactoring.tennis_scorer import TennisGame


def test_tennis_game_starts_at_love_all():
    game = TennisGame("Serena", "Venus")
    assert game.score() == "Love-All"


def test_tennis_game_after_one_point():
    game = TennisGame("Serena", "Venus")
    game.won_point("Serena")
    assert game.score() == "Fifteen-Love"


def test_tennis_game_reaches_deuce():
    game = TennisGame("Serena", "Venus")
    for _ in range(3):
        game.won_point("Serena")
        game.won_point("Venus")
    assert game.score() == "Deuce"


def test_tennis_game_score_object_gives_advantage():
    game = TennisGame("Serena", "Venus")
    for _ in range(4):
        game.won_point("Serena")
    for _ in range(3):
        game.won_point("Venus")
    assert game.score() == "Advantage Serena"


# Refactoring 3 — tests for the scoring-rule classes (Member 6, Fatima Akbar).
from tennis_refactoring.tennis_scorer import (
    EndgameRule,
    EqualScoreRule,
    InPlayRule,
    Score,
)


def test_equal_score_rule_applies_only_to_equal_points():
    assert EqualScoreRule().applies_to(Score(3, 3, "Serena", "Venus")) is True
    assert EqualScoreRule().applies_to(Score(3, 2, "Serena", "Venus")) is False


def test_endgame_rule_scores_advantage_and_win():
    assert EndgameRule().score(Score(4, 3, "Serena", "Venus")) == "Advantage Serena"
    assert EndgameRule().score(Score(3, 5, "Serena", "Venus")) == "Win for Venus"
    assert InPlayRule().score(Score(2, 1, "Serena", "Venus")) == "Thirty-Fifteen"


# Refactoring 4 — test for the PointNames helper (Member 6, Fatima Akbar).
from tennis_refactoring.tennis_scorer import PointNames


def test_point_names_gives_the_right_word_for_each_count():
    assert PointNames.name(0) == "Love"
    assert PointNames.name(1) == "Fifteen"
    assert PointNames.name(2) == "Thirty"
    assert PointNames.name(3) == "Forty"
