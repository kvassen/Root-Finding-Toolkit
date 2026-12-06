import sympy as sp

x = sp.symbols("x")

expression = input("Enter a function f(x): ")

expression = sp.sympify(expression)
f = sp.lambdify(x, expression)