from Q1 import hybrid

import numpy as np
import math
from scipy.optimize import root_scalar

x0 = 0
x1 = math.pi/2

print("""Solving the equation sin(x) = 0.5625 with 5 methods:
Bisection, Hybrid, Secant and Newton""")

f   = lambda x: np.sin(x) - 0.5625
fp  = lambda x: np.cos(x)

sol = root_scalar(f, bracket=[x0,x1], method='bisect')
print("Bisection: ","x =", sol.root,", iterations = ", sol.iterations)

sol = hybrid(f, x0, x1, 1e-12)
print("Hybrid:    ","x =", sol[0],", iterations = ", sol[1])

sol = root_scalar(f,x0=x0,x1=x1, method='secant')
print("Secant:    ","x =",sol.root,", iterations = ", sol.iterations)

sol = root_scalar(f,fprime=fp,x0=x0, method='newton')
print("Newton:    ","x =",sol.root,", iterations = ", sol.iterations)

print("            x =", np.arcsin(0.5625))
