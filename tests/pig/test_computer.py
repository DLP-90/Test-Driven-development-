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
# [X] 8.  rolls until the strategy holds, then holds: dice 6, 6, 6, 4 give 22, and it is Bo's turn
# [X] 9.  stops on a 1: dice 5, 1 give a score of 0, and it is Bo's turn
# [X] 10. returns the values it rolled: dice 6, 6, 6, 4 return [6, 6, 6, 4]
# [X] 11. can win the game: score 95, a 6, and Ada has won
# [X] 12. two computer players play a whole game to the end

import pytest

from pig.computer import HoldAt, play_turn
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


# 1. & 2.
@pytest.mark.parametrize("turn_total, expected", [(0, True), (20, False)])
def test_hold_at_20_decides_based_on_limit(game, turn_total, expected):
    strategy = HoldAt(20)
    game.turn_total = turn_total

    assert strategy.wants_to_roll(game) is expected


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


# 6. & 7.
@pytest.mark.parametrize("turn_total, expected", [(5, False), (4, True)])
def test_decides_to_roll_based_on_whether_holding_wins(game, turn_total, expected):
    strategy = HoldAt(20)
    game.scores[game.player] = 95
    game.turn_total = turn_total

    assert strategy.wants_to_roll(game) is expected


# 8.
def test_play_turn_rolls_until_the_limit_then_holds(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 22
    assert game.player == "Bo"


# 9.
def test_one_ends_turn_with_zero_point_added(game, fake_die):
    game.die = fake_die(5, 1)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


# 10.
def test_returns_the_values_it_rolled(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    result = play_turn(game, HoldAt(20))

    assert result == [6, 6, 6, 4]


# 11.
def test_can_win_the_game(game, fake_die):
    game.scores["Ada"] = 95
    game.die = fake_die(6)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 101
    assert game.winner == "Ada"


# 12.
def test_a_game_between_two_computer_players_ends():
    game = PigGame(["Ada", "Bo"])
    players = {"Ada": HoldAt(20), "Bo": HoldAt(25)}

    while not game.is_over():
        play_turn(game, players[game.player])

    assert game.scores[game.winner] >= 100
