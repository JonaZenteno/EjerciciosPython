# Operaciones de Asignación

# Asignación simple
x = 10
print(f"Valor inicial de x: {x}")

# Asignación con suma
x += 5  # Equivalente a x = x + 5
print(f"Después de x += 5: {x}")

# Asignación con resta
x -= 3  # Equivalente a x = x - 3
print(f"Después de x -= 3: {x}")    

# Asignación con multiplicación
x *= 2  # Equivalente a x = x * 2
print(f"Después de x *= 2: {x}")

# Asignación con división
x /= 4  # Equivalente a x = x / 4
print(f"Después de x /= 4: {x}")

# Asignación con módulo
x %= 3  # Equivalente a x = x % 3
print(f"Después de x %= 3: {x}")

# Asignación con potencia
x **= 2  # Equivalente a x = x ** 2
print(f"Después de x **= 2: {x}")

# Asignación con división entera
x //= 2  # Equivalente a x = x // 2
print(f"Después de x //= 2: {x}")

# Ejemplo práctico: Calcular el área de un rectángulo y actualizar su valor usando operadores de asignación
longitud = 8
ancho = 5
area = longitud * ancho
print(f"El área del rectángulo es: {area}")
area *= 2  # Duplicar el área
print(f"Después de duplicar, el área del rectángulo es: {area}")
area /= 3  # Dividir por 3 
print(f"Después de dividir por 3, el área del rectángulo es: {area}")

area += 10  # Añadir 10 al área
print(f"Después de añadir 10, el área del rectángulo es: {area}")

# Restar 5 del área
area -= 5
print(f"Después de restar 5, el área del rectángulo es: {area}")

# Elevar el área al cuadrado
area **= 2
print(f"Después de elevar al cuadrado, el área del rectángulo es: {area}")

# Calcular el perímetro del rectángulo y actualizar su valor usando operadores de asignación
perimetro = 2 * (longitud + ancho)
print(f"El perímetro del rectángulo es: {perimetro}")
perimetro += 10  # Añadir 10 al perímetro
print(f"Después de añadir 10, el perímetro del rectángulo es: {perimetro}")
perimetro -= 5  # Restar 5 al perímetro
print(f"Después de restar 5, el perímetro del rectángulo es: {perimetro}")
perimetro *= 2  # Duplicar el perímetro
print(f"Después de duplicar, el perímetro del rectángulo es: {perimetro}")
perimetro //= 3  # División entera del perímetro por 3
print(f"Después de la división entera por 3, el perímetro del rectángulo es: {perimetro}")

# Finalización
print("Operaciones de asignación completadas.") 


