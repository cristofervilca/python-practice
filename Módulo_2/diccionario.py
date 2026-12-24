# ==================================================
# MÓDULO 2 - ESTRUCTURAS DE DATOS
# TEMA: DICCIONARIOS (DICTIONARIES)
# ==================================================

# 1. CREACIÓN DE DICCIONARIOS
# Son colecciones mutables que almacenan información
# mediante pares de clave y valor (key-value).
# Las claves son únicas y deben ser hashables.
# Los valores pueden repetirse y ser de distintos tipos.

albumes = {
    "Back in Black": 1980,
    "The Dark Side of the Moon": 1973,
    "The Bodyguard": 1992,
    "Thriller": 1982
}

print(albumes)
print(type(albumes))

# Diccionario vacío.

vacio = {}

print(vacio)
print(type(vacio))


# 2. TIPOS DE CLAVES Y VALORES

datos = {
    "nombre": "Python",
    1: 18,
    (10, 20): True,
    "notas": [18, 15, 20]
}

print(datos)

# Las listas no pueden utilizarse como claves.
# Una tupla puede ser clave si sus elementos son hashables.


# 3. CLAVES DUPLICADAS
# El último valor reemplaza al anterior.

notas = {
    "Python": 15,
    "SQL": 18,
    "Python": 20
}

print(notas)  # {'Python': 20, 'SQL': 18}


# 4. ACCESO A LOS VALORES
# Se accede mediante claves, no índices posicionales.

print(albumes["Back in Black"])  # 1980
print(albumes["Thriller"])       # 1982

# Una clave inexistente genera KeyError.

# print(albumes["Python"])


# 5. LONGITUD
# len() devuelve la cantidad de pares clave-valor.

print(len(albumes))  # 4


# 6. AGREGACIÓN DE ELEMENTOS
# Si la clave no existe, se crea una nueva entrada.

albumes["Graduation"] = 2007

print(albumes)


# 7. MUTABILIDAD
# Si la clave existe, se reemplaza su valor.

notas = {
    "Python": 18,
    "SQL": 15
}

notas["Python"] = 20

print(notas)  # {'Python': 20, 'SQL': 15}


# 8. ELIMINACIÓN CON DEL
# Elimina la clave y su valor asociado.

del albumes["Thriller"]

print(albumes)


# 9. OPERADOR IN
# Comprueba si una clave existe en el diccionario.

notas = {
    "Python": 20,
    "SQL": 18,
    "Excel": 16
}

print("Python" in notas)  # True
print("Java" in notas)    # False
print(20 in notas)       # False

# Para buscar entre los valores:

print(20 in notas.values())  # True


# 10. MÉTODO KEYS()
# Devuelve una vista de todas las claves.

print(notas.keys())
# dict_keys(['Python', 'SQL', 'Excel'])

# Convertir las claves a una lista.

claves = list(notas.keys())

print(claves)  # ['Python', 'SQL', 'Excel']


# 11. MÉTODO VALUES()
# Devuelve una vista de todos los valores.

print(notas.values())
# dict_values([20, 18, 16])

# Convertir los valores a una lista.

valores = list(notas.values())

print(valores)  # [20, 18, 16]


# ==================================================
# CONOCIMIENTOS COMPLEMENTARIOS
# ==================================================

# 12. MÉTODO ITEMS()
# Devuelve una vista de los pares clave-valor.
# Cada par se representa mediante una tupla.

print(notas.items())

pares = list(notas.items())

print(pares)
# [('Python', 20), ('SQL', 18), ('Excel', 16)]

print(pares[0][0])  # Python
print(pares[0][1])  # 20


# 13. MÉTODO GET()
# Permite acceder a un valor sin generar KeyError
# cuando la clave no existe.

print(notas.get("Python"))   # 20
print(notas.get("Java"))     # None
print(notas.get("Java", 0))  # 0


# 14. MÉTODO UPDATE()
# Agrega nuevas entradas y actualiza las existentes.

notas = {
    "Python": 18,
    "SQL": 15
}

notas.update({
    "Python": 20,
    "Excel": 17
})

print(notas)
# {'Python': 20, 'SQL': 15, 'Excel': 17}


# 15. MÉTODO POP()
# Elimina una clave y retorna su valor.

eliminado = notas.pop("Excel")

print(eliminado)  # 17
print(notas)      # {'Python': 20, 'SQL': 15}


# 16. ALIASING (REFERENCIAS COMPARTIDAS)

a = {"Python": 18, "SQL": 15}
b = a

a["Python"] = 20

print(a)       # {'Python': 20, 'SQL': 15}
print(b)       # {'Python': 20, 'SQL': 15}
print(a is b)  # True


# 17. CLONACIÓN (COPIA SUPERFICIAL)

a = {"Python": 18, "SQL": 15}
b = a.copy()

print(a is b)  # False
print(a == b)  # True

a["Python"] = 20

print(a)  # {'Python': 20, 'SQL': 15}
print(b)  # {'Python': 18, 'SQL': 15}


# 18. DICCIONARIOS ANIDADOS (NESTING)

estudiante = {
    "nombre": "Carlos",
    "cursos": ["Python", "SQL", "Excel"],
    "notas": {
        "Python": 18,
        "SQL": 15,
        "Excel": 20
    }
}

print(estudiante["nombre"])          # Carlos
print(estudiante["cursos"][0])       # Python
print(estudiante["notas"]["SQL"])    # 15

# Modificar un valor anidado.

estudiante["notas"]["SQL"] = 19

print(estudiante["notas"])


# 19. COPIA SUPERFICIAL CON OBJETOS ANIDADOS

a = {"notas": [18, 15, 20]}
b = a.copy()

a["notas"][0] = 10

print(a)  # {'notas': [10, 15, 20]}
print(b)  # {'notas': [10, 15, 20]}

# Aunque los diccionarios son objetos diferentes,
# la lista interna continúa siendo compartida.


# 20. CÁLCULO DEL PROMEDIO

notas = {
    "Python": 18,
    "SQL": 15,
    "Excel": 20
}

promedio = sum(notas.values()) / len(notas)

print(f"Promedio: {promedio:.3f}")
# Promedio: 17.667


# 21. MÉTODO CLEAR()
# Elimina todas las entradas del diccionario.

notas.clear()

print(notas)  # {}


# 22. APLICACIÓN EN INTELIGENCIA ARTIFICIAL

modelo = {
    "nombre": "Regresión lineal",
    "entrenado": True,
    "variables": ["edad", "experiencia"],
    "metricas": {
        "mae": 0.125,
        "r2": 0.950
    }
}

print(modelo["nombre"])
print(modelo["variables"][0])
print(modelo["metricas"]["r2"])

# Los diccionarios permiten organizar configuraciones,
# parámetros, registros y resultados de modelos.


# 23. DOCUMENTACIÓN

# help(dict)
# help(dict.get)
# help(dict.update)
# help(dict.items)
