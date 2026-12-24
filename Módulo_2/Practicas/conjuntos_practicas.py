# ==================================================
# MÓDULO 2 - PRÁCTICA DE CONJUNTOS
# ==================================================

# EJERCICIO 1 - Creación y conversión

lista = [10, 20, 30, 10, 40, 20, 50]

# Convierte la lista en un conjunto.
# Imprime el tipo del conjunto.
# Imprime sus elementos y longitud.
# Convierte nuevamente el conjunto en una lista.
# Crea un conjunto vacío.
# Compara la suma de la lista original con la
# suma del conjunto obtenido.


# RESULTADOS
conjunto = set(lista)

print(type(conjunto))
print(conjunto)
print(len(conjunto))

lista_unica = list(conjunto)

print(lista_unica)

vacio = set()

print(vacio)


print(sum(lista))      # 180
print(sum(conjunto))   # 150

print(sum(lista) == sum(conjunto))  # False


# EJERCICIO 2 - Agregación y eliminación

lenguajes = {"Python", "Java", "SQL"}

# Agrega Excel utilizando add().
# Intenta agregar nuevamente Python.
# Elimina Java utilizando remove().
# Intenta eliminar C++ utilizando discard().
# Comprueba si Python pertenece al conjunto.
# Comprueba si Java pertenece al conjunto.
# Imprime el conjunto final y su longitud.

# RESULTADOS
lenguajes.add("Excel")
lenguajes.add("Python")

lenguajes.remove("Java")
lenguajes.discard("C++")

print("Python" in lenguajes)
print("Java" in lenguajes)

print(lenguajes)
print(len(lenguajes))

# add() no genera elementos duplicados.
# discard() no genera error si el elemento no existe.


# EJERCICIO 3 - Operaciones matemáticas

A = {10, 20, 30, 40, 50}
B = {30, 40, 50, 60, 70}

# Obtén la unión de A y B.
# Obtén la intersección de A y B.
# Obtén la diferencia A - B.
# Obtén la diferencia B - A.
# Obtén la diferencia simétrica.

# RESULTADOS
print(A | B)
print(A & B)
print(A - B)
print(B - A)
print(A ^ B)


# EJERCICIO 4 - Relaciones y clonación

A = {10, 20, 30, 40, 50}
B = {10, 20}
C = {60, 70}

# Comprueba si B es subconjunto de A.
# Comprueba si A es superconjunto de B.
# Comprueba si A y C son disjuntos.
# Crea una copia de A llamada D.
# Agrega 100 a D.
# Imprime A y D.
# Compara A con D utilizando is.
# Explica por qué A conserva sus elementos originales.

# RESULTADOS
print(B.issubset(A))
print(A.issuperset(B))
print(A.isdisjoint(C))

D = A.copy()

D.add(100)

print(A)
print(D)

print(A is D)

# copy() crea un nuevo conjunto independiente.
# Las modificaciones realizadas sobre D no
# alteran los elementos del conjunto A.


# EJERCICIO 5 - Caso práctico: Análisis de datos

dataset1 = ["gato", "perro", "ave", "gato", "perro"]

dataset2 = ["perro", "ave", "caballo", "ave", "conejo"]

# Convierte ambos datasets en conjuntos.
# Obtén las categorías únicas de cada dataset.
# Obtén todas las categorías disponibles.
# Obtén las categorías comunes.
# Obtén las categorías exclusivas del primer dataset.
# Obtén las categorías exclusivas del segundo dataset.
# Obtén las categorías que no son comunes.
# Imprime la cantidad total de categorías únicas.

# RESULTADOS
A = set(dataset1)
B = set(dataset2)

print(A)
print(B)

categorias_totales = A | B
categorias_comunes = A & B

exclusivas_A = A - B
exclusivas_B = B - A

no_comunes = A ^ B

print(categorias_totales)
print(categorias_comunes)
print(exclusivas_A)
print(exclusivas_B)
print(no_comunes)

print(len(categorias_totales))
