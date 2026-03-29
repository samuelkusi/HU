import numpy as np

s = np.arcsin(0.5625)
eps = 1e-12
x0 = 0

i = 0

f = lambda x: np.sin(x) - 0.5625
fp = lambda x: np.cos(x)

while abs(s - x0) > eps:
    x0 = x0 - f(x0)/fp(x0)
    i += 1

print("Done")
print("sin(0.5625) =", x0)
print("Iterations:", i)
