import pytest

from lean import Proven
from program_parser import execute_program


def test_tutorial_one():
    with pytest.raises(Proven):
        execute_program("""example (x q : ℕ) : 37 * x + q = 37 * x + q := by\nrfl""")
