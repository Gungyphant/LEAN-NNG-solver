from classes import Equation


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
