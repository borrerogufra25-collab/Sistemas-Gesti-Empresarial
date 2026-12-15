"""
APUNTES: LAMBDAS, ENFOQUE FUNCIONAL, GENERADORES Y CLAUSURAS
(Aprende Python, cap. 6.1 Funciones)
===========================================================
Ejecuta el archivo entero para ver la salida de todos los ejemplos.
"""


# ---------------------------------------------------------------------------
# 0. ANOTACIÓN DE TIPOS: NÚMERO INDEFINIDO DE ARGUMENTOS
# ---------------------------------------------------------------------------
# Con *args solo se anota el tipo de los ELEMENTOS, no hace falta decir que
# es una tupla.
def _max(*args: int | float):
    return max(args)


print("--- 0. *args anotado ---")
print(_max(3, 7.5, 2))  # 7.5


# ---------------------------------------------------------------------------
# 1. FUNCIONES ANÓNIMAS "LAMBDA"
# ---------------------------------------------------------------------------
# Propiedades:
#   1. Se escribe en una única sentencia (línea).
#   2. No tiene nombre (anónima).
#   3. Su cuerpo tiene un `return` implícito.
#   4. Puede recibir cualquier número de parámetros.
#
# Transformación:
#   def num_words(text): return len(text.split())
#   lambda t: len(t.split())
num_words = lambda t: len(t.split())

print("--- 1. Lambdas ---")
print(type(num_words))  # <class 'function'>
print(num_words)  # <function <lambda> ...>
print(num_words("hola socio vamos a ver"))  # 5

# Con dos parámetros: tabla del AND lógico
logic_and = lambda x, y: x & y
for i in range(2):
    for j in range(2):
        print(f"{i} & {j} = {logic_and(i, j)}")

# Prudencia: abreviar nombres de variables en una lambda no es obligatorio y
# a veces es contraproducente.


# ---------------------------------------------------------------------------
# 2. LAMBDAS COMO ARGUMENTOS
# ---------------------------------------------------------------------------
# Caso típico: el parámetro `key` de sorted().
geoloc = (
    (15.623037, 13.258358),
    (55.147488, -2.667338),
    (54.572062, -73.285171),
    (3.152857, 115.327724),
    (-40.454262, 172.318877),
)

print("--- 2. sorted con key=lambda ---")
print(sorted(geoloc))  # por el primer elemento
print(sorted(geoloc, key=lambda t: t[1]))  # por el segundo elemento


# ---------------------------------------------------------------------------
# 3. ENFOQUE FUNCIONAL: map(), filter(), reduce()
# ---------------------------------------------------------------------------
print("--- 3. map / filter / reduce ---")


# map(): aplica una función a CADA elemento de un iterable.
# Devuelve un generador (no una lista) -> hay que convertirlo con list().
def f(x):
    return x**2 / 2


data = range(1, 11)
map_gen = map(f, data)
print(type(map_gen))  # <class 'map'>
print(list(map_gen))  # [0.5, 2.0, 4.5, ..., 50.0]
print(list(map(lambda x: x**2 / 2, data)))  # con lambda
print([x**2 / 2 for x in data])  # con lista por comprensión


# filter(): selecciona los elementos que cumplen una condición.
def odd_number(x):
    return x % 2 == 1


data = range(1, 21)
print(list(filter(odd_number, data)))
print(list(filter(lambda x: x % 2 == 1, data)))
print([x for x in data if x % 2 == 1])

# reduce(): aplica una función de forma ACUMULATIVA (necesita functools).
from functools import reduce


def mult_values(a, b):
    return a * b


data = range(1, 6)
print(reduce(mult_values, data))  # ((((1*2)*3)*4)*5) = 120
print(reduce(lambda x, y: x * y, data))  # 120

# Consejo: por legibilidad suelen preferirse las listas por comprensión a
# map()/filter() (enfoque "más pitónico").


# ---------------------------------------------------------------------------
# 4. GENERADORES
# ---------------------------------------------------------------------------
# Generan valores de uno en uno (no construyen la secuencia entera), ideales
# para ahorrar memoria. "Recuerdan" su estado entre iteraciones.
# Dos implementaciones: funciones generadoras y expresiones generadoras.


# 4.1 Función generadora: usa `yield` en vez de `return`.
def evens(lim: int):
    for i in range(0, lim + 1, 2):
        yield i


print("--- 4. Generadores ---")
print(type(evens))  # function
evens_gen = evens(20)  # devuelve un generador
print(type(evens_gen))  # generator
for even in evens_gen:
    print(even, end=" ")
print()
print(list(evens(20)))  # explicitar los valores

# ¡Los generadores SE AGOTAN!
evens_gen = evens(10)
print(list(evens_gen))  # [0, 2, 4, 6, 8, 10]
print(list(evens_gen))  # [] -> agotado

# 4.2 Expresión generadora: como una lista por comprensión pero con ( ).
evens_gen = (i for i in range(0, 20, 2))
print(type(evens_gen))
print(list(i for i in range(0, 20, 2)))
print(sum(i for i in range(0, 20, 2)))  # 90
print(min(i for i in range(0, 20, 2)))  # 0
print(max(i for i in range(0, 20, 2)))  # 18


# Ejercicio del libro (pycheck: gen_squared)
def gen_squared(n):
    for i in range(1, n + 1):
        yield i**2


print(list(gen_squared(5)))  # [1, 4, 9, 16, 25]


# ---------------------------------------------------------------------------
# 5. FUNCIONES INTERIORES
# ---------------------------------------------------------------------------
# Una función dentro de otra: útil cuando su ámbito es muy concreto y no se
# reutiliza fácilmente.
VALID_CHARS = "xyz"


def validation_rate(text: str) -> float:
    """Proporción de caracteres válidos en text."""

    def is_valid_char(char: str) -> bool:
        return char in VALID_CHARS

    checklist = [is_valid_char(c) for c in text]
    return sum(checklist) / len(text)


print("--- 5. Funciones interiores ---")
print(validation_rate("zxyzxxyz"))  # 1.0
print(validation_rate("abzxyabcdz"))  # 0.4
print(validation_rate("abc"))  # 0.0


# ---------------------------------------------------------------------------
# 6. CLAUSURAS (closures)
# ---------------------------------------------------------------------------
# Función interior generada dinámicamente que RECUERDA los valores con los que
# fue creada. IMPORTANTE: se retorna una función, no una llamada a función.
def make_multiplier_of(n):
    def multiplier(x):
        return x * n

    return multiplier


m3 = make_multiplier_of(3)
m5 = make_multiplier_of(5)

print("--- 6. Clausuras ---")
print(type(m3))  # function
print(m3(7))  # 21
print(m5(8))  # 40
print(make_multiplier_of(5)(8))  # 40 (llamada directa)

# Las clausuras son la base de los decoradores
# (ver apuntes_decoradores.py).
