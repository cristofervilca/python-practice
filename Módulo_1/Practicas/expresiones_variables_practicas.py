# # PRACTICA 01 - EXPRESIONES Y VARIABLES

# # EJERCICIO 1
# # Sumar 45 y 25, y restar 30 al resultado.
# x = (45 + 25) - 30
# print(x)

# # EJERCICIO 2
# # Restar 15 de 75 y dividir el resultado entre 5.
# y = (75 - 15) / 5
# print(y)

# # EJERCICIO 3
# # Predecir y comprobar ambos resultados:
# # 8 + 4 * 3  -> #20
# # (8 + 4) * 3  -> #36
# print(8 + 4 * 3)
# print((8 + 4) * 3)

# # EJERCICIO 4
# # Crear una variable con valor 50.
# # Incrementar su valor en 20.
# # Multiplicar su nuevo valor por 2.
# valor1 = 50
# valor1 = (valor1 + 20) * 2
# print(valor1)

# # EJERCICIO 5
# # Calcular el promedio de tres notas:
# # 18, 15 y 17.
# prom = (18 + 15 + 17) / 3
# print(prom)

# # EJERCICIO 6
# # Convertir 185 minutos a horas completas
# # y minutos restantes.
# #minutos = 185
# #horas = minutos // 60
# minutos_restantes = minutos % 60
# print("Horas: ", horas)
# print("Minutos restantes: ", minutos_restantes)


# # EJERCICIO 7
# # Un producto cuesta 120 soles.
# # Tiene un descuento del 15%.
# # Calcular el descuento y el precio final.
# producto_precio = 120
# descuento_producto = producto_precio * 0.15
# precio_final = producto_precio - descuento_producto
# print("S/", precio_final)

# # EJERCICIO 8
# # Predecir el valor y tipo de dato de z:
# x = 10
# y = x / 2
# z = x + y

# print(type(z))
# print(z)


# --------------------------------------------------------------


# PRACTICA 02 - EXPRESIONES Y VARIABLES

# EJERCICIO 1
# Predecir el resultado antes de ejecutar.
print(5 + 2 ** 3 * 2) #21

# EJERCICIO 2
# Predecir el valor final de x.
x = 10
x += 5
x *= 2
x -= 8
print(x) #22

# EJERCICIO 3
# Convertir 10000 segundos a horas completas,
# minutos restantes y segundos restantes.
horas = 10000 // (60 * 60)
minutos = (10000 % 3600) // 60
segundos = 10000 % 60
print("Horas: ", horas)
print("Minutos: ", minutos)
print("Segundos: ", segundos)

# EJERCICIO 4
# Un producto cuesta 250 soles.
# Aplicar un descuento del 20%.
# Luego aplicar un IGV del 18% al precio descontado.
# Mostrar el precio final.
producto = 250
desc = producto * 0.2
igv = (producto - desc) * 0.18
precio_final = (producto - desc) + igv
print(precio_final)

# EJERCICIO 5
# Intercambiar los valores de estas variables.
a = 10
b = 20
# Resultado esperado:
# a = 20
# b = 10

# Solución alterna: a, b = b, a

temp = a
a = b
b = temp
print(a, b)