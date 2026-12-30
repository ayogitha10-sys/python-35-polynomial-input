from solution import solve

assert solve(1, 4, 'x**3 + x**2 + x + 1')
assert not solve(2, 6, 'x**2 + 1')
assert solve(-3, 10, 'x**2 + 1')
assert solve(0, 5, '2*x + 5')
assert solve(3, 4, '(x - 1)**2')
print('All five checks passed.')
