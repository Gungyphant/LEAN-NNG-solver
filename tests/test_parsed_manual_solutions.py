import pytest

from lean import Proven
from program_parser import execute_program


def test_tutorial_one():
    with pytest.raises(Proven):
        execute_program("""
example (x q : ℕ) : 37 * x + q = 37 * x + q := by
rfl
"""[1:-1])  # [1:-1] gets rid of the leading and trailing \n that make the string more readable


def test_tutorial_two():
    with pytest.raises(Proven):
        execute_program("""
example (x y : ℕ) (h : y = x + 7) : 2 * y = 2 * (x + 7) := by
rw [h]
rfl
"""[1:-1])
