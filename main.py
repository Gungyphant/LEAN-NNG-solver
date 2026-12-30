class Singleton:
    value: str | int   # variable or number

    def __init__(self,
                 value: str | int
                 ) -> None:
        self.value = value

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return str(self)


class BinaryOperation:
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


Expression = Singleton | BinaryOperation


class Equation:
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
        self.left_side = left_side
        self.right_side = right_side

    def __str__(self) -> str:
        return f"{str(self.left_side)} = {str(self.right_side)}"

    def __repr__(self) -> str:
        return str(self)
