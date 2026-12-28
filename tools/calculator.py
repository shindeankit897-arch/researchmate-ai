import ast
import operator


# Allowed mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression: str) -> dict:
    """
    Safely evaluate basic mathematical expressions.
    """

    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):

            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return node.value

                raise ValueError("Invalid number")

            if isinstance(node, ast.BinOp):

                operator_type = type(node.op)

                if operator_type not in OPERATORS:
                    raise ValueError("Unsupported operation")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if operator_type is ast.Pow and abs(right) > 10:
                    raise ValueError("Exponent is too large")

                result = OPERATORS[operator_type](left, right)

                if abs(result) > 1e15:
                    raise ValueError("Result is too large")

                return result

            if isinstance(node, ast.UnaryOp):

                operator_type = type(node.op)

                if operator_type not in OPERATORS:
                    raise ValueError("Unsupported operation")

                return OPERATORS[operator_type](
                    evaluate(node.operand)
                )

            raise ValueError("Invalid mathematical expression")

        result = evaluate(tree)

        return {
            "success": True,
            "expression": expression,
            "result": result
        }

    except Exception as error:

        return {
            "success": False,
            "expression": expression,
            "error": str(error)
        }