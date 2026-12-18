# -------------- PRACTICAS --------------
# PRACTICA 01 - TIPOS DE DATOS

# Ejercicio 1:
# Convertir "2048" a entero.


# Ejercicio 2:
# Convertir "98.75" a flotante.


# Ejercicio 3:
# Almacenar un numero telefonico ficticio como texto.


# Ejercicio 4:
# Identificar el tipo de dato de 9 / 3.


# Ejercicio 5:
# Identificar el tipo de dato de 9 // 3.


# Ejercicio 6:
# Predecir el resultado de int(8.99).


# Ejercicio 7:
# Predecir el resultado de bool(0).


# EJC1
print(type("2048"))
print(type(int("2048")))

# EJC2
print(type("98.75"))
print(type(float("98.75")))

# EJC3
numero_telefonico = "946523875"
print(type(numero_telefonico))

# EJC4
print(type(9/3))
print(9/3)

# EJC5
print(type(9//3))
print(9//3)

# EJC6
print(int(8.99)) #8

# EJC7
print(bool(0)) #false

# --------------------------------------------------------------

# PRACTICA 02 - TIPOS DE DATOS

# Ejercicio 1
print(bool(-5)) # Solo falso si es 0, verdadero el resto (sea + o -)

# Ejercicio 2
print(bool("False")) # True porque al ser String no evalua valor, sino cantidad de caracteres = 5.

# Ejercicio 3
print(bool("")) # False porque tiene 0 caracteres.

# Ejercicio 4
print(int(-8.99))

# Ejercicio 5
print(type(10 // 3.0))

# Ejercicio 6
print(int(float("15.8")))

# Ejercicio 7
print("10" + "20")

# Ejercicio 8
print(int("10") + int("20"))