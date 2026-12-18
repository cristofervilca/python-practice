# ==========================================
# MODULO 1 - FUNDAMENTOS DE PYTHON
# TEMA: TIPOS DE DATOS
# ==========================================

# 1. TIPOS DE DATOS BASICOS
# ------------------------------------------

print(11)               # Entero (int)
print(2.14)             # Flotante (float)
print("Hola, Python")   # Cadena (str)
print(True)             # Booleano (bool)


# 2. FUNCION TYPE()
# ------------------------------------------
# Permite conocer el tipo de dato de un objeto.

print(type(12))         # int
print(type(2.14))       # float
print(type("Hola"))     # str
print(type(True))       # bool

# Aunque representan el mismo valor numerico,
# tienen diferentes tipos de datos.

print(type(12))         # int
print(type(12.0))       # float


# 3. NUMEROS ENTEROS (INT)
# ------------------------------------------
# Numeros sin parte decimal.
# Pueden ser positivos, negativos o cero.

print(type(-1))
print(type(4))
print(type(0))


# 4. NUMEROS FLOTANTES (FLOAT)
# ------------------------------------------
# Representan numeros reales con precision limitada.

print(type(1.0))
print(type(0.5))
print(type(0.56))

# Consultar informacion sobre los flotantes
# en nuestro entorno de Python.

import sys

print(sys.float_info)


# 5. CONVERSION DE TIPOS (TYPECASTING)
# ------------------------------------------
# Consiste en transformar un tipo de dato en otro.

# Entero a flotante
print(float(2))         # 2.0

# Flotante a entero
print(int(1.9))         # 1
print(int(-1.9))        # -1

# IMPORTANTE: int() elimina la parte decimal
# hacia cero. No redondea el numero.


# Cadena a entero
print(int("100"))       # 100

# Cadena a flotante
print(float("1.2"))     # 1.2

# Entero a cadena
print(str(100))         # "100"

# Flotante a cadena
print(str(1.2))         # "1.2"

# Una cadena debe tener un formato numerico
# valido para convertirse a un numero.

# int("Hola")           # ValueError
# int("1.2")            # ValueError


# 6. BOOLEANOS (BOOL)
# ------------------------------------------
# Representan valores logicos:
# True  = Verdadero
# False = Falso

print(True)
print(False)

print(type(True))       # bool
print(type(False))      # bool

# Conversion de booleanos a enteros
print(int(True))        # 1
print(int(False))       # 0

# Conversion de enteros a booleanos
print(bool(1))          # True
print(bool(0))          # False

# Conversion de booleanos a flotantes
print(float(True))      # 1.0
print(float(False))     # 0.0


# 7. TIPOS DE DATOS EN OPERACIONES
# ------------------------------------------

# Division normal
print(6 / 2)            # 3.0
print(type(6 / 2))      # float

# Division entera
print(6 // 2)           # 3
print(type(6 // 2))     # int

# Comparacion de cadenas
print("hola" == "mundo")        # False
print(type("hola" == "mundo"))  # bool


# TRUTHINESS (Evaluacion booleana)
# ------------------------------------------
# En valores numericos:
# Cero -> False
# Distinto de cero -> True
#
# En cadenas de texto:
# Cadena vacia -> False
# Cadena no vacia -> True
#
# bool() no interpreta el significado del texto.

print(bool("False"))  # True
print(bool("0"))      # True
print(bool(" "))      # True
print(bool(""))       # False