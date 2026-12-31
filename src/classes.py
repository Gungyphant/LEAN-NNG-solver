from abc import ABC, abstractmethod
from typing import TypeVar

T = TypeVar("T")


class Statement(ABC):
    @abstractmethod
    def rw(self: T,
           proof: Equation,
           ) -> T:
        """Execute rw on the statement

        :param proof: The proof to rw in
        :return: This statement after doing the rw
        """
        raise NotImplementedError()


class Singleton(Statement):
    value: str | int   # variable or number

    def __init__(self,
                 value: str | int
                 ) -> None:
        if not isinstance(value, str | int):
            raise TypeError(f"Singletons must be formed of str or int")

        self.value = value

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return str(self)

    def __eq__(self,
               value: object,
               /) -> bool:
        return isinstance(value, Singleton) and value.value == self.value

    def __hash__(self) -> int:
        return hash(self.value)

    def rw(self: T,
           proof: Equation,
           ) -> T:
        return proof.right_side if self == proof.left_side else Singleton(self.value)


class BinaryOperation(Statement):
    left_side: Expression
    right_side: Expression
    operator: str

    def __init__(self,
                 left_side: Expression,
                 operator: str,
                 right_side: Expression
                 ) -> None:
        """

        :param left_side: The part of the operation before the operand
        :param operator: The operand
        :param right_side: The part of the operation after the operand
        """
        if not isinstance(left_side, Expression):
            raise TypeError(f"The left side of the operation must be an Expression")
        if not isinstance(operator, str):
            raise TypeError(f"The operator must be a string")
        elif operator.isalnum():
            raise ValueError(f"The operator must not be alphanumeric")
        if not isinstance(right_side, Expression):
            raise TypeError(f"The right side of the operation must be an Expression")

        self.left_side = left_side
        self.operator = operator
        self.right_side = right_side

    def __str__(self) -> str:
        return (
            f"{
                f"({repr(self.left_side)})"
                if isinstance(self.left_side, BinaryOperation) and self.left_side.operator != self.operator else
                f"{repr(self.left_side)}"
            } "
            f"{self.operator} "
            f"{
                f"({str(self.right_side)})" 
                if isinstance(self.right_side, BinaryOperation) else 
                f"{str(self.right_side)}"
            }"
        )

    def __repr__(self) -> str:
        return (
            f"{
                f"({repr(self.left_side)})"
                if isinstance(self.left_side, BinaryOperation) else
                f"{repr(self.left_side)}"
            } "
            f"{self.operator} "
            f"{
                f"({str(self.right_side)})" 
                if isinstance(self.right_side, BinaryOperation) else 
                f"{str(self.right_side)}"
            }"
        )

    def __eq__(self,
               value: object,
               /) -> bool:
        return (
                isinstance(value, BinaryOperation)
                and self.left_side == value.left_side
                and self.operator == value.operator
                and self.right_side == value.right_side
        )

    def __hash__(self) -> int:
        return hash((self.left_side, self.operator, self.right_side))

    def rw(self: T,
           proof: Equation,
           ) -> T:
        return BinaryOperation(self.left_side.rw(proof), self.operator, self.right_side.rw(proof))


Expression = Singleton | BinaryOperation


class Equation(Statement):
    left_side: Expression
    right_side: Expression

    def __init__(self,
                 left_side: Expression,
                 right_side: Expression,
                 ) -> None:
        """

        :param left_side: The part of the equation before the equals sign
        :param right_side: The part of the equation after the equals sign
        """
        if not isinstance(left_side, Expression):
            raise TypeError(f"The left side of the equation must be an Expression")
        if not isinstance(right_side, Expression):
            raise TypeError(f"The right side of the equation must be an Expression")

        self.left_side = left_side
        self.right_side = right_side

    def __str__(self) -> str:
        return f"{str(self.left_side)} = {str(self.right_side)}"

    def __repr__(self) -> str:
        return str(self)

    def __eq__(self,
               value: object,
               /) -> bool:
        return isinstance(value, Equation) and self.left_side == value.left_side and self.right_side == value.right_side

    def __hash__(self) -> int:
        return hash((self.left_side, self.right_side))

    def rw(self: T,
           proof: Equation,
           ) -> T:
        return Equation(self.left_side.rw(proof), self.right_side.rw(proof))
