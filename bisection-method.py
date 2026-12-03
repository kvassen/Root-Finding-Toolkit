import sympy as sp

x = sp.symbols("x")

expression = input("Enter a function f(x): ")

expression = sp.sympify(expression)
f = sp.lambdify(x, expression)

a = -100
b = 100
c = (a+b)/2

while f(c) != 0:
    if f(c) > 0:
        b = c
    elif f(c) < 0:
        a = c
    c = (a+b)/2   

print(f"The root is at x = {c}")