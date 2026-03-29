# Import necessary libraries
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import norm

plt.clf()
xmin = -3
xmax =  3
ymin = -3
ymax =  3
plt.xlim([xmin,xmax])
plt.ylim([ymin,ymax])

X = np.array([2, -2])

### Function (cubic), minimum at (2, -2)
f  = lambda x: x[0]**3 - x[1]**3 + 6*x[0]*x[1]
df = lambda x: np.array([3*x[0]**2 + 6*x[1], -3*x[1]**2 + 6*x[0]])

N = 100
delta_x = (xmax-xmin) / N
delta_y = (ymax-ymin) / N

tol = np.array([1e-4, 1e-4])

for i in range(N+1):
    for j in range(N+1):
        x0 = xmin + (i * delta_x)
        y0 = ymin + (j * delta_y)

        z0 = np.array([x0, y0])

        k=0

        while norm(df(z0)) > norm(tol) and k < 18:
            k += 1
            a = 0.01
            z0 = z0 - a*df(z0)

        if norm(X-z0) < 0.10:
            plt.plot(x0, y0,'bo')
plt.show()
