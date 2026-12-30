# Check the expression at x against the expected answer.
def solve(x, expected, expression):
    # Load the Python expression parser.
    import ast
    # Calculate the value of one part of the expression.
    def value(node):
        # Recognize an integer literal.
        if isinstance(node, ast.Constant) and type(node.value) is int:
            # Return that number unchanged.
            return node.value
        # Recognize the variable x.
        if isinstance(node, ast.Name) and node.id == "x":
            # Substitute the supplied input.
            return x
        # Look for a sign on one term.
        if isinstance(node, ast.UnaryOp):
            # Check for a minus sign.
            if isinstance(node.op, ast.USub):
                # Negate the term.
                return -value(node.operand)
            # Check for a plus sign.
            if isinstance(node.op, ast.UAdd):
                # Keep the term unchanged.
                return value(node.operand)
        # Look for an operation joining two terms.
        if isinstance(node, ast.BinOp):
            # Calculate the left side recursively.
            a = value(node.left)
            # Calculate the right side recursively.
            b = value(node.right)
            # Recognize addition.
            if isinstance(node.op, ast.Add):
                # Add the sides.
                return a + b
            # Recognize subtraction.
            if isinstance(node.op, ast.Sub):
                # Subtract the right side.
                return a - b
            # Recognize multiplication.
            if isinstance(node.op, ast.Mult):
                # Multiply the sides.
                return a * b
            # Allow small nonnegative powers.
            if isinstance(node.op, ast.Pow) and 0 <= b <= 100:
                # Raise a to the power b.
                return a ** b
        # Reject other syntax.
        raise ValueError("Unsupported term")
    # Parse a single expression into parts without running it.
    tree = ast.parse(expression.strip(), mode="eval")
    # Calculate the root expression and compare it with the target.
    return value(tree.body) == expected


# Read two lines when you run this program.
if __name__ == "__main__":
    # Split the first line at spaces and convert both parts to integers.
    x, expected = map(int, input().split())
    # Read the polynomial as text on the second line.
    expression = input()
    # Print True for a match and False otherwise.
    print(solve(x, expected, expression))
