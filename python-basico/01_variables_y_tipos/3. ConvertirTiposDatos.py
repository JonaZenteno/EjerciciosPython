#Conversión de tipos de datos en Python

# Convertir un entero a flotante
entero = 10
flotante = float(entero)
print(f"Entero a flotante:{flotante}")
print(type(flotante), "\n")

# Convertir un flotante a entero
flotante = 3.14
entero = int(flotante)
print(f"Flotante a entero:{entero}")
print(type(entero), "\n")

# Convertir un entero a cadena de texto
entero = 42
cadena_texto = str(entero)
print(f"Entero a cadena de texto:{cadena_texto}")
print(type(cadena_texto), "\n")

# Convertir una cadena de texto a entero
cadena_texto = "123"
entero = int(cadena_texto)
print(f"Cadena de texto a entero:{entero}\n")
print(type(entero), "\n")

#Trabajaremos con fechas y horas y conversiones de tipos
from datetime import datetime

# Obtener la fecha y hora actual
fecha_hora_actual = datetime.now()
print(f"Fecha y hora actual: {fecha_hora_actual}\n")
print(type(fecha_hora_actual), "\n")

# Convertir la fecha y hora a cadena de texto
fecha_hora_str = fecha_hora_actual.strftime("%Y-%m-%d %H:%M:%S")
print(f"Fecha y hora a cadena de texto: {fecha_hora_str}\n")
print(type(fecha_hora_str), "\n")

# Convertir una cadena de texto a fecha y hora
fecha_hora_str = "2024-06-15 14:30:00"
fecha_hora_obj = datetime.strptime(fecha_hora_str, "%Y-%m-%d %H:%M:%S")
print(f"Cadena de texto a fecha y hora: {fecha_hora_obj}\n")
print(type(fecha_hora_obj), "\n")

# Convertir una lista a tupla
#La principal diferencia es que las tuplas son inmutables (No pueden ser modificadas) y las listas no. Esta inmutabilidad hace que se le pueda aplicar una función hash. Otro tema muy importante es que las tuplas son más eficientes que las listas.

lista = [1, 2, 3, 4, 5]
tupla = tuple(lista)
print(f"Lista a tupla: {tupla}\n")
print(type(tupla), "\n")

# Convertir una tupla a lista   
tupla = (6, 7, 8, 9, 10)
lista = list(tupla)
print(f"Tupla a lista: {lista}\n")
print(type(lista), "\n")

# Convertir un conjunto a lista
conjunto = {11, 12, 13, 14, 15}
lista = list(conjunto)
print(f"Conjunto a lista: {lista}\n")
print(type(lista), "\n")

# Convertir una lista a conjunto
lista = [1, 2, 3, 4, 5]
conjunto = set(lista)
print(f"Lista a conjunto: {conjunto}\n")
print(type(conjunto), "\n")

# Convertir un diccionario a lista de tuplas
diccionario = {'a': 1, 'b': 2, 'c': 3}
lista_tuplas = list(diccionario.items())
print(f"Diccionario a lista de tuplas: {lista_tuplas}\n")
print(type(lista_tuplas), "\n")

# Convertir una lista de tuplas a diccionario
lista_tuplas = [('x', 10), ('y', 20), ('z', 30)]
diccionario = dict(lista_tuplas)
print(f"Lista de tuplas a diccionario: {diccionario}\n")
print(type(diccionario), "\n")

# Convertir un número a binario, octal y hexadecimal
numero = 255
binario = bin(numero)
octal = oct(numero)
hexadecimal = hex(numero)
print
print(f"Número: {numero}")
print(f"Binario: {binario}")
print(f"Octal: {octal}")
print(f"Hexadecimal: {hexadecimal}\n")  

print(type(binario), type(octal), type(hexadecimal), "\n")

# Convertir de binario, octal y hexadecimal a entero
binario = "11111111"
octal = "377"
hexadecimal = "ff"
entero_desde_binario = int(binario, 2)
entero_desde_octal = int(octal, 8)
entero_desde_hexadecimal = int(hexadecimal, 16)
print(f"Binario a entero: {entero_desde_binario}")
print(f"Octal a entero: {entero_desde_octal}")
print(f"Hexadecimal a entero: {entero_desde_hexadecimal}\n")
print(type(entero_desde_binario), type(entero_desde_octal), type(entero_desde_hexadecimal), "\n")

# Convertir un valor booleano a entero y viceversa
booleano = True
entero_desde_booleano = int(booleano)
booleano_desde_entero = bool(entero_desde_booleano)
print(f"Booleano a entero: {entero_desde_booleano}")
print(f"Entero a booleano: {booleano_desde_entero}\n")
print(type(entero_desde_booleano), type(booleano_desde_entero), "\n") 

# Convertir una cadena de texto a lista de caracteres
cadena_texto = "Hola"
lista_caracteres = list(cadena_texto)
print(f"Cadena de texto a lista de caracteres: {lista_caracteres}\n")
print(type(lista_caracteres), "\n")

# Convertir una lista de caracteres a cadena de texto
lista_caracteres = ['H', 'o', 'l', 'a']
cadena_texto = ''.join(lista_caracteres)
print(f"Lista de caracteres a cadena de texto: {cadena_texto}\n")
print(type(cadena_texto), "\n")     

# Convertir un número a cadena de texto con formato específico
numero = 3.14159
cadena_con_formato = "{:.2f}".format(numero)
print(f"Número a cadena con formato: {cadena_con_formato}\n")
print(type(cadena_con_formato), "\n")

#Trabajaremos con fechas y horas y conversiones de tipos
from datetime import datetime  

# Obtener la fecha y hora actual
fecha_hora_actual = datetime.now()
print(f"Fecha y hora actual: {fecha_hora_actual}\n")
print(type(fecha_hora_actual), "\n")   

# Convertir la fecha y hora a cadena de texto
fecha_hora_str = fecha_hora_actual.strftime("%Y-%m-%d %H:%M:%S")
print(f"Fecha y hora a cadena de texto: {fecha_hora_str}\n")
print(type(fecha_hora_str), "\n")

# Convertir una cadena de texto a fecha y hora
fecha_hora_str = "2024-06-15 14:30:00"
fecha_hora_obj = datetime.strptime(fecha_hora_str, "%Y-%m-%d %H:%M:%S")
print(f"Cadena de texto a fecha y hora: {fecha_hora_obj}\n")
print(type(fecha_hora_obj), "\n")

# Obtener la fecha y hora actual
fecha_hora_actual = datetime.now()  
print(f"Fecha y hora actual: {fecha_hora_actual}\n")    
print(type(fecha_hora_actual), "\n")    
