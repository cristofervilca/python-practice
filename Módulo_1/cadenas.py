# ==========================================
# MODULO 1 - FUNDAMENTOS DE PYTHON
# TEMA: OPERACIONES CON CADENAS
# ==========================================


# 1. CADENAS DE TEXTO (STRINGS)
# ------------------------------------------
# Una cadena es una secuencia ordenada
# de caracteres: letras, numeros, espacios
# y simbolos.

print("Hola, Python")
print('Hola, Python')
print("12345")
print("@#$%")

nombre = "Michael Jackson"
print(nombre)


# 2. INDEXACION POSITIVA
# ------------------------------------------
# Permite acceder a un caracter mediante
# su posicion. Los indices comienzan en 0.

print(nombre[0])     # M
print(nombre[1])     # i
print(nombre[5])     # e
print(nombre[8])     # J


# 3. INDEXACION NEGATIVA
# ------------------------------------------
# Permite acceder a caracteres desde el final.
# El ultimo caracter tiene indice -1.

print(nombre[-1])    # n
print(nombre[-2])    # o
print(nombre[-15])   # M


# 4. LONGITUD DE UNA CADENA
# ------------------------------------------
# len() devuelve la cantidad de caracteres,
# incluyendo espacios y simbolos.

print(len(nombre))   # 15


# 5. SLICING (EXTRACCION DE SUBCADENAS)
# ------------------------------------------
# Sintaxis: cadena[inicio:fin]
# Incluye el inicio, pero excluye el fin.

print(nombre[0:7])   # Michael
print(nombre[8:15])  # Jackson
print(nombre[:7])    # Michael
print(nombre[8:])    # Jackson
print(nombre[-7:])   # Jackson


# 6. STRIDE (SALTO ENTRE CARACTERES)
# ------------------------------------------
# Sintaxis: cadena[inicio:fin:paso]

texto = "ABCDEFGHIJ"

print(texto[::2])    # ACEGI
print(texto[0:5:2])  # ACE
print(texto[::3])    # ADGJ

# Invertir una cadena.
print(texto[::-1])   # JIHGFEDCBA


# 7. CONCATENACION Y REPETICION
# ------------------------------------------
# + permite unir cadenas.
# * permite repetir una cadena.

nombre = "Michael"
apellido = "Jackson"

nombre_completo = nombre + " " + apellido
print(nombre_completo)

print("Python " * 3)


# 8. INMUTABILIDAD
# ------------------------------------------
# Las cadenas no pueden modificarse
# directamente caracter por caracter.

texto = "Python"

# texto[0] = "J"  # TypeError

# Podemos construir una nueva cadena.
texto = "J" + texto[1:]
print(texto)         # Jython


# 9. SECUENCIAS DE ESCAPE
# ------------------------------------------

print("Hola\nMundo")       # Salto de linea
print("Nombre:\tPython")   # Tabulacion
print("Barra: \\")         # Barra invertida
print("Curso de \"Python\"")  # Comillas


# 10. RAW STRINGS (CADENAS SIN PROCESAR)
# ------------------------------------------
# El prefijo r conserva las barras invertidas
# sin interpretar las secuencias de escape.

print("Hola\nMundo")
print(r"Hola\nMundo")

ruta = r"D:\FORMACION_IA_ML\python-practice"
print(ruta)


# 11. METODOS UPPER() Y LOWER()
# ------------------------------------------
# upper(): convierte a mayusculas.
# lower(): convierte a minusculas.

texto = "Inteligencia Artificial"

print(texto.upper())  # INTELIGENCIA ARTIFICIAL
print(texto.lower())  # inteligencia artificial

# Los metodos devuelven nuevas cadenas.
print(texto)         # Conserva el original


# 12. METODO REPLACE()
# ------------------------------------------
# Reemplaza una subcadena por otra.
# Sintaxis: cadena.replace(anterior, nuevo)

texto = "Estoy aprendiendo Java"

nuevo_texto = texto.replace("Java", "Python")
print(nuevo_texto)


# 13. METODO FIND()
# ------------------------------------------
# Devuelve el indice de la primera coincidencia.
# Si no encuentra la subcadena, devuelve -1.

nombre = "Michael Jackson"

print(nombre.find("el"))    # 5
print(nombre.find("Jack"))  # 8
print(nombre.find("a"))     # 4
print(nombre.find("xyz"))   # -1


# 14. METODO SPLIT()
# ------------------------------------------
# Divide una cadena y devuelve una lista.

texto = "Python SQL Excel"
print(texto.split())
# ['Python', 'SQL', 'Excel']

datos = "Python,SQL,Excel"
print(datos.split(","))
# ['Python', 'SQL', 'Excel']

# Limitar la cantidad de divisiones.
print(datos.split(",", 1))
# ['Python', 'SQL,Excel']


# 15. METODO STRIP()
# ------------------------------------------
# Elimina espacios al inicio y al final.

texto = "   Python   "

print(texto.strip())  # Python


# 16. FORMATEO DE CADENAS (F-STRINGS)
# ------------------------------------------
# Permite insertar variables y expresiones
# dentro de una cadena.

curso = "Python"
nota = 18

print(f"Curso: {curso}")
print(f"Nota: {nota}")
print(f"Resultado: {10 + 5}")

promedio = (18 + 15 + 17) / 3
print(f"Promedio: {promedio:.3f}")
# Promedio: 16.667

# 17. EXPRESIONES REGULARES (REGEX)
# ------------------------------------------
# re es un modulo incorporado de Python
# para trabajar con patrones de texto.

import re


# 17.1 SEARCH()
# Busca la primera coincidencia de un patron.

texto = "Pedido: 2048"
resultado = re.search(r"\d+", texto)

# Si existe una coincidencia, group()
# devuelve el texto encontrado.

if resultado:
    print(resultado.group())  # 2048
else:
    print("No encontrado")


# 17.2 FINDALL()
# Devuelve una lista con las coincidencias.

texto = "Notas: 18, 15 y 17"

print(re.findall(r"\d+", texto))
# ['18', '15', '17']


# 17.3 SPLIT()
# Divide una cadena utilizando un patron.

texto = "Python,SQL;Excel"

print(re.split(r"[,;]", texto))
# ['Python', 'SQL', 'Excel']


# 17.4 SUB()
# Reemplaza las coincidencias de un patron.

texto = "Producto 123"

print(re.sub(r"\d+", "000", texto))
# Producto 000


# Ignorar mayusculas y minusculas.

texto = "Estoy aprendiendo PYTHON"

print(re.sub(r"python", "SQL", texto,
             flags=re.IGNORECASE))
# Estoy aprendiendo SQL