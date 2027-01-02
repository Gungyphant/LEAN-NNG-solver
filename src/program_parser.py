import re

from classes import Equation
from parsers import parse, parse_equation
from lean import rfl, rw

State = tuple[Equation, frozendict[str, Equation]]  # (goal, {name: assumptions})


def execute_line(line: str, state: State) -> State:
    """Execute a line and return the state after doing so

    :param line: The line to execute
    :param state: The current state
    :return: The state after executing the line
    """
    goal, assumptions = state
    tactic, *rest = line.split(" ")

    match tactic:
        case "rfl":
            goal = rfl(goal)

        case "rw":
            applied_assumption_strs = "".join(rest)[1:-1].split(",")
            are_reversed = [n.endswith(r"\l") for n in applied_assumption_strs]
            applied_assumptions = [state[1][n.replace(r"\l", "")] for n in applied_assumption_strs]
            goal = rw(goal, list(zip(applied_assumptions, are_reversed)))

    return goal, assumptions


def parse_setup(setup: str) -> State:
    match = re.match(r"^\w+ ((\([^)]+\)) (?P<assumptions>(\([^)]+\) )*))?: (?P<goal>.+) := .+$", setup)
    assert match is not None
    str_goal = match.group("goal")
    goal = parse_equation(str_goal)
    assumptions_bit = match.group("assumptions")
    assumptions = {}
    for named_assumption in re.findall(r"\([^)]+\)", assumptions_bit):
        name, str_assumption = named_assumption[1:-1].split(" : ")
        assumptions[name] = parse(str_assumption)

    return goal, frozendict(assumptions)


def execute_program(full_program: str, *, start_state: State | None = None) -> State:
    """Execute a LEAN program

    :param full_program: The LEAN program to execute
    :param start_state: The initial setup. If None, the setup line should be included at the start of the program
    :raises Proven: If the program successfully proved the goal.
    :return: The state of the goal and assumptions after executing the program, if it failed to prove the goal.
    """
    program: list[str]
    if start_state is None:
        setup, *program = full_program.splitlines()
        state = parse_setup(setup)
    else:
        program = full_program.splitlines()
        state = start_state

    for line in program:
        state = execute_line(line, state)
    return state
