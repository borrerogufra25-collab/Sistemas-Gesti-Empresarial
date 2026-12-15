# ------------------------------------------------------------
# 1. QUÉ ES UNA FUNCIÓN
# Estructura que agrupa código para no repetirlo y reutilizarlo.
# Se define con def, un nombre, parámetros entre paréntesis y
# dos puntos ":". El cuerpo va indentado.
# ------------------------------------------------------------
def say_hello():
    print('Hello!')


say_hello()  # Hello!


# ------------------------------------------------------------
# 2. RETURN
# Devuelve un valor para usarlo fuera de la función.
# No es lo mismo que print(). Sin return, devuelve None.
# ------------------------------------------------------------
def one():
    return 1


if one() == 1:
    print('Funciona!')


# Varios valores: se devuelven como una tupla y se pueden
# desempaquetar.
def multiple():
    return 0, 1


a, b = multiple()  # a = 0, b = 1


# ------------------------------------------------------------
# 3. PARÁMETROS Y ARGUMENTOS
# Parámetro: variable en la definición de la función.
# Argumento: valor que se pasa al llamarla.
# ------------------------------------------------------------
def sqrt(value):  # value = parámetro
    return value ** (1 / 2)


print(sqrt(4))  # 4 = argumento -> 2.0


# Una función puede tener varios return (cláusula guarda).
def _min(a, b):
    if a < b:
        return a
    return b


print(_min(7, 9))  # 7


# ------------------------------------------------------------
# 4. ARGUMENTOS POSICIONALES
# Se copian a los parámetros en orden. Hay que recordar el orden.
# ------------------------------------------------------------
def build_cpu(vendor, num_cores, freq):
    return dict(vendor=vendor, num_cores=num_cores, freq=freq)


print(build_cpu('AMD', 8, 2.7))


# ------------------------------------------------------------
# 5. ARGUMENTOS NOMINALES
# Se asignan por nombre, así que el orden no importa.
# ------------------------------------------------------------
print(build_cpu(vendor='AMD', num_cores=8, freq=2.7))
print(build_cpu(num_cores=8, freq=2.7, vendor='AMD'))


# ------------------------------------------------------------
# 6. MEZCLA DE POSICIONALES Y NOMINALES
# Los posicionales siempre van ANTES que los nominales.
# ------------------------------------------------------------
print(build_cpu('INTEL', num_cores=4, freq=3.1))  # Correcto
# build_cpu(num_cores=4, 'INTEL', freq=3.1)        # SyntaxError


# ------------------------------------------------------------
# 7. PARÁMETROS POR DEFECTO
# Toman un valor si no se pasa el argumento.
# Se calculan al DEFINIR la función, no al ejecutarla.
# ------------------------------------------------------------
def build_cpu(vendor, num_cores, freq=2.0):
    return dict(vendor=vendor, num_cores=num_cores, freq=freq)


print(build_cpu('INTEL', 2))  # freq = 2.0
print(build_cpu('INTEL', 2, 3.4))  # freq = 3.4


# ------------------------------------------------------------
# 8. CUIDADO CON LOS MUTABLES
# Una lista como valor por defecto se comparte entre llamadas.
# Solución: usar None y crear la lista dentro de la función.
# ------------------------------------------------------------
def buggy(arg, result=[]):  # MAL
    result.append(arg)
    print(result)


buggy('a')  # ['a']
buggy('b')  # ['a', 'b']  <- error inesperado


def nonbuggy(arg, result=None):  # BIEN
    if result is None:
        result = []
    result.append(arg)
    print(result)


nonbuggy('a')  # ['a']
nonbuggy('b')  # ['b']

# Tampoco es buena práctica modificar listas o diccionarios que
# llegan como argumento: mejor devolver un valor nuevo.


# ------------------------------------------------------------
# 9. *args: NÚMERO VARIABLE DE POSICIONALES
# Empaqueta los argumentos en una TUPLA.
# ------------------------------------------------------------
def _sum(*values):
    result = 0
    for value in values:  # values es una tupla
        result += value
    return result


print(_sum(4, 3, 2, 1))  # 10

nums = (4, 3, 2, 1)
print(_sum(*nums))  # * desempaqueta la tupla -> 10


# ------------------------------------------------------------
# 10. **kwargs: NÚMERO VARIABLE DE NOMINALES
# Empaqueta los argumentos en un DICCIONARIO.
# Por convención se llaman args y kwargs, pero no es obligatorio.
# ------------------------------------------------------------
def best_student(**marks):
    max_mark = -1
    for student, mark in marks.items():  # marks es un diccionario
        if mark > max_mark:
            max_mark = mark
            best = student
    return best


print(best_student(ana=8, antonio=6, inma=9))  # inma

notas = dict(ana=8, antonio=6, inma=9)
print(best_student(**notas))  # ** desempaqueta el diccionario


# ------------------------------------------------------------
# 11. FORZAR EL MODO DE PASO (nivel avanzado)
# "*" en la definición: lo de después debe pasarse POR NOMBRE.
# "/" en la definición: lo de antes debe pasarse POR POSICIÓN.
# ------------------------------------------------------------
def sum_power(a, b, *, power=False):  # power solo nominal
    if power:
        a **= 2
        b **= 2
    return a + b


print(sum_power(3, 4, power=True))  # 25
# sum_power(3, 4, True)                # TypeError


def sum_power(a, b, /, power=False):  # a y b solo posicionales
    if power:
        a **= 2
        b **= 2
    return a + b


print(sum_power(3, 4))  # 7
# sum_power(a=3, b=4)                  # TypeError


# ------------------------------------------------------------
# 12. FUNCIONES COMO PARÁMETROS (nivel avanzado)
# Las funciones son objetos: se pueden pasar como argumento
# a otras funciones.
# ------------------------------------------------------------
def success():
    print('Yeah!')


def doit(f):
    f()


doit(success)  # Yeah!
