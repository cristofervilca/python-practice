# ==========================================
# MODULO 1 - FUNDAMENTOS DE PYTHON
# TEMA: EXPRESIONES Y VARIABLES
# ==========================================


# 1. OPERADORES ARITMETICOS
# ------------------------------------------

print(40 + 20)      # Suma: 60
print(30 - 50)      # Resta: -20
print(6 * 5)        # Multiplicacion: 30
print(20 / 4)       # Division: 5.0
print(20 // 3)      # Division entera: 6

# Operadores adicionales
print(20 % 3)       # Modulo (residuo): 2
print(2 ** 3)       # Potencia: 8


# 2. PRECEDENCIA DE OPERADORES
# ------------------------------------------
# Python respeta la jerarquia matematica.

print(10 + 3 * 5)      # 25
print((10 + 3) * 5)    # 65

# Los parentesis permiten cambiar
# el orden de las operaciones.


# 3. VARIABLES
# ------------------------------------------
# Permiten asociar un nombre a un valor
# para utilizarlo posteriormente.

x = 20 + 30
print(x)              # 50

y = x / 10
print(y)              # 5.0

# Podemos utilizar variables en expresiones.

z = x + y
print(z)              # 55.0


# 4. REASIGNACION DE VARIABLES
# ------------------------------------------
# Una variable puede recibir un nuevo valor.

numero = 100
print(numero)         # 100

numero = 200
print(numero)         # 200

# Utilizar el valor anterior para calcular
# el nuevo valor.

numero = numero + 50
print(numero)         # 250

numero = numero / 10
print(numero)         # 25.0


# 5. TIPADO DINAMICO
# ------------------------------------------
# Una variable puede asociarse a objetos
# de diferentes tipos durante la ejecucion.

dato = 10
print(type(dato))     # int

dato = "Python"
print(type(dato))     # str


# 6. NOMBRES DESCRIPTIVOS
# ------------------------------------------
# Utilizar nombres que expliquen que
# representa cada variable.

precio_producto = 50
cantidad_productos = 3

precio_total = precio_producto * cantidad_productos

print(precio_total)   # 150

