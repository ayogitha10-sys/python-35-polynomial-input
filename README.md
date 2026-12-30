# 35 · Check a polynomial with input()

Read x and a target value, then check whether a polynomial evaluated at x equals the target.

This is a Python 3 adaptation of [HackerRank Input()](https://www.hackerrank.com/challenges/input/problem). The linked exercise uses Python 2.

## Start with a fixed formula

Try this small example in Jupyter first. Enter `3 10` when asked.

```python
# Read two whole numbers separated by a space.
x, target = map(int, input().split())
# Two stars mean “raise to a power”. Here we square x.
answer = x ** 2 + 1
# Compare 9 + 1 with 10.
print(answer == target)
```

## Run the full problem

The full program accepts a different formula each time. Enter these two lines separately.

```text
1 4
x**3 + x**2 + x + 1
```

The first line gives x = 1 and target = 4. Substitute 1 wherever x appears. The sum is 1 + 1 + 1 + 1, so the program prints `True`.

## How the formula is read

Python 3 reads the second line as text. The built-in ast module splits the expression into smaller parts. The helper handles each part in turn. For `x**2 + 1`, it finds the value of x, squares it, adds one and compares the answer with the target. This avoids running arbitrary commands from the input.

Use small classroom examples with integers, x, parentheses, +, -, * and **. Exponents must be between 0 and 100. Write `2*x` for multiplication.

**Try it.** Enter `2 6` followed by `x**2 + 1`. What should appear?

<details><summary>Check your answer</summary>

2 squared plus 1 gives 5. The target is 6, so the answer is False.

</details>

## Run locally

Open [the commented solution](solution.py) in Jupyter and press **Shift + Enter**. You can also run these commands in the repository folder with Python 3.

```bash
python solution.py
python test_solution.py
```

The second command runs the [practice checks](test_solution.py). No extra packages are needed.
