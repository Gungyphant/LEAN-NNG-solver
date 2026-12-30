class Singleton:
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


def parse(thing: str) -> Equation | Expression:
    """Convert text into an equation/expression
    This function examines the passed text to determine if it represents an equation, a binary operation, or a
    singleton, and then calls the corresponding function

    :param thing: The text to parse
    :return: The parsed mathematical statement
    """
    if "=" in thing:
        return parse_equation(thing)
    else:
        return parse_expression(thing)


def parse_equation(equation: str) -> Equation:
    """Convert text into an equation

    :param equation: The text to parse. Must contain an =.
    :return:
    """
    str_left, str_right = equation.split("=")

    left = parse_expression(str_left)
    right = parse_expression(str_right)

    return Equation(left, right)


def parse_expression(expression: str) -> Expression:
    """Convert text into an expression

    :param expression: The text to parse. Singletons have .isalnum() as True, and operators have it as False
    :return:
    """
    # Clean up the expression:
    expression = expression.replace(" ", "")

    current_bracket_depth = 0
    currently_on_the_left = True

    left = ""
    right = ""
    operator = ""

    for char in expression:
        if char == "(":
            current_bracket_depth += 1
        elif char == ")":
            current_bracket_depth -= 1

        if current_bracket_depth == 0 and not char.isalnum() and char not in "()":  # Are we currently not in any brackets AND is the char a valid operator?
            if operator:
                # In LEAN, operators act left-to-right, e.g. 1 + 2 + 3 == (1 + 2) + 3
                # Hence, only the last unbracketed operator is the top-level one; once parsed, the above statement
                #  should have left = 1 + 2 and right = 3
                # We've found another unbracketed operator, so everything so far is on the left
                left += operator + right
                right = ""
            operator = char
            currently_on_the_left = False

        else:
            if currently_on_the_left:
                left += char
            else:
                right += char

    if not operator:
        if left.startswith("(") and left.endswith(")"):
            # It's a bracketed expression
            return parse_expression(left[1:-1])
        else:
            # It's a singleton
            return Singleton(left)

    else:
        # It's a binary operation
        return BinaryOperation(parse_expression(left), operator, parse_expression(right))
