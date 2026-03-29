import numpy as np
from scipy.linalg import norm

## Critical Points of x**3 - y**3 + 6*x*y

X = np.array([2,-1.5])

### Function (cubic), minimum at (2, -2), saddlepoint at (0, 0)
f  = lambda x: x[0]**3 - x[1]**3 + 6*x[0]*x[1]
df = lambda x: np.array([3*x[0]**2 + 6*x[1], -3*x[1]**2 + 6*x[0]])

tol=1.e-5
i=0

while norm(df(X)) > tol and i < 4000:
    i += 1
    a = 0.01
    X = X - a*df(X)

# Print critical point
print("Critical Point 1: " , np.round(X))

X = np.array([.01, .01])

i=0

while norm(df(X)) > tol and i < 55:
    i += 1
    a = 0.01
    X = X - a*df(X)

# Print critical point
print("Critical Point 2: " , np.round(X))
