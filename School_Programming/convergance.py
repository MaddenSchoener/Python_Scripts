import sympy as sp

# Define symbols
x = sp.symbols('x')

# Define the integrand
integrand = sp.exp(-1/x) / x**2

# Attempt symbolic integration
symbolic_result = sp.integrate(integrand, (x, 7, sp.oo))

# Display the result
print(f"The symbolic result of the integral is: {symbolic_result}")