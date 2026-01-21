### Ejercicios propuestos

1.  **Módulo `math`:**
    *   Importa el módulo `math`.
    *   Pide al usuario un número y calcula su raíz cuadrada usando `math.sqrt()`.
    *   Calcula el valor de Pi usando `math.pi`.
2.  **Módulo `random`:**
    *   Importa el módulo `random`.
    *   Genera un número entero aleatorio entre 1 y 100.
    *   Crea una lista de nombres y usa `random.choice()` para seleccionar uno al azar.
3.  **Uso de `from` y `as`:**
    *   Importa solo la función `randint` del módulo `random` usando `from`. Llama a la función directamente sin el prefijo `random.`.
    *   Importa el módulo `datetime` con el alias `dt`. Usa `dt.datetime.now()` para obtener la fecha y hora actuales.
4.  **Módulo `datetime`:**
    *   Obtén la fecha y hora actuales.
    *   Imprime solo el año actual.
    *   Imprime la fecha en formato `dd-mm-yyyy`.
5.  **Creación de Módulos Propios:**
    *   Crea un archivo `mis_operaciones.py`.
    *   Dentro de él, define las funciones `sumar(a, b)` y `restar(a, b)`.
    *   Crea otro archivo `calculadora.py` en la misma carpeta.
    *   En `calculadora.py`, importa tu módulo `mis_operaciones` y usa las funciones para sumar y restar dos números.