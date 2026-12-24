# ==================================================
# MÓDULO 2 - PRÁCTICA DE DICCIONARIOS
# ==================================================

# EJERCICIO 1 - Creación y acceso

# Crea un diccionario llamado estudiante que contenga:
# nombre: Carlos
# edad: 20
# carrera: Ingeniería de Sistemas
# activo: True
# Imprime el tipo y longitud del diccionario.
# Obtén el nombre y la carrera del estudiante.

# RESULTADOS
estudiante = {
    "nombre": "Carlos",
    "edad": 20,
    "carrera": "Ingeniería de Sistemas",
    "activo": True
}

# print(type(estudiante))
# print(len(estudiante))
# print(estudiante["nombre"])
# print(estudiante["carrera"])


# EJERCICIO 2 - Agregación, mutabilidad y eliminación

notas = {
    "Python": 18,
    "SQL": 15,
    "Excel": 17
}

# Agrega Java con una nota de 16.
# Modifica la nota de Python a 20.
# Elimina Excel utilizando del.
# Comprueba si Python existe en el diccionario.
# Comprueba si Excel existe en el diccionario.
# Imprime el diccionario final y su longitud.

# RESULTADOS
# notas["Java"] = 16
# notas["Python"] = 20

# del notas["Excel"]

# print("Python" in notas)
# print("Excel" in notas)

# print(notas)
# print(len(notas))


# EJERCICIO 3 - Métodos y promedio

notas = {
    "Python": 18,
    "SQL": 15,
    "Excel": 20
}

# Obtén todas las claves utilizando keys().
# Obtén todos los valores utilizando values().
# Obtén los pares clave-valor utilizando items().
# Convierte las claves y valores a listas.
# Busca Java utilizando get() con valor por defecto 0.
# Calcula el promedio con tres decimales.

# RESULTADOS
print(notas.keys())
print(notas.values())
print(notas.items())

claves = list(notas.keys())
valores = list(notas.values())

print(claves)
print(valores)

print(notas.get("Java", 0))

promedio = sum(valores) / len(valores)

print(f"Promedio: {promedio:.3f}")


# EJERCICIO 4 - Aliasing y clonación

a = {"Python": 18, "SQL": 15}
b = a
c = a.copy()

# Modifica la nota de Python a 20 utilizando a.
# Agrega Excel con una nota de 17 utilizando b.
# Imprime a, b y c.
# Compara a con b utilizando is.
# Compara a con c utilizando is.
# Explica por qué c conserva sus valores originales.

# RESULTADOS
# a["Python"] = 20
# b["Excel"] = 17

# print(a)
# print(b)
# print(c)

# print(a is b)
# print(a is c)

# a y b referencian el mismo objeto, por lo que
# las modificaciones se reflejan en ambas variables.

# c conserva sus valores originales porque copy()
# crea una copia superficial del diccionario.
# En este caso, los valores son números inmutables.


# EJERCICIO 5 - Caso práctico: Modelo de Machine Learning

modelo = {
    "nombre": "Regresión lineal",
    "entrenado": False,
    "variables": ["edad", "experiencia"],
    "metricas": {
        "mae": 0.250,
        "r2": 0.850
    }
}

# Obtén el nombre del modelo.
# Extrae la segunda variable.
# Obtén el valor de r2.
# Cambia entrenado a True.
# Agrega salario a la lista de variables.
# Actualiza mae a 0.125.
# Actualiza r2 a 0.950.
# Agrega mse con un valor de 0.025 a las métricas.
# Imprime el diccionario final.
# Imprime la cantidad de variables del modelo.

# RESULTADOS
# print(modelo["nombre"])
# print(modelo["variables"][1])
# print(modelo["metricas"]["r2"])

# modelo["entrenado"] = True

# modelo["variables"].append("salario")

# modelo["metricas"]["mae"] = 0.125
# modelo["metricas"]["r2"] = 0.950
# modelo["metricas"]["mse"] = 0.025

# print(modelo)
# print(len(modelo["variables"]))
