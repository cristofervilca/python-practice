# ==================================================
# MÓDULO 2 - ESTRUCTURAS DE DATOS
# TEMA: CONJUNTOS (SETS)
# ==================================================

# 1. CREACIÓN DE CONJUNTOS
# Son colecciones mutables, no ordenadas y que
# almacenan únicamente elementos únicos.

A = {10, 20, 30, 10, 20}

print(A)
print(type(A))
print(len(A))  # 3


# 2. CONJUNTO VACÍO

vacio = set()

print(vacio)
print(type(vacio))

# {} crea un diccionario vacío, no un conjunto.


# 3. TIPOS DE ELEMENTOS
# Los elementos deben ser hashables.

datos = {"Python", 18, 9.5, (10, 20)}

print(datos)

# No podemos almacenar directamente listas,
# diccionarios ni conjuntos mutables.


# 4. CONVERSIÓN DE LISTAS A CONJUNTOS

lista = ["Python", "SQL", "Python", "Excel"]

conjunto = set(lista)

print(conjunto)
print(len(conjunto))  # 3

# Conversión nuevamente a una lista.

lista_unica = list(conjunto)

print(lista_unica)

# No se garantiza conservar el orden original.


# 5. MÉTODO ADD()
# Agrega un elemento al conjunto.

A = {"Python", "SQL", "Excel"}

A.add("Java")
A.add("Python")

print(A)
print(len(A))  # 4

# Agregar un elemento existente no genera duplicados.


# 6. MÉTODO REMOVE()
# Elimina un elemento del conjunto.

A.remove("Excel")

print(A)

# Si el elemento no existe, genera KeyError.

# A.remove("C++")


# 7. OPERADOR IN
# Comprueba si un elemento pertenece al conjunto.

print("Python" in A)  # True
print("Excel" in A)   # False


# 8. INTERSECCIÓN (INTERSECTION)
# Obtiene los elementos comunes a ambos conjuntos.

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A & B)
print(A.intersection(B))

# Resultado: {3, 4}


# 9. UNIÓN (UNION)
# Obtiene todos los elementos de ambos conjuntos.

print(A | B)
print(A.union(B))

# Resultado: {1, 2, 3, 4, 5, 6}


# 10. DIFERENCIA (DIFFERENCE)
# Obtiene los elementos del primer conjunto
# que no pertenecen al segundo.

print(A - B)  # {1, 2}
print(B - A)  # {5, 6}

print(A.difference(B))


# 11. DIFERENCIA SIMÉTRICA
# Obtiene los elementos exclusivos de cada conjunto.

print(A ^ B)
print(A.symmetric_difference(B))

# Resultado: {1, 2, 5, 6}


# 12. SUBCONJUNTOS (SUBSETS)

A = {1, 2, 3, 4, 5}
B = {1, 2}

print(B.issubset(A))  # True
print(A.issubset(B))  # False

print(B <= A)  # True

# Subconjunto propio: no admite igualdad.

print(B < A)  # True


# 13. SUPERCONJUNTOS (SUPERSETS)

print(A.issuperset(B))  # True
print(A >= B)          # True


# ==================================================
# CONOCIMIENTOS COMPLEMENTARIOS
# ==================================================

# 14. CONJUNTOS DISJUNTOS
# No tienen elementos en común.

A = {1, 2, 3}
B = {4, 5, 6}
C = {3, 4, 5}

print(A.isdisjoint(B))  # True
print(A.isdisjoint(C))  # False


# 15. MÉTODO DISCARD()
# Elimina un elemento sin generar error
# si este no existe.

A = {10, 20, 30}

A.discard(20)
A.discard(100)

print(A)  # {10, 30}


# 16. MÉTODO UPDATE()
# Agrega múltiples elementos al conjunto.

A = {10, 20}

A.update([30, 40, 10])

print(A)  # {10, 20, 30, 40}


# 17. MÉTODO POP()
# Elimina y retorna un elemento arbitrario.
# No podemos garantizar cuál será eliminado.

A = {10, 20, 30}

eliminado = A.pop()

print(eliminado)
print(A)


# 18. ALIASING

a = {10, 20, 30}
b = a

a.add(40)

print(a)
print(b)
print(a is b)  # True


# 19. CLONACIÓN

a = {10, 20, 30}
b = a.copy()

a.add(40)

print(a)  # {10, 20, 30, 40}
print(b)  # {10, 20, 30}

print(a is b)  # False


# 20. MÉTODO CLEAR()
# Elimina todos los elementos.

A = {10, 20, 30}

A.clear()

print(A)  # set()


# 21. FROZENSET()
# Representa un conjunto inmutable.

A = frozenset([10, 20, 30, 10])

print(A)
print(type(A))

# No permite agregar ni eliminar elementos.


# 22. APLICACIÓN EN INTELIGENCIA ARTIFICIAL
# Identificación de categorías únicas de un dataset.

etiquetas = ["gato", "perro", "gato",
             "ave", "perro", "gato"]

categorias = set(etiquetas)

print(categorias)
print(len(categorias))  # 3

# Obtener categorías comunes entre dos datasets.

dataset1 = {"gato", "perro", "ave"}
dataset2 = {"perro", "ave", "caballo"}

print(dataset1 & dataset2)
print(dataset1 | dataset2)
print(dataset1 - dataset2)


# 23. SUMA DE LISTAS Y CONJUNTOS
# Al convertir una lista en un conjunto, se eliminan
# los duplicados, lo cual puede afectar los cálculos.

A = [1, 2, 2, 1]
B = set(A)

print(A)  # [1, 2, 2, 1]
print(B)  # {1, 2}

print(sum(A))  # 6
print(sum(B))  # 3

print(sum(A) == sum(B))  # False

# La lista conserva los elementos duplicados.
# El conjunto almacena únicamente elementos únicos.


# 24. DOCUMENTACIÓN

# help(set)
# help(set.intersection)
# help(set.union)
# help(set.issubset)