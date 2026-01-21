#Declaracion de variables
nombre = "Jonathan"
edad = 38
ciudad = "Madrid"
estatura = 1.75

print("Mi nombre es", nombre)
print("Tengo", edad, "años")
print("Soy de la ciudad de", ciudad)
print("Mido", estatura, "metros \n")

#Tambien podemos usar f-strings para imprimir variables de manera mas sencilla  
print(f"Mi nombre es {nombre}")
print(f"Tengo {edad} años")
print(f"Soy de la ciudad de {ciudad}")
print(f"Mido {estatura} metros \n")

#con f-strings podemos hacer operaciones dentro de las llaves
print(f"en dos años mas tendré {edad + 2} años\n")

#consejos para declarar variables
#1. Usa nombres descriptivos para las variables
edad_usuario = 38
estatura_usuario = 1.75

#2. Usa letras minusculas y guiones bajos para separar palabras en nombres de variables
nombre_usuario = "Jonathan"
ciudad_usuario = "Madrid\n"


#3. Evita usar palabras reservadas como nombres de variables
import keyword
print("Palabras reservadas en Python:", keyword.kwlist, "\n")

# False = "Esto no es recomendable"  


#4. Declara variables al inicio del programa o de una funcion
pi = 3.1416
print(f"El valor de pi es aproximadamente {pi}\n")

#5. Usa comentarios para explicar el proposito de las variables si es necesario
# radio_circulo = 5  # Radio del circulo en unidades

#6. No uses caracteres especiales ni espacios en los nombres de las variables


#7. Usa variables constantes (en mayusculas) para valores que no cambian durante la ejecucion del programa
PI=3.1416
print(f"El valor de pi es aproximadamente {PI}\n")
