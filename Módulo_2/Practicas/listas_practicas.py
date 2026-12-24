# ==================================================
# MÓDULO 2 - PRÁCTICA DE LISTAS
# ==================================================

# EJERCICIO 1 - Creación, indexación y slicing

lista = [1, "hello", [1, 2, 3], True]

# Imprime el tipo y longitud de la lista.
# Obtén el elemento ubicado en el índice 1.
# Extrae los elementos de los índices 1, 2 y 3
# utilizando slicing.
# Extrae el número 2 de la lista anidada.

# RESULTADOS
# print(type(lista))
# print(len(lista))
# print(lista[1])
# print(lista[1:4])
# print(lista[2][1])


# EJERCICIO 2 - Agregación de elementos

a = [10, 20, 30]
b = [40, 50]

# Concatena a y b en una nueva lista llamada c.
# Agrega [60, 70] a c utilizando append().
# Agrega [80, 90] a c utilizando extend().
# Imprime c y su longitud.
# Explica la diferencia entre append() y extend().

# RESULTADOS
# c = a + b
# c.append([60, 70])
# c.extend([80, 90])

# print(c)
# print(len(c))

# append() agrega un único elemento completo a la lista,
# mientras que extend() agrega individualmente los
# elementos de un iterable.
# Ambos métodos modifican la lista original.


# EJERCICIO 3 - Mutabilidad y métodos

lenguajes = ["Python", "Java", "SQL", "Excel"]

# Reemplaza Java por JavaScript.
# Inserta C++ en el índice 1.
# Elimina Excel utilizando remove().
# Elimina el último elemento utilizando pop().
# Ordena alfabéticamente la lista.
# Imprime el resultado final.

# RESULTADOS
# lenguajes[1] = "JavaScript"
# lenguajes.insert(1, "C++")
# lenguajes.remove("Excel")
# lenguajes.pop()
# lenguajes.sort()

# print(lenguajes)


# EJERCICIO 4 - Aliasing y clonación

a = [10, 20, 30]
b = a
c = a[:]

# Agrega el número 40 a a.
# Reemplaza el primer elemento de b por 100.
# Imprime a, b y c.
# Compara a con b utilizando is.
# Compara a con c utilizando is.
# Explica las diferencias entre b y c.

# RESULTADOS
# a.append(40)
# b[0] = 100

# print(a)
# print(b)
# print(c)

# print(a is b)
# print(a is c)

# b referencia el mismo objeto que a, por lo que
# las modificaciones realizadas en cualquiera de las
# dos variables se reflejan en ambas (aliasing).

# c es una copia superficial de la lista original.
# En este caso, conserva sus valores originales porque
# referencia una lista diferente (clonación).


# EJERCICIO 5 - Caso práctico: Shopping List

# Crea una lista vacía llamada shopping_list.
# Agrega los siguientes productos:
# "Watch", "Laptop", "Shoes", "Pen", "Clothes".
# Agrega "Football" al final.
# Imprime el primer y último producto.
# Extrae Laptop y Shoes utilizando slicing.
# Reemplaza Pen por Notebook.
# Elimina Clothes.
# Imprime la lista final y la cantidad de productos.

# RESULTADOS
shopping_list = []

shopping_list.extend(["Watch", "Laptop", "Shoes",
                      "Pen", "Clothes"])

shopping_list.append("Football")

print(shopping_list[0])
print(shopping_list[-1])
print(shopping_list[1:3])

shopping_list[3] = "Notebook"
shopping_list.remove("Clothes")

print(shopping_list)
print(len(shopping_list))
