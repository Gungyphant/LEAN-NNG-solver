import pytest

from src.classes import *
from src.lean import *


def test_tutorial_one():
    goal: Equation = parse("37 * x + q = 37 * x + q")  # type: ignore[bad-assignment] (assume that parse is working right)
    with pytest.raises(Proven):
        rfl(goal)
