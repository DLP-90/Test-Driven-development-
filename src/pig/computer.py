"""Computer players for Pig."""


class HoldAt:
    """A strategy that rolls until a specified turn total is reached."""

    def __init__(self, limit=20):
        self.limit = limit

    def wants_to_roll(self, game):
        reached_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal
        return not (reached_limit or holding_wins)


def play_turn(game, strategy):
    """Play a turn by rolling until the strategy decides to hold."""
    rolls = []

    while strategy.wants_to_roll(game):
        value = game.roll()
        rolls.append(value)
        if game.turn_total == 0:
            return rolls

    game.hold()
    return rolls
