# Variables para un producto

producto = "Camisa"
precio = 29.99
cantidad = 3
total = precio * cantidad

# Formateo de cadenas usando f-strings
print(f"Producto: {producto}")
print(f"Precio: ${precio:.2f}")
print(f"Cantidad: {cantidad}")
print(f"Total: ${total:.2f}\n")

# Formateo de cadenas usando el método format()
print("Producto: {}".format(producto))
print("Precio: ${:.2f}".format(precio))
print("Cantidad: {}".format(cantidad))
print("Total: ${:.2f}\n".format(total))

# Formateo de cadenas usando el operador %
print("Producto: %s" % producto)
print("Precio: $%.2f" % precio)
print("Cantidad: %d" % cantidad)
print("Total: $%.2fn" % total)

# Formateo avanzado con alineación y relleno
print(f"|{'Producto':^10}|{'Precio':^10}|{'Cantidad':^10}|{'Total':^10}|")
print(f"|{producto:<10}|${precio:>9.2f}|{cantidad:^10}|${total:>9.2f}|")
print("|" + "-"*10 + "|" + "-"*10 + "|" + "-"*10 + "|" + "-"*10 + "|")  
print(f"|{'Fin de la tabla':^40}|\n")

# Formateo con números grandes y separadores de miles
numero_grande = 1234567890
print(f"Número grande: {numero_grande:,}")
print("Número grande: {:,}".format(numero_grande))
print("Número grande: %d\n" % numero_grande)  # Sin separadores de miles

# Formateo de porcentajes
porcentaje = 0.8567
print(f"Porcentaje: {porcentaje:.2%}")
print("Porcentaje: {:.2%}".format(porcentaje))
print("Porcentaje: %.2f%%\n" % (porcentaje * 100))

# Formateo de fechas y horas
from datetime import datetime
fecha = datetime.now()
print(f"Fecha y hora actual: {fecha:%Y-%m-%d %H:%M:%S}")
print("Fecha y hora actual: {}".format(fecha.strftime("%Y-%m-%d %H:%M:%S")))
print("Fecha y hora actual: %s" % fecha.strftime("%Y-%m-%d %H:%M:%S \n"))

# Formateo con precisión en números flotantes
numero_flotante = 3.141592653589793
print(f"Número flotante: {numero_flotante:.3f}")
print("Número flotante: {:.3f}".format(numero_flotante))
print("Número flotante: %.3f\n" % numero_flotante)

# Formateo con notación científica
numero_cientifico = 123456789.0
print(f"Número científico: {numero_cientifico:.2e}")
print("Número científico: {:.2e}".format(numero_cientifico))
print("Número científico: %.2e\n" % numero_cientifico)

# Formateo con diferentes bases numéricas
numero = 255
print(f"Número decimal: {numero}")
print(f"Número octal: {oct(numero)}")
print(f"Número hexadecimal: {hex(numero)}")
print(f"Número binario: {bin(numero)}")
print("Número decimal: %d" % numero)
print("Número octal: %o" % numero)
print("Número hexadecimal: %x" % numero)
#print("Número binario: %b" % numero)
print("Número decimal: {}".format(numero))
print("Número octal: {}".format(oct(numero)))
print("Número hexadecimal: {}".format(hex(numero)))
print("Número binario: {}\n".format(bin(numero)))

# Formateo con cadenas multilínea
nombre = "Carlos"
mensaje = f"""Hola {nombre},
Este es un mensaje
multilínea.
"""
print(mensaje)

