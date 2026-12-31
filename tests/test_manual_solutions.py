import pytest

from src.classes import Singleton, BinaryOperation, Expression, Equation
from src.parsers import parse, parse_equation, parse_expression
from src.lean import Proven, rfl


def test_tutorial_one():
    goal: Equation = parse("37 * x + q = 37 * x + q")  # type: ignore[bad-assignment] (assume that parse is working right)
    with pytest.raises(Proven):
        rfl(goal)
