import sympy as sp

x = sp.symbols("x")

expression = input("Enter a function f(x): ")

expression = sp.sympify(expression)
f = sp.lambdify(x, expression)

xnminus1 = 10
xn = 11

for i in range(10000):
    xnplus1 = xn - f(xn)*((xn-xnminus1)/(f(xn)-f(xnminus1)))
    xnminus1 = xn
    xn = xnplus1

print(round(xnplus1, 10))    
print(round(f(xnplus1), 10))