# ==================================================
# MÓDULO 2 - ESTRUCTURAS DE DATOS
# TEMA: LISTAS (LISTS)
# ==================================================

# 1. CREACIÓN DE LISTAS
# Son colecciones ordenadas, mutables y permiten duplicados.

lista = ["Python", 18, 9.5]

print(lista)
print(type(lista))

# Lista vacía.

vacia = []

print(vacia)


# 2. INDEXACIÓN

print(lista[0])   # Python
print(lista[1])   # 18
print(lista[-1])  # 9.5
print(lista[-2])  # 18


# 3. SLICING

numeros = [10, 20, 30, 40, 50]

print(numeros[:3])    # [10, 20, 30]
print(numeros[1:4])   # [20, 30, 40]
print(numeros[-2:])   # [40, 50]
print(numeros[::2])   # [10, 30, 50]
print(numeros[::-1])  # [50, 40, 30, 20, 10]


# 4. LONGITUD

print(len(numeros))  # 5


# 5. CONCATENACIÓN
# El operador + crea una nueva lista.

a = [10, 20, 30]
b = [40, 50]

c = a + b

print(c)  # [10, 20, 30, 40, 50]
print(a)  # [10, 20, 30]


# 6. APPEND()
# Agrega un único elemento al final.

lista = [10, 20, 30]

lista.append(40)

print(lista)  # [10, 20, 30, 40]

# Agregar una lista como un único elemento.

lista.append([50, 60])

print(lista)  # [10, 20, 30, 40, [50, 60]]


# 7. EXTEND()
# Agrega individualmente los elementos de un iterable.

lista = [10, 20, 30]

lista.extend([40, 50])

print(lista)  # [10, 20, 30, 40, 50]

# También podemos extender utilizando una tupla.

lista.extend((60, 70))

print(lista)  # [10, 20, 30, 40, 50, 60, 70]


# 8. MUTABILIDAD
# Podemos modificar directamente sus elementos.

lista = ["Python", 18, 9.5]

lista[0] = "Java"

print(lista)  # ['Java', 18, 9.5]


# 9. ELIMINACIÓN CON DEL

lista = ["Python", 18, 9.5]

del lista[0]

print(lista)  # [18, 9.5]

del lista[1]

print(lista)  # [18]


# 10. ANIDAMIENTO (NESTING)

lista = [10, 20, [30, 40], ("Python", "SQL")]

print(lista[2])        # [30, 40]
print(lista[2][1])     # 40
print(lista[3][0])     # Python
print(lista[3][0][1])  # y

# Modificar una lista interna.

lista[2][0] = 100

print(lista)
# [10, 20, [100, 40], ('Python', 'SQL')]


# 11. CONVERSIÓN DE CADENAS A LISTAS

texto = "Python SQL Java"

lenguajes = texto.split()

print(lenguajes)  # ['Python', 'SQL', 'Java']

# Utilizando un delimitador específico.

texto = "Python,SQL,Java"

lenguajes = texto.split(",")

print(lenguajes)  # ['Python', 'SQL', 'Java']


# 12. ALIASING (REFERENCIAS COMPARTIDAS)

a = [10, 20, 30]
b = a

print(a is b)  # True

a[0] = 100

print(a)  # [100, 20, 30]
print(b)  # [100, 20, 30]

# Ambas variables referencian la misma lista.


# 13. CLONACIÓN (CLONING)

a = [10, 20, 30]
b = a[:]

print(a is b)  # False
print(a == b)  # True

a[0] = 100

print(a)  # [100, 20, 30]
print(b)  # [10, 20, 30]

# Otra forma de realizar una copia superficial.

c = a.copy()

print(c)  # [100, 20, 30]


# 14. COPIA SUPERFICIAL (SHALLOW COPY)
# Los objetos internos pueden seguir compartidos.

a = [10, [20, 30]]
b = a[:]

a[1][0] = 100

print(a)  # [10, [100, 30]]
print(b)  # [10, [100, 30]]


# 15. ORDENACIÓN

numeros = [30, 10, 40, 20]

# sorted(): crea una nueva lista ordenada.

ordenados = sorted(numeros)

print(numeros)    # [30, 10, 40, 20]
print(ordenados)  # [10, 20, 30, 40]

# sort(): modifica la lista original.

numeros.sort()

print(numeros)  # [10, 20, 30, 40]

numeros.sort(reverse=True)

print(numeros)  # [40, 30, 20, 10]


# 16. MÉTODOS ADICIONALES

lista = [10, 20, 30, 20]

# insert(): insertar un elemento en un índice.
lista.insert(1, 15)
print(lista)  # [10, 15, 20, 30, 20]

# remove(): eliminar la primera aparición de un valor.
lista.remove(20)
print(lista)  # [10, 15, 30, 20]

# pop(): eliminar y retornar un elemento.
eliminado = lista.pop()
print(eliminado)  # 20
print(lista)      # [10, 15, 30]

# count(): contar apariciones.
print(lista.count(10))  # 1

# index(): obtener el índice de un elemento.
print(lista.index(30))  # 2

# reverse(): invertir la lista original.
lista.reverse()
print(lista)  # [30, 15, 10]

# clear(): eliminar todos los elementos.
lista.clear()
print(lista)  # []


# 17. DOCUMENTACIÓN

# help(list)
# help(list.append)
# help(list.extend)
# help(list.sort)
