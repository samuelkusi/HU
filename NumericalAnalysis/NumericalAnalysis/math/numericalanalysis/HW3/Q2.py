eps = 1e-5
a = 0
b = 2
f = lambda x: 2*x**4 - x**2 - 2
for i in range(25):
    if f(a) * f((a + b) / 2) < 0:
        b = (a + b) / 2
    else:
        a = (a + b) / 2
    # Uncomment the line below to see the updated interval at each iteration
    # print("%.10f, %.10f" % (a, b))
    if abs(b - a) < eps:
        print((a + b) / 2)
        print(i + 1)
        break
