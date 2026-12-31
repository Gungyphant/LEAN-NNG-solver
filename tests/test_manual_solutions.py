import pytest

from src.classes import Equation
from src.parsers import parse
from src.lean import Proven, rfl, rw


def test_tutorial_one():
    goal: Equation = parse("37 * x + q = 37 * x + q")  # type: ignore[bad-assignment] (assume that parse is working right)

    with pytest.raises(Proven):
        rfl(goal)


def test_tutorial_two():
    goal: Equation = parse("2 * y = 2 * (x + 7)")  # type: ignore[bad-assignment]
    h: Equation = parse("y = x + 7")  # type: ignore[bad-assignment]

    goal = rw(goal, [h])
    assert goal == parse("2 * (x + 7) = 2 * (x + 7)")

    with pytest.raises(Proven):
        rfl(goal)
