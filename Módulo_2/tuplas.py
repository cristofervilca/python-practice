# ==================================================
# MÓDULO 2 - ESTRUCTURAS DE DATOS
# TEMA: TUPLAS (TUPLES)
# ==================================================

# 1. CREACIÓN DE TUPLAS
# Son colecciones ordenadas, inmutables y permiten duplicados.

tupla = ("Python", 18, 9.5)

print(tupla)
print(type(tupla))


# 2. TUPLAS DE UN SOLO ELEMENTO
# La coma permite distinguir una tupla de un entero.

t1 = (40)
t2 = (40,)

print(type(t1))  # int
print(type(t2))  # tuple


# 3. INDEXACIÓN

print(tupla[0])   # Python
print(tupla[1])   # 18
print(tupla[-1])  # 9.5
print(tupla[-2])  # 18


# 4. SLICING
# Sintaxis: tupla[inicio:fin:paso]
# El índice final está excluido.

numeros = (10, 20, 30, 40, 50)

print(numeros[:3])    # (10, 20, 30)
print(numeros[1:4])   # (20, 30, 40)
print(numeros[-2:])   # (40, 50)
print(numeros[::2])   # (10, 30, 50)
print(numeros[::-1])  # (50, 40, 30, 20, 10)
print(numeros[::-2])  # (50, 30, 10)


# 5. LONGITUD

print(len(numeros))  # 5


# 6. CONCATENACIÓN
# El operador + crea una nueva tupla.

a = (10, 20, 30)
b = (40, 50)

c = a + b

print(c)  # (10, 20, 30, 40, 50)

a = a + (60,)

print(a)  # (10, 20, 30, 60)


# 7. INMUTABILIDAD
# No podemos modificar directamente sus elementos.

t = (10, 20, 30)

# t[0] = 100  # TypeError

# Podemos reasignar la variable a otra tupla.

t = (100, 20, 30)

print(t)


# 8. REFERENCIAS Y REASIGNACIÓN

a = (10, 20, 30)
b = a

# Inicialmente ambas variables referencian el mismo objeto.

print(a is b)  # True

a = a + (40,)

print(a)       # (10, 20, 30, 40)
print(b)       # (10, 20, 30)
print(a is b)  # False


# 9. ORDENACIÓN
# sorted() devuelve una nueva lista ordenada.

notas = (18, 10, 20, 15)

ordenadas = sorted(notas)

print(notas)            # (18, 10, 20, 15)
print(ordenadas)        # [10, 15, 18, 20]
print(type(ordenadas))  # list

# Convertir el resultado nuevamente a tupla.

ordenadas_tupla = tuple(ordenadas)

print(ordenadas_tupla)  # (10, 15, 18, 20)


# 10. ANIDAMIENTO (NESTING)

nt = (1, 2, ("Python", "SQL"), (10, 20))

print(nt[2])        # ('Python', 'SQL')
print(nt[2][0])     # Python
print(nt[2][1])     # SQL
print(nt[3][1])     # 20
print(nt[2][0][1])  # y


# 11. MÉTODOS DE TUPLAS

datos = (10, 20, 10, 30, 10)

# count(): cantidad de apariciones de un elemento.
print(datos.count(10))  # 3

# index(): índice de la primera aparición.
print(datos.index(20))  # 1


# 12. DOCUMENTACIÓN

# help(tuple)
# help(tuple.count)
# help(tuple.index)
