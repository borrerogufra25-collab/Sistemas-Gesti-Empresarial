"""
APUNTES: DECORADORES Y RECURSIVIDAD  (Aprende Python, cap. 6.1 Funciones)
==========================================================================
Ejecuta el archivo entero para ver la salida de todos los ejemplos.
"""

# ---------------------------------------------------------------------------
# 1. ¿QUÉ ES UN DECORADOR?
# ---------------------------------------------------------------------------
# Un decorador es una FUNCIÓN que recibe una función y devuelve otra función.
# Sirve para modificar el comportamiento de funciones existentes SIN tocar su
# código. Es un caso particular de clausura.
#
# Esqueleto básico (nombres por convención):
#   my_decorator -> nombre del decorador
#   wrapper      -> función interior
#   func         -> función a decorar
#   *args        -> argumentos posicionales
#   **kwargs     -> argumentos nominales


def my_decorator(func):
    def wrapper(*args, **kwargs):
        # código ANTES de llamar a func
        resultado = func(*args, **kwargs)
        # código DESPUÉS de llamar a func
        return resultado

    return wrapper  # OJO: se devuelve la función, no una llamada


# ---------------------------------------------------------------------------
# 2. EJEMPLO: decorador que trabaja sobre el RESULTADO
# ---------------------------------------------------------------------------
def res2bin(func):
    """Convierte el resultado numérico de la función a binario."""

    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return bin(result)

    return wrapper


def power(x: int, n: int) -> int:
    return x**n


print("--- 2. Decorar a mano ---")
decorated_power = res2bin(power)  # power = función decorada; res2bin = decoradora
print(decorated_power(2, 3))  # 0b1000
print(decorated_power(4, 5))  # 0b10000000000


# ---------------------------------------------------------------------------
# 3. USANDO @ (azúcar sintáctico)
# ---------------------------------------------------------------------------
# @res2bin antes de la definición equivale a:  power = res2bin(power)
@res2bin
def power2(x: int, n: int) -> int:
    return x**n


print("--- 3. Con @ ---")
print(power2(2, 3))
print(power2(4, 5))


# ---------------------------------------------------------------------------
# 4. DECORADOR QUE MANIPULA ARGUMENTOS
# ---------------------------------------------------------------------------
# Si sabemos que la función tiene exactamente 2 parámetros, el wrapper puede
# declararlos explícitamente en vez de usar *args/**kwargs.
def assert_int(func):
    def wrapper(value1, value2, /):
        if isinstance(value1, int) and isinstance(value2, int):
            return func(value1, value2)
        return None

    return wrapper


@assert_int
def _sum(a, b):
    return a + b


print("--- 4. assert_int ---")
print(_sum(3, 4))  # 7
print(_sum(5, "a"))  # None
print(_sum("a", "b"))  # None


# ---------------------------------------------------------------------------
# 5. MÚLTIPLES DECORADORES
# ---------------------------------------------------------------------------
# Se aplican de DENTRO HACIA FUERA (el más cercano a la función primero).
def plus5(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result + 5

    return wrapper


def div2(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result // 2

    return wrapper


@plus5
@div2
def prod(a, b):
    return a * b


print("--- 5. Múltiples decoradores ---")
print(prod(4, 3))  # 11
print(((4 * 3) // 2) + 5)  # 11 -> mismo resultado


# Equivalencia: @plus5 @div2 def prod  ==  prod = plus5(div2(prod))
# (nota: se decora la FUNCIÓN, y luego se llama con (4, 3))
def prod_plain(a, b):
    return a * b


print(plus5(div2(prod_plain))(4, 3))  # 11


# Versión "anotada" para ver el orden de ejecución
def plus5_verbose(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"{result=}")
        print("plus5")
        return result + 5

    return wrapper


def div2_verbose(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"{result=}")
        print("div2")
        return result // 2

    return wrapper


@plus5_verbose
@div2_verbose
def prod_verbose(a, b):
    return a * b


print("--- Orden de ejecución ---")
print(prod_verbose(4, 3))
# result=12 -> prod tal cual
# div2      -> decorador interior
# result=6  -> tras div2
# plus5     -> decorador exterior
# 11


# ---------------------------------------------------------------------------
# 6. DECORADORES CON PARÁMETROS
# ---------------------------------------------------------------------------
# Esqueleto: una FACTORÍA DE DECORADORES (clausura) que devuelve un decorador.
#   3 niveles: factoría(params) -> decorator(func) -> wrapper(*args, **kwargs)
def my_decorator_with_params(*dargs, **dkwargs):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)

        return wrapper

    return decorator


def assert_type(atype):
    """Solo ejecuta la función si TODOS los argumentos son de tipo atype."""

    def decorator(func):
        def wrapper(*args, **kwargs):
            all_args = all(isinstance(a, atype) for a in args)
            all_kwargs = all(isinstance(a, atype) for a in kwargs.values())
            if all_args and all_kwargs:
                return func(*args, **kwargs)
            return None

        return wrapper

    return decorator


@assert_type(float)
def sum_floats(a, b):
    return a + b


@assert_type(str)
def split(text):
    half = len(text) // 2
    return text[:half], text[half:]


print("--- 6. Decoradores con parámetros ---")
print(sum_floats(3, 4))  # None (son int)
print(sum_floats(3.0, 4.0))  # 7.0
print(sum_floats(a=3.0, b=4.0))  # 7.0 (funciona con kwargs)
print(split("bienvenida"))  # ('bienv', 'enida')
print(split(256))  # None
print(split([10, 20, 30, 40]))  # None


# ---------------------------------------------------------------------------
# 7. EJERCICIO DEL LIBRO: decorador que ordena el resultado de cualquier
#    función, con parámetro opcional ascendente/descendente
# ---------------------------------------------------------------------------
def sort_result(reverse: bool = False):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return sorted(func(*args, **kwargs), reverse=reverse)

        return wrapper

    return decorator


@sort_result()
def get_numbers():
    return [5, 1, 4, 2]


@sort_result(reverse=True)
def get_numbers_desc():
    return [5, 1, 4, 2]


print("--- 7. sort_result ---")
print(get_numbers())  # [1, 2, 4, 5]
print(get_numbers_desc())  # [5, 4, 2, 1]


# ---------------------------------------------------------------------------
# EXTRA (no está en el PDF): functools.wraps
# ---------------------------------------------------------------------------
# Sin wraps, la función decorada pierde su __name__ y su docstring.
from functools import wraps


def con_wraps(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@con_wraps
def saluda():
    """Docstring original."""


print("--- Extra: wraps ---")
print(saluda.__name__, "|", saluda.__doc__)


# ---------------------------------------------------------------------------
# 8. FUNCIONES RECURSIVAS
# ---------------------------------------------------------------------------
# Una función recursiva se llama a sí misma. Python limita el número de
# llamadas (RecursionError) para no agotar los recursos del sistema.
def call_me():
    return call_me()


print("--- 8. Recursividad ---")
try:
    call_me()
except RecursionError as e:
    print("RecursionError:", e)


# Ejemplo: sucesión de Fibonacci (caso base: n == 0 y n == 1)
def fibonacci(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(10))  # 55
print(fibonacci(20))  # 6765


# Ejercicio del libro (pycheck: factorial_recursive)
def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)


print(factorial(5))  # 120


# Recursividad sobre secuencias: suma de longitudes de palabras
def get_size(words: list[str]) -> int:
    if len(words) == 0:  # caso base
        return 0
    return len(words[0]) + get_size(words[1:])


print(get_size(["this", "is", "recursive"]))  # 15


# ---------------------------------------------------------------------------
# 9. FUNCIONITIS
# ---------------------------------------------------------------------------
# "Inflamación funcional": crear funciones donde no hacen falta
# (síntoma de sobre-ingeniería).
def in_list(item: int, items: list[int]) -> bool:
    return item in items


print("--- 9. Funcionitis ---")
print(in_list(1, [1, 2, 3]))  # True
print(1 in [1, 2, 3])  # True -> ¡así de fácil!
