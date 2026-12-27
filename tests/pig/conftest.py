"""Shared test helpers for the pig package."""

import pytest


class FakeDie: ...  # moved here from test_game.py, unchanged


@pytest.fixture
def fake_die():
    """Make a die that rolls the given values: fake_die(6, 6, 1)."""
    return FakeDie
