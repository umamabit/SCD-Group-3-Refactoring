# Clean tennis scorer — characterization-equivalent to the legacy getScore
# function from the kata brief. Three named branches (equal / endgame /
# in-play) replace the original's nested if/else over raw point counts;
# POINT_NAMES lifts the magic ["Love","Fifteen","Thirty","Forty"] array
# into a named module-level tuple. See ../../SCENARIOS.md for the contract.
from dataclasses import dataclass

# The first point count at which the game enters the endgame —
# Advantage or Win. Below this threshold, unequal scores render as
# "<Point>-<Point>" (in-play); at or above, the leader's name appears.
ENDGAME_THRESHOLD = 4

# The first point count at which equal scores collapse to "Deuce"
# rather than "<Point>-All". Legacy: `p1Score >= 3` when p1Score == p2Score.
DEUCE_THRESHOLD = 3

POINT_NAMES = ("Love", "Fifteen", "Thirty", "Forty")


# Refactoring 2 — Introduce Parameter Object (Member 5, Aqsa Asif).
# get_score used to take 4 loose values (p1_score, p2_score, p1_name,
# p2_name). They travel together everywhere, so they are now one object.
# The scoring helpers take a Score instead of 4 separate arguments.
# get_score below keeps its old 4-argument form as a thin wrapper, so the
# 16 characterization tests — which call it directly — are unchanged.
@dataclass
class Score:
    player1_points: int
    player2_points: int
    player1_name: str
    player2_name: str


def _point_name(score: int) -> str:
    return POINT_NAMES[score]


def get_score(p1_score: int, p2_score: int, p1_name: str, p2_name: str) -> str:
    return _score(Score(p1_score, p2_score, p1_name, p2_name))


def _score(score: Score) -> str:
    if score.player1_points == score.player2_points:
        return _equal_score(score)
    if score.player1_points >= ENDGAME_THRESHOLD or score.player2_points >= ENDGAME_THRESHOLD:
        return _endgame_score(score)
    return _in_play_score(score)


def _equal_score(score: Score) -> str:
    if score.player1_points >= DEUCE_THRESHOLD:
        return "Deuce"
    return f"{_point_name(score.player1_points)}-All"


def _endgame_score(score: Score) -> str:
    diff = score.player1_points - score.player2_points
    if diff == 1:
        return f"Advantage {score.player1_name}"
    if diff == -1:
        return f"Advantage {score.player2_name}"
    if diff >= 2:
        return f"Win for {score.player1_name}"
    return f"Win for {score.player2_name}"


def _in_play_score(score: Score) -> str:
    return f"{_point_name(score.player1_points)}-{_point_name(score.player2_points)}"


# Refactoring 1 — Extract Class (Member 5, Aqsa Asif).
# The score used to live only in the free function get_score above.
# TennisGame now owns the two players' points and names, so a game can be
# played point by point. get_score is unchanged and still does the scoring;
# the class only wraps it, so the 16 characterization tests still pass.
class TennisGame:
    def __init__(self, player1_name: str, player2_name: str):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name: str) -> None:
        if player_name == self.player1_name:
            self.player1_score += 1
        else:
            self.player2_score += 1

    def score(self) -> str:
        return get_score(
            self.player1_score,
            self.player2_score,
            self.player1_name,
            self.player2_name,
        )
