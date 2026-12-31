from classes import Equation, Expression, Singleton, BinaryOperation, Statement


def parse(thing: str) -> Statement:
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
