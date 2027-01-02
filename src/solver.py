import sys
from functools import cache
import itertools

from classes import Equation
from lean import Proven
from parsers import parse_equation
from program_parser import State, parse_setup, execute_line

TACTIC_UNLOCK_POINTS: dict[str, tuple[int, int]] = {  # {tactic: (world_number, level_number)}
    "rfl": (1, 1),
    "rw":  (1, 1),
}

THEOREM_UNLOCK_POINTS: dict[str, tuple[int, int]] = {  # {theorem: (world_number, level_number)}
}

TACTIC_USAGES: dict[str, list[type | list[type]]] = {
    "rfl": [],
    "rw": [list[Equation]]
}


def solve(start_state: State, progress: tuple[int, int] | None = None):
    preceding_states: dict[State, tuple[State | None, str | None]] = {start_state: (None, None)}  # {state: (preceding_state, move_taken)}
    unchecked_states = [start_state]

    while unchecked_states:
        state = unchecked_states.pop()

        valid_tactics = list(TACTIC_UNLOCK_POINTS.keys()) if progress is None else [
            tactic
            for tactic, tactic_unlock in TACTIC_UNLOCK_POINTS.items()
            if progress[0] > tactic_unlock[0] or (progress[0] == tactic_unlock[0] and progress[1] >= tactic_unlock[1])
        ]

        valid_moves = []
        for tactic in valid_tactics:
            usages = TACTIC_USAGES[tactic]
            if not usages:
                # Takes no arguments
                valid_moves.append(tactic)
            else:
                possible_values = [
                    state[1] if type == Equation else print(f"NotImplementedError: Unexpected type {type}", file=sys.stderr) or exit()
                    for type in (usage[0].__args__[0] if isinstance(usage, list) else usage.__args__[0] for usage in usages)  # type: ignore[unresolved-references]
                ]
                for values in itertools.product(*possible_values):
                    valid_moves.append(f"{tactic} {" ".join(f"[{value}]" if usage.__origin__ == list else value for value, usage in zip(values, usages))}")  # type: ignore[unresolved-references]

        for valid_move in valid_moves:
            try:
                new_state = execute_line(valid_move, state)
            except Proven:
                actions = [valid_move]
                while state is not None:
                    state, move_taken = preceding_states[state]
                    actions.append(move_taken)
                return "\n".join(actions[-2::-1])  # -2 discards the first element which is always None
            else:
                if new_state not in preceding_states and new_state not in unchecked_states:
                    unchecked_states.append(new_state)
                    preceding_states[new_state] = (state, valid_move)


if __name__ == "__main__":
    print(solve(parse_setup("example (x q : ℕ) : 37 * x + q = 37 * x + q := by"), (1, 1)), end="\n\n")
    print(solve(parse_setup("example (x y : ℕ) (h : y = x + 7) : 2 * y = 2 * (x + 7) := by"), (1, 2)), end="\n\n")
