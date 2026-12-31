from typing import TypeVar

from classes import Equation, Statement


class Proven(BaseException):
    """Raised to show that a goal has been proven"""


def rfl(goal: Equation) -> Equation:
    """``rfl`` proves goals of the form `X = X`. In other words, the ``rfl`` tactic will close any goal of the form
    `A = B` if `A` and `B` are identical. ``rfl`` is short for "reflexivity (of equality)".

    :param goal: The goal to apply ``rfl`` on
    :raises Proven: If the goal is of the correct form
    :returns: ``goal``
    """
    if goal.left_side == goal.right_side:
        raise Proven(f"Proven by rfl")
    else:
        return goal


StatementT = TypeVar("StatementT", bound=Statement)


def rw(statement: StatementT, proofs: list[tuple[Equation, bool] | Equation]) -> StatementT | Equation:
    """If `h` is a proof of an equality `X = Y`, then ``rw [h]`` will change all `Xs` in the goal to `Ys`. It's the
    way to "substitute in".

    :param statement: The statement to rw into
    :param proofs: The proofs to rw in, with a bool dictating if the proof has been reversed
    :return: ``statement`` after applying ``rw`` on it
    """
    for element in proofs:
        if isinstance(element, tuple):
            proof, is_reversed = element
        else:
            proof, is_reversed = element, False
        if is_reversed:
            proof = Equation(proof.right_side, proof.left_side)
        statement = statement.rw(proof)
    return statement
