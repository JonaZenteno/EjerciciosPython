### Ejercicios propuestos

1.  **Provocar Errores:**
    *   Escribe un código que provoque un `TypeError` (ej: sumar un número y un texto).
    *   Escribe un código que provoque un `ValueError` (ej: `int("texto")`).
    *   Escribe un código que provoque un `IndexError` (ej: acceder a un índice inexistente en una lista).
2.  **`try-except` Básico:**
    *   Escribe un programa que pida al usuario un número.
    *   Usa un bloque `try-except` para capturar el `ValueError` si el usuario introduce texto en lugar de un número. Muestra un mensaje amigable como "Error: Debes introducir un número válido."
3.  **Múltiples `except`:**
    *   Crea una lista de números. Pide al usuario un índice y un divisor.
    *   Intenta dividir el número en ese índice por el divisor.
    *   Usa un bloque `try` con `except IndexError` para el caso de un índice inválido y `except ZeroDivisionError` para el caso de una división por cero.
4.  **`else` y `finally`:**
    *   Modifica el ejercicio 2.
    *   Usa el bloque `else` para imprimir el resultado de una operación con el número solo si no hubo errores.
    *   Usa el bloque `finally` para imprimir siempre el mensaje "El programa ha finalizado su ejecución".
5.  **Manejo en Funciones:**
    *   Crea una función `dividir(a, b)` que use `try-except` para manejar la división por cero.
    *   Si `b` es cero, la función debe retornar `None` o un mensaje de error. Si no, debe retornar el resultado.
    *   Llama a la función con casos que funcionen y con el caso de división por cero.