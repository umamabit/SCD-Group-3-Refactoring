# Clean tennis scorer — characterization-equivalent to the legacy getScore
# function from the kata brief. Three named branches (equal / endgame /
# in-play) replace the original's nested if/else over raw point counts;
# PointNames.name() turns a point count into its word ("Love", "Fifteen",
# "Thirty", "Forty"). See ../../SCENARIOS.md for the contract.
from dataclasses import dataclass

# The first point count at which the game enters the endgame —
# Advantage or Win. Below this threshold, unequal scores render as
# "<Point>-<Point>" (in-play); at or above, the leader's name appears.
ENDGAME_THRESHOLD = 4

# The first point count at which equal scores collapse to "Deuce"
# rather than "<Point>-All". Legacy: `p1Score >= 3` when p1Score == p2Score.
DEUCE_THRESHOLD = 3

# Refactoring 4 — Extract point-name lookup (Member 6, Fatima Akbar).
# The point-name lookup used to be a bare tuple indexed in several places.
# It now lives in exactly one place: PointNames.name().
class PointNames:
    NAMES = ("Love", "Fifteen", "Thirty", "Forty")

    @staticmethod
    def name(points: int) -> str:
        return PointNames.NAMES[points]


# Refactoring 2 — Introduce Parameter Object (Member 5, Aqsa Asif).
# get_score used to take 4 loose values (p1_score, p2_score, p1_name,
# p2_name). They travel together everywhere, so they are now one object.
# get_score below keeps its old 4-argument form as a thin wrapper, so the
# 16 characterization tests — which call it directly — are unchanged.
@dataclass
class Score:
    player1_points: int
    player2_points: int
    player1_name: str
    player2_name: str


def get_score(p1_score: int, p2_score: int, p1_name: str, p2_name: str) -> str:
    return _score(Score(p1_score, p2_score, p1_name, p2_name))


# Refactoring 3 — Replace Conditional with Polymorphism (Member 6, Fatima Akbar).
# This is the "extract scoring rules" focus of the assignment. The rule used
# to be picked by if/else in _score. Now each rule is its own class: it knows
# when it applies (applies_to) and how to score (score). _score only asks the
# rules in order and uses the first one that applies — no if/else left here.
# Each rule keeps the exact behaviour the old helper had, so the tests do
# not change.
class ScoringRule:
    def applies_to(self, score: Score) -> bool:
        raise NotImplementedError

    def score(self, score: Score) -> str:
        raise NotImplementedError


class EqualScoreRule(ScoringRule):
    def applies_to(self, score: Score) -> bool:
        return score.player1_points == score.player2_points

    def score(self, score: Score) -> str:
        if score.player1_points >= DEUCE_THRESHOLD:
            return "Deuce"
        return f"{PointNames.name(score.player1_points)}-All"


class EndgameRule(ScoringRule):
    def applies_to(self, score: Score) -> bool:
        return (
            score.player1_points >= ENDGAME_THRESHOLD
            or score.player2_points >= ENDGAME_THRESHOLD
        )

    def score(self, score: Score) -> str:
        diff = score.player1_points - score.player2_points
        if diff == 1:
            return f"Advantage {score.player1_name}"
        if diff == -1:
            return f"Advantage {score.player2_name}"
        if diff >= 2:
            return f"Win for {score.player1_name}"
        return f"Win for {score.player2_name}"


class InPlayRule(ScoringRule):
    def applies_to(self, score: Score) -> bool:
        return True

    def score(self, score: Score) -> str:
        return f"{PointNames.name(score.player1_points)}-{PointNames.name(score.player2_points)}"


SCORING_RULES = (EqualScoreRule(), EndgameRule(), InPlayRule())


def _score(score: Score) -> str:
    for rule in SCORING_RULES:
        if rule.applies_to(score):
            return rule.score(score)
    raise ValueError("No scoring rule applies")


# Refactoring 1 — Extract Class (Member 5, Aqsa Asif).
# The score used to live only in the free function get_score above.
# TennisGame now owns the two players' points and names, so a game can be
# played point by point. get_score is unchanged and still does the scoring;
# the class only wraps it, so the 16 characterization tests still pass.
class TennisGame:
    # The game now keeps its state in one Score object (Refactoring 2).
    def __init__(self, player1_name: str, player2_name: str):
        self._score = Score(0, 0, player1_name, player2_name)

    def won_point(self, player_name: str) -> None:
        if player_name == self._score.player1_name:
            self._score.player1_points += 1
        else:
            self._score.player2_points += 1

    def score(self) -> str:
        return _score(self._score)
