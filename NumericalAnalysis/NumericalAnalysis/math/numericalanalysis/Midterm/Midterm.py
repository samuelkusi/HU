# An exploration of Newton's method in the real and complex planes.

"""
    Write a python code that implements the following tasks.

    Consider the real polynomial f(x)=x4+2x3−x2−2x. For any initial point one passes to it, Newton's method will either converge to one of the four roots r1,r2,r3,r4 of f(x) or fail to converge. We say that a point x0 belongs to the basin of attraction of the root ri if Newton's method starting at x0 does converge to ri.
    Points where the algorithm does not converge are "rare" (the probability to get one of them by picking up randomly a real number is 0) and so we can disregard this case.

    The main question of is: how are the four basins (one for each root) located in the real plane?

    Answer this question numerically by doing the following:

    1. Fix an interval I=[xmin,xmax]. For instance, you can use at the beginning [−3,3].

    2. Subdivide I into N sub-intervals and, for each of the relative N+1 endpoints, use the Newton method to see to which root does the endpoint go to and paint that point of a different color depending on the root.
    Since it is difficult to see points, I actually suggest you to paint a whole vertical line, so that ultimately your picture will be a strip painted in four colors. You will need to set N to about 1000 to see continuously colored strips.

    3. After you are able to display the case above, play with xmin,xmax and find some interval of width 0.01 where there are points converging to all roots.

    This shows you why you should choose your initial point as close as possible to the root you look for: away enough from the root, there are such regions where a tiny change in the initial point can send you to any other root of the function!
    4. Finally, slightly modify the code above to make it work with complex numbers, namely you will use Newton's method on the complex polynomial f(z)=z4+2z3−z2−2z. This time you will select a region on the plane, initially the square −3≤x=Re(z)≤3, −3≤y=Im(z)≤3. By subdividing also the y-axis into N sub-intervals, you will get a lattice of points (xi,yj) in the square. For each of these points, determine to which root does it converge (the complex version has of course the very same roots as its real counterpart) and paint that point of the corresponding color.
"""


# Import necessary libraries
import matplotlib.pyplot as plt
import numpy as np

plt.clf()
xmin = -3
xmax = 3
N = 1000
delta_x = (xmax-xmin) / N
eps = 1e-6
roots = np.array([1, 0, -1, -2])

# Define functions to be used in the plot (f, fp and newton)
def f(x):
    return x**4 + 2*x**3 - x**2 - 2*x

def fp(x):
    return 4*x**3 + 6*x**2 - 2*x - 2

def newton(x0, eps):
    x = x0
    n = 0
    while True:
        x_new = x - f(x) / fp(x)
        n += 1
        if abs(x_new - x) < eps or n == 10:
            break
        x = x_new
    return x

# Plot the four basins of the function
for i in range(N+1):
    x0 = xmin + (i * delta_x)
    xn = x0

    x0 = newton(x0, eps)

    if abs(1-x0) < eps:
        plt.axvline(x = xn , color = 'r')
    if abs(0-x0) < eps:
        plt.axvline(x = xn , color = 'y')
    if abs(-1-x0) < eps:
        plt.axvline(x = xn , color = 'g')
    if abs(-2-x0) < eps:
        plt.axvline(x = xn , color = 'b')
plt.show()


# Region where points converge to all roots
plt.clf()
xmin = -1.57
xmax = -1.56
plt.xlim([xmin,xmax])
N = 1000
delta_x = (xmax-xmin) / N

for i in range(N+1):
    x0 = xmin + (i * delta_x)
    xn = x0

    x0 = newton(x0, eps)

    if abs(1-x0) < eps:
        plt.axvline(x = xn , color = 'r',)
    if abs(0-x0) < eps:
        plt.axvline(x = xn , color = 'y')
    if abs(-1-x0) < eps:
        plt.axvline(x = xn , color = 'g')
    if abs(-2-x0) < eps:
        plt.axvline(x = xn , color = 'b')
plt.show()


# Plot in the complex plane
plt.clf()
xmin = -3
xmax = 3
ymin = -3
ymax = 3
plt.xlim([xmin,xmax])
plt.ylim([ymin,ymax])
N = 250
delta_x = (xmax-xmin) / N
delta_y = (ymax-ymin) / N
eps = 1e-4

for i in range(N+1):
    for j in range(N+1):
        x0 = xmin + (i * delta_x)
        y0 = ymin + (j * delta_y)
        z0 = complex(x0, y0)

        z0 = newton(z0, eps)


        if abs(1-z0) < eps:
            plt.plot(x0, y0,'ro')
        if abs(0-z0) < eps:
            plt.plot(x0, y0, 'yo')
        if abs(-1-z0) < eps:
            plt.plot(x0, y0, 'go')
        if abs(-2-z0) < eps:
            plt.plot(x0, y0, 'bo')
plt.show()
