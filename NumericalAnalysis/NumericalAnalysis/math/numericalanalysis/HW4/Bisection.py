import math

import numpy as np

s = np.arcsin(0.5625)
eps = 1e-12
a = 0
b = math.pi / 2

i = 1

f = lambda x: np.sin(x) - 0.5625

while abs(s - (a+b)/2) > eps:
    if f(a) * f((a+b)/2) < 0:
        b = (a+b)/2
    else:
        a = (a+b)/2
    # print("%.10f, %.10f" % (a, b))
    i += 1

print("Done")
print("sin(0.5625) =", (a+b)/2)
print("Iterations:", i)


