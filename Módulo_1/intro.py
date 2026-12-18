# --------- IMPRIMIR TEXTO ---------
print("Hola mundo !")
print('Hola mundo !')   # -> print('Hi Franco's friend') ERROR


# --------- VERSIÓN DE PYTHON ---------
# sys es un módulo incorporado de Python que permite acceder a información
# y funcionalidades con el intérprete (programa que lee y ejecuta código) de 
# Python y su entorno de ejecución.
import sys 
print(sys.version)


# --------- ERRORES ---------
# frint("Hello") # NameError: error de nombre

# print("Hello!) -> falta cerrar (")
# SyntaxError: error de sintaxis

import traceback # Módulo que muestra información detallada de errores.
try:
    frint("Hello")
except NameError:
    traceback.print_exc()


# --------- ¿Python detecta errores antes de ejecutar código? ---------
try:
    print("Hola")
    frint("Hi")
    print("Hello")
except NameError:
    traceback.print_exc()


# Notas:
# Python es un lenguaje interpretado ya que ejecuta el código mediante un intérprete.
# Muchos errores se detectan durante la ejecución.

