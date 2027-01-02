import pytest

from lean import Proven
from program_parser import parse_setup, execute_program
from solver import solve


def test_tutorial_one():
    setup = parse_setup("example (x q : ℕ) : 37 * x + q = 37 * x + q := by")
    solution = solve(setup, (1, 1))

    with pytest.raises(Proven):
        execute_program(solution, start_state=setup)

    assert solution.count("\n") <= 1, "A better solution exists:\nrfl"


def test_tutorial_two():
    setup = parse_setup("example (x y : ℕ) (h : y = x + 7) : 2 * y = 2 * (x + 7) := by")
    solution = solve(setup, (1, 2))

    with pytest.raises(Proven):
        execute_program(solution, start_state=setup)

    assert solution.count("\n") <= 2, "A better solution exists:\nrw [h]\nrfl"
