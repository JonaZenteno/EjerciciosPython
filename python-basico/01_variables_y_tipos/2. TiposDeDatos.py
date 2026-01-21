#Declarar una variable para cada tipo de dato
cadena_texto = "Hola, soy una cadena de texto"
numero_entero = 42
numero_flotante = 3.14
valor_booleano = True
lista = [1, 2, 3, 4, 5]
tupla = (10, 20, 30)
conjunto = {1, 2, 3, 4, 5}
diccionario = {"nombre": "Jonathan", "edad": 38}

#verificar el tipo de dato de cada variable usando la funcion type()

print(f"El tipo de dato de cadena_texto es: {type(cadena_texto)}")
print(f"El tipo de dato de numero_entero es: {type(numero_entero)}")
print(f"El tipo de dato de numero_flotante es: {type(numero_flotante)}")
print(f"El tipo de dato de valor_booleano es: {type(valor_booleano)}")
print(f"El tipo de dato de lista es: {type(lista)}")
print(f"El tipo de dato de tupla es: {type(tupla)}")
print(f"El tipo de dato de conjunto es: {type(conjunto)}")  
print(f"El tipo de dato de diccionario es: {type(diccionario)}\n")    

# También podemos usar la funcion isinstance() para verificar si una variable es de un tipo de dato especifico
print(f"¿cadena_texto es una cadena de texto? {isinstance(cadena_texto, str)}")
print(f"¿número entero es un entero? {isinstance(numero_entero, int)}")


