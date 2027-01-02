from parsers import parse_equation
from program_parser import parse_setup


def test_tutorial_one():
    assert parse_setup("example (x q : ℕ) : 37 * x + q = 37 * x + q := by") == (parse_equation("37 * x + q = 37 * x + q"), {})
