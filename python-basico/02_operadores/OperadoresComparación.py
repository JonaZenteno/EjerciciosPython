# Podemos crear variables y compararlas usando operadores de comparación
a = 10
b = 30

# Igualdad
print(a == b)  # False
print(a == 10) # True

# Desigualdad
print(a!= b) # True
print(b!= 30) # False

# Mayor que
print(a>b) # False
print(b>a) # True

# Menor que
print(a<b) # True
print(b<a) # False

# Mayor o igual que
print(a>=10) # True
print(b>=50) # False

# Menor o igual que
print(a<=10) # True
print(b<=30) # True

# Podemos combinar comparaciones usando operadores lógicos
x = 50
y = 100
print(x < y and a < b) # True
print(x > y or a < b)  # True
print(not(x > y))       # True

# También podemos comparar cadenas de texto
str1 = "Hola"
str2 = "Mundo"
print(str1 == str2) # False
print(str1 != str2) # True

print(str1 < str2)  # True (porque "H" viene antes que "M" en el alfabeto)
print(str1 > str2)  # False

# Comparación de listas
list1 = [1, 2, 3]
list2 = [1, 2, 3]
print(list1 == list2) # True
print(list1 != list2) # False


