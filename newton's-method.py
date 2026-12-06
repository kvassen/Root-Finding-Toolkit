import sympy as sp

x = sp.symbols("x")

expression = input("Enter a function f(x): ")

expression = sp.sympify(expression)
f = sp.lambdify(x, expression)
derivative = sp.diff(expression, x)
fprime = sp.lambdify(x, derivative)

xn = 0
for i in range(10000):
    xnplus1 = xn - (f(xn))/(fprime(xn))
    xn = xnplus1

print(xnplus1)