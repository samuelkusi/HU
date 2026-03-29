import numpy as np
import math

s = np.arcsin(0.5625)
eps = 1e-12
x0 = 0
x1 = math.pi/2

i = 0

f = lambda x: np.sin(x) - 0.5625

while abs(x1-x0) > eps:
    s10 = (f(x1) - f(x0)) / (x1 - x0)
    a = x1
    x1 = x1 - f(x1) / s10
    # print(x1)
    x0 = a
    i += 1

print("Done")
print("sin(0.5625) =", x1)
print("Iterations:", i)