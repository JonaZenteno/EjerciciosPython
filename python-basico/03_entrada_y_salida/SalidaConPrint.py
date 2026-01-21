# Uso del parametro 'end' en la función print()
print("hola", end=" ")
print("mundo!")  # Salida: hola mundo!


# Uso del parametro 'sep' en la función print()
print("Python", "es", "genial", sep="-") 
# Salida: Python-es-genial

# Combinando 'end' y 'sep'
print("A", "B", "C", sep="|", end=" <-> ")
print("D", "E", "F", sep="|")
# Salida: A|B|C <-> D|E|F

# Uso de print() para imprimir en múltiples líneas
print("Línea 1\nLínea 2\nLínea 3")
# Salida:
# Línea 1
# Línea 2
# Línea 3

# Uso de print() con formato avanzado
nombre = "Ana"
edad = 28
print(f"Hola, mi nombre es {nombre} y tengo {edad} años.")
# Salida: Hola, mi nombre es Ana y tengo 28 años.

# Uso de print() para imprimir listas
lista = [1, 2, 3, 4, 5]
print(lista)
# Salida: [1, 2, 3, 4, 5]

# Uso de print() para imprimir diccionarios
diccionario = {"nombre": "Juan", "edad": 30}
print(diccionario)
# Salida: {'nombre': 'Juan', 'edad': 30}

# Uso de print() con argumentos múltiples
print("El valor de pi es aproximadamente", 3.14159)
# Salida: El valor de pi es aproximadamente 3.14159

# Uso de print() para depuración
variable = 42
print("El valor de la variable es:", variable)
# Salida: El valor de la variable es: 42

# Uso de print() para imprimir sin salto de línea
for i in range(5):
    print(i, end=" ")
# Salida: 0 1 2 3 4 




