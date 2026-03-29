eps = 1e-12
x0 = 1.5

f = lambda x: x**5 - 8*x**4 + 25.6*x**3 - 40.96*x**2 + 32.768*x - 10.48576

fp = lambda x: 5*x**4 - 32*x**3 + 76.8*x**2 - 81.92*x + 32.768

x = 0
for i in range(20):
    x = x0
    x0 = x0 - f(x0)/fp(x0)

print(x0)
print("Absolute Error", abs(x0-x))
