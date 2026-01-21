#Reglas de nombrado de variables en Python
#1. Deben comenzar con una letra (a-z, A-Z) o un guion bajo (_).
#2. El resto del nombre puede contener letras, números (0-9) o guiones bajos.
#3. No pueden contener espacios en blanco. 
#4. Son sensibles a mayúsculas y minúsculas.
#5. No pueden ser palabras reservadas del lenguaje Python (como if, else, while, for, def, etc.).
#6. Deben ser descriptivos y claros para facilitar la comprensión del código.

#Ejemplos de nombres de variables válidos


mi_variable = 10
_variable2 = 20
variable_3 = 30
VariableNombreLargo = 40
print(mi_variable, _variable2, variable_3, VariableNombreLargo)
#Ejemplos de nombres de variables inválidos
#1variable = 10          # Comienza con un número
#mi variable = 20       # Contiene un espacio en blanco
#mi-variable = 30       # Contiene un guion medio (-)
#for = 40               # Es una palabra reservada
#mi-variable-nombre-largo = 50  # Contiene guiones medios (-)
#Estos ejemplos comentados generarán errores si se descomentan.

