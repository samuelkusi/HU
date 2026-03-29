def hybrid(f, x0, x1, eps):
    x = 0
    i = 0
    while abs(x0 - x) > eps:
        # Apply a step of the secant method
        m = (f(x1) - f(x0)) / (x1 - x0)
        x = x0
        c = x1 - f(x1) / m
        i += 1

        # Check if c is inside [x0, x1]
        x2 = c if x0 <= c <= x1 else (x0 + x1) / 2
        x0 = x2

    # Return the approximated root
    return (x0, i)

# Define the function f(x) = x^2 - 2
f = lambda x: x**2 - 2

# Initial interval containing a root of f(x)
x0 = 1
x1 = 1.5

# Tolerance level
eps = 1e-13

# Apply the hybrid method to find the root
root = hybrid(f, x0, x1, eps)
print(root[0])
print(root[1])

