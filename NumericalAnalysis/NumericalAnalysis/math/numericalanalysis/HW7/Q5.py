# Import necessary libraries
import numpy as np
from scipy import linalg
from scipy.linalg import norm

X = np.array([0,1])

### Function 1 (quadratic), minimum at (-1,4)
f  = lambda x: 5*x[0]**2 + 4*x[0]*x[1] + x[1]**2 - 6*x[0] - 4*x[1] + 15
df = lambda x: np.array([10*x[0]+4*x[1]-6, 4*x[0]+2*x[1]-4])

### Function 2 (quartic), minimum at about (-0.1472439849989,2.245791889806)
#f  = lambda x: 5*x[0]**2 + 4*x[0]*x[1] + x[1]**2 - 6*x[0] - 4*x[1] + 15 + 2*x[0]**4 + x[0]**2*x[1]**2
#df = lambda x: np.array([10*x[0]+4*x[1]-6+8*x[0]**3+2*x[0]*x[1]**2, 4*x[0]+2*x[1]-4+2*x[1]*x[0]**2])

### Function 3 (Rosenbrock's function), minimum at (1,1)
# f  = lambda x: 100*(x[1] - x[0]**2)**2 + (1 - x[0])**2
# df = lambda x: np.array([-400*x[0]*(x[1] - x[0]**2) - 2*(1-x[0]), 200*(x[1] - x[0]**2)])

### Function 4 (quartic), minumum at (0,0)
# f  = lambda x: x[0]**4 + x[1]**4
# df = lambda x: np.array([4*x[0]**3, 4*x[1]**3])


def method(df, X, tol=1e-5):
    B = np.eye(len(X))
    i = 0

    while norm(df(X)) > tol and i < 100:
        i += 1
        s = -linalg.solve(B, df(X))
        a = df(X)
        X = X + s
        if norm(X) < tol:
            break
        Y = df(X) - a
        B = B + np.outer(Y, Y) / (Y @ s) - (B @ np.outer(s, s) @ B) / (s.T @ B @ s)

    return np.round(X)

X = method(df, X)
print("Position of the minimum: " , X)
