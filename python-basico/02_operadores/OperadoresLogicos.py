# Declararemos 3 variables booleanas

permiso_cencedido = True
es_mayor_de_edad = False
pago_realizado = True

# Operador AND (y)
# Devuelve True si ambas condiciones son True
acceso_permitido = permiso_cencedido and es_mayor_de_edad
print("Acceso permitido (AND):", acceso_permitido) 

# Operador OR (o)
# Devuelve True si al menos una de las condiciones es True
pago_aprobado = permiso_cencedido or pago_realizado
print("Pago aprobado (OR):", pago_aprobado)

# Operador NOT (no)
# Invierte el valor de la condición
pago_rechazado = not pago_aprobado
print("Pago rechazado (NOT):", pago_rechazado)

# Combinación de operadores lógicos
acceso_final = (permiso_cencedido and es_mayor_de_edad) or pago_realizado
print("Acceso final:", acceso_final)

# Evaluación de una condición compleja
condicion_compleja = not (permiso_cencedido and (es_mayor_de_edad or pago_realizado))
print("Condición compleja:", condicion_compleja)

