# Evaluaremos operadores sin parentesis para observar la precedencia de operadores en Python.

a = 10
b = 5
c = 2  

resultado = a + b * c - a / c ** b
print(resultado)

# Desglose de la operación según la precedencia de operadores:

# 1. Exponentiation (**)
# 2. Multiplication (*)
# 3. Division (/)
# 4. Addition (+)
# 5. Subtraction (-)    


