
# ==================================================
# MÓDULO 2 - PRÁCTICA DE TUPLAS
# ==================================================

# EJERCICIO 1 - Creación e indexación
# Crea una tupla con los siguientes elementos:
# "Python", 18, 9.5, True.
# Imprime su tipo, longitud, primer y último elemento.
# Crea otra tupla que contenga únicamente el número 50.
tupla1 = ("Python", 18, 9.5, True)
tupla2 = (50,)

# RESULTADOS
# print(type(tupla1))
# print(len(tupla1))
# print(tupla1[0])
# print(tupla1[-1])
# print(type(tupla2))

# EJERCICIO 2 - Slicing

numeros = (10, 20, 30, 40, 50, 60)

# Extrae los primeros tres elementos.
# Extrae los últimos dos elementos.
# Extrae los elementos ubicados en los índices 1, 3 y 5.
# Invierte la tupla.

# RESULTADOS
# print(numeros[:3])
# print(numeros[-2:])
# print(numeros[1:6:2])
# print(numeros[::-1])


# EJERCICIO 3 - Concatenación e inmutabilidad

a = (10, 20, 30)
b = a

# Agrega el número 40 a a mediante concatenación.
# Concatena también los números 50 y 60.
# Imprime a y b.
# Explica por qué b conserva sus valores originales.

# RESULTADOS
a = a + (40,)
a = a + (50, 60)
# print(a)
# print(b)
# Al concatenar nuevos elementos a la tupla a, se crea un nuevo 
# objeto independiente, debido a la inmutabilidad de las tuplas.

# EJERCICIO 4 - Ordenación y métodos

notas = (18, 12, 20, 15, 18, 10)

# Ordena los elementos utilizando sorted().
# Comprueba el tipo del resultado.
# Convierte el resultado nuevamente a una tupla.
# Cuenta cuántas veces aparece el número 18.
# Obtén el índice del número 20 en la tupla original.

# RESULTADOS
# notas_ordenadas = sorted(notas)
# print(notas_ordenadas)
# print(type(notas_ordenadas))

# notas_tupla = tuple(notas_ordenadas)
# print(notas_tupla)
# print(notas_tupla.count(18))
# print(notas.index(20))

# EJERCICIO 5 - Anidamiento

datos = ("Python", (18, 15, 20), ("SQL", "Excel"))

# Extrae el número 15.
# Extrae la palabra Excel.
# Extrae la letra Q de SQL.
# Calcula el promedio de las tres notas.
# Muestra el promedio con tres decimales.

# RESULTADOS
print(datos[1][1])
print(datos[2][1])
print(datos[2][0][1])

notas = datos[1]
promedio = sum(notas) / len(notas)
print(round(promedio,3))
