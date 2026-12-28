"""Tests for pig.computer: a computer player for Pig, built test first."""

# The test list. Tick off each item as it turns green, [ ] to [x]:
#
# [X] 1.  HoldAt(20) rolls when the turn total is 0
# [X] 2.  HoldAt(20) holds when the turn total is 20
# [X] 3.  HoldAt(20) rolls when the turn total is 19, and holds at 25
# [X] 4.  the limit is 20 by default
# [X] 5.  the limit can be chosen: HoldAt(10) holds at 10
# [X] 6.  holds below the limit when holding wins the game: score 95, turn total 5, goal 100
# [X] 7.  rolls when holding is one short of winning: score 95, turn total 4
# [ ] 8.  rolls until the strategy holds, then holds: dice 6, 6, 6, 4 give 22, and it is Bo's turn
# [ ] 9.  stops on a 1: dice 5, 1 give a score of 0, and it is Bo's turn
# [ ] 10. returns the values it rolled: dice 6, 6, 6, 4 return [6, 6, 6, 4]
# [ ] 11. can win the game: score 95, a 6, and Ada has won
# [ ] 12. two computer players play a whole game to the end

import pytest

from pig.computer import HoldAt
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


# 1.
def test_hold_at_20_rolls_when_the_turn_total_is_0(game):
    strategy = HoldAt(20)

    assert strategy.wants_to_roll(game)


# 2.
def test_hold_at_20_holds_when_the_turn_total_is_20(game):
    strategy = HoldAt(20)
    game.turn_total = 20

    assert not strategy.wants_to_roll(game)


# 3.
def test_hold_at_20_rolls_when_the_turn_total_is_19_and_holds_at_25(game):
    strategy = HoldAt(20)
    game.turn_total = 19

    assert strategy.wants_to_roll(game)
    game.turn_total = 25

    assert not strategy.wants_to_roll(game)


# 4.
def test_the_limit_is_20_by_default(game):
    strategy = HoldAt()

    assert strategy.limit == 20


# 5.
def test_the_limit_can_be_chosen_hold_at_10_holds_at_10(game):
    strategy = HoldAt(10)
    game.turn_total = 10

    assert not strategy.wants_to_roll(game)


# 6.
def test_holds_when_it_would_win_the_game(game):
    strategy = HoldAt(20)
    game.scores[game.player] = 95
    game.turn_total = 5

    assert not strategy.wants_to_roll(game)


# 7.
def test_rolls_when_holding_is_one_short_of_winning_score_95_turn_total_4(game):
    strategy = HoldAt(20)
    game.scores[game.player] = 95
    game.turn_total = 4

    assert strategy.wants_to_roll(game)
