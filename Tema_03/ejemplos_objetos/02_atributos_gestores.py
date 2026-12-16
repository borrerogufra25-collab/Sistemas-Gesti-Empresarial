"""
APUNTES: ATRIBUTOS, MÉTODOS, MÉTODOS MÁGICOS Y GESTORES DE CONTEXTO
(Aprende Python, cap. 6.2.3 - 6.2.5)
===================================================================
Ejecuta el archivo entero para ver la salida de todos los ejemplos.
"""

from __future__ import annotations  # permite anotar con el nombre de la propia clase

from time import time

# ===========================================================================
# PARTE A. ATRIBUTOS
# ===========================================================================


# ---------------------------------------------------------------------------
# A1. PROPIEDADES (@property / @nombre.setter)
# ---------------------------------------------------------------------------
# Solución "pitónica" para controlar el acceso a atributos:
#   @property      -> getter (leer)
#   @name.setter   -> setter (escribir)
class Droid:
    def __init__(self, name: str):
        self.hidden_name = name

    @property
    def name(self) -> str:
        print("inside the getter")
        return self.hidden_name

    @name.setter
    def name(self, name: str) -> None:
        print("inside the setter")
        self.hidden_name = name


print("--- A1. Propiedades ---")
droid = Droid("N1-G3L")
print(droid.name)
droid.name = "Nigel"
print(droid.name)
# Aun así, .hidden_name sigue siendo accesible (Python confía en el programador)
droid.hidden_name = "waka-waka"
print(droid.name)


# ---------------------------------------------------------------------------
# A2. VALORES CALCULADOS
# ---------------------------------------------------------------------------
# Una propiedad sin setter es de solo lectura. Las propiedades NO reciben
# parámetros (si los necesitas, usa un método).
class AstromechDroid:
    def __init__(self, name: str, height: float):
        self.name = name
        self.height = height

    @property
    def periscope_height(self) -> float:
        return 0.3 * self.height


print("--- A2. Valores calculados ---")
droid = AstromechDroid("R2-D2", 1.05)
print(droid.periscope_height)  # 0.315 (se accede como atributo)
try:
    droid.periscope_height = 10
except AttributeError as e:
    print("AttributeError:", e)


# ---------------------------------------------------------------------------
# A3. CACHEANDO PROPIEDADES
# ---------------------------------------------------------------------------
# Si el cálculo es costoso, se guarda el resultado y se invalida la caché
# cuando cambia el dato del que depende.
class AstromechDroidCache:
    def __init__(self, name: str, height: float):
        self.name = name
        self.height = height  # llama al setter

    @property
    def height(self) -> float:
        return self._height

    @height.setter
    def height(self, height: float) -> None:
        self._height = height
        self._periscope_height = None  # invalidar caché

    @property
    def periscope_height(self) -> float:
        if self._periscope_height is None:
            print("Calculating periscope height...")
            self._periscope_height = 0.3 * self.height
        return self._periscope_height


print("--- A3. Caché ---")
droid = AstromechDroidCache("R2-D2", 1.05)
print(droid.periscope_height)  # calcula
print(droid.periscope_height)  # cacheado
droid.height = 1.15
print(droid.periscope_height)  # recalcula
print(droid.periscope_height)  # cacheado


# ---------------------------------------------------------------------------
# A4. OCULTANDO ATRIBUTOS (name mangling)
# ---------------------------------------------------------------------------
# Un nombre que empieza por __ "se oculta"... pero Python solo le añade el
# prefijo _NombreClase, así que se puede seguir accediendo.
class Droid:
    def __init__(self, name: str):
        self.__name = name


print("--- A4. Name mangling ---")
droid = Droid("BC-44")
try:
    droid.__name
except AttributeError as e:
    print("AttributeError:", e)
print(droid._Droid__name)  # BC-44


# ---------------------------------------------------------------------------
# A5. ATRIBUTOS DE CLASE
# ---------------------------------------------------------------------------
# Compartidos por todas las instancias.
#   - Modificar desde un OBJETO  -> solo cambia en ese objeto.
#   - Modificar desde la CLASE   -> cambia en todos los objetos (pasados y futuros).
class Droid:
    obeys_owner = True


print("--- A5. Atributos de clase ---")
good_droid = Droid()
t1000 = Droid()
t1000.obeys_owner = False
print(good_droid.obeys_owner, t1000.obeys_owner, Droid.obeys_owner)  # True False True

droid1, droid2 = Droid(), Droid()
Droid.obeys_owner = False  # cambia pasado y futuro
droid3 = Droid()
print(droid1.obeys_owner, droid2.obeys_owner, droid3.obeys_owner)  # False False False


# ===========================================================================
# PARTE B. MÉTODOS
# ===========================================================================


# ---------------------------------------------------------------------------
# B1. MÉTODOS DE INSTANCIA  (primer parámetro: self)
# ---------------------------------------------------------------------------
class Droid:
    def __init__(self, name: str):
        self.name = name
        self.covered_distance = 0

    def move_up(self, steps: int) -> None:
        self.covered_distance += steps
        print(f"Moving {steps} steps")


print("--- B1. Método de instancia ---")
droid = Droid("C1-10P")
droid.move_up(10)

# Propiedades vs métodos: si hace falta pasar parámetros -> método.
# Si solo implica acceso a datos y es rápido -> propiedad.
# Si implica una acción o requiere mucho tiempo -> método.


# ---------------------------------------------------------------------------
# B2. MÉTODOS DE CLASE  (@classmethod, primer parámetro: cls)
# ---------------------------------------------------------------------------
class Droid:
    count = 0

    def __init__(self):
        Droid.count += 1

    @classmethod
    def total_droids(cls) -> None:
        print(f"{cls.count} droids built so far!")


print("--- B2. Método de clase ---")
Droid(), Droid(), Droid()
Droid.total_droids()  # 3 droids built so far!


# ---------------------------------------------------------------------------
# B3. MÉTODOS ESTÁTICOS  (@staticmethod, sin parámetro especial)
# ---------------------------------------------------------------------------
# No deberían modificar ni el objeto ni la clase.
class Droid:
    @staticmethod
    def get_droids_categories() -> tuple[str, ...]:
        return ("Messenger", "Astromech", "Power", "Protocol")


print("--- B3. Método estático ---")
print(Droid.get_droids_categories())


# ---------------------------------------------------------------------------
# B4. MÉTODOS DECORADOS
# ---------------------------------------------------------------------------
# El decorador puede ir dentro de la clase (como método estático) por
# encapsulamiento. Ojo: el wrapper recibe `self` y llama a method(self, ...).
class Droid:
    @staticmethod
    def audit(method):
        def wrapper(self, *args, **kwargs):
            print(f"Droid {self.name} running {method.__name__}")
            return method(self, *args, **kwargs)

        return wrapper

    def __init__(self, name: str):
        self.name = name
        self.pos = [0, 0]

    @audit
    def move(self, x: int, y: int):
        self.pos[0] += x
        self.pos[1] += y

    @audit
    def reset(self):
        self.pos = [0, 0]


print("--- B4. Métodos decorados ---")
droid = Droid("B1")
droid.move(1, 1)
droid.reset()
# NOTA: dentro de la clase, `@audit` funciona porque en el momento de decorar
# `audit` aún es el staticmethod; en Python >= 3.10 los staticmethod son
# invocables. En versiones anteriores habría que sacarlo de la clase.


# ===========================================================================
# PARTE C. MÉTODOS MÁGICOS (dunder-methods)  [nivel avanzado]
# ===========================================================================
# Empiezan y terminan por __ . Se "disparan" de forma transparente al usar
# ciertos operadores/estructuras del lenguaje (p. ej. == llama a __eq__).
#
#   Comparación: __eq__ (==) __ne__ (!=) __lt__ (<) __gt__ (>) __le__ (<=) __ge__ (>=)
#   Matemáticos: __add__ (+) __sub__ (-) __mul__ (*) __floordiv__ (//)
#                __truediv__ (/) __mod__ (%) __pow__ (**)


# ---------------------------------------------------------------------------
# C1. __eq__
# ---------------------------------------------------------------------------
# Dos droides son iguales si su nombre es igual (sin importar el nº de serie).
class Droid:
    def __init__(self, name: str, serial_number: int):
        self.name = name
        self.serial_number = serial_number

    def __eq__(self, other: object) -> bool:
        # Contemplamos objetos de otro tipo (el libro lo corrige así; ojo: en
        # su versión final usa `droid.name`, debería ser `other.name`).
        if isinstance(other, Droid):
            return self.name == other.name
        return False


print("--- C1. __eq__ ---")
droid1 = Droid("C-3PO", 43974973242)
droid2 = Droid("C-3PO", 85094905984)
print(droid1 == droid2)  # True (llamada implícita a __eq__)
print(droid1.__eq__(droid2))  # True
print(droid1 == "C-3PO")  # False (no es un Droid)


# ---------------------------------------------------------------------------
# C2. __add__ y sobrecarga de operadores
# ---------------------------------------------------------------------------
# Debe devolver un objeto de la propia clase. Parámetro por convención: other.
# Python no tiene sobrecarga de funciones, pero se simula con isinstance().
class Droid:
    def __init__(self, name: str, power: int):
        self.name = name
        self.power = power

    def __add__(self, other: Droid | int) -> Droid:
        if isinstance(other, Droid):
            new_name = self.name + "-" + other.name
            new_power = self.power + other.power
        elif isinstance(other, int):
            new_name = self.name
            new_power = self.power + other
        else:
            return NotImplemented
        return Droid(new_name, new_power)


print("--- C2. __add__ ---")
droid1 = Droid("C3PO", 45)
droid2 = Droid("R2D2", 91)
droid3 = droid1 + droid2
print(f"Fusion droid: {droid3.name} with power {droid3.power}")  # C3PO-R2D2 / 136
powerful = Droid("L3-37", 75) + 25
print(powerful.power)  # 100


# ---------------------------------------------------------------------------
# C3. __str__ y __repr__
# ---------------------------------------------------------------------------
#   __str__  -> representación para el USUARIO (print, str, f-strings).
#   __repr__ -> representación para el DESARROLLADOR (intérprete interactivo);
#               se usa por defecto si no existe __str__.
class Droid:
    def __init__(self, name: str, serial_number: int):
        self.name = name
        self.serial_number = serial_number

    def __str__(self) -> str:
        return f'Droid "{self.name}" serial-no {self.serial_number}'

    def __repr__(self) -> str:
        return f"[Droid] '{self.name}' @ {hex(id(self))}"


print("--- C3. __str__ / __repr__ ---")
droid = Droid("K-2SO", 8403898409432)
print(droid)  # __str__
print(str(droid))
print(f"Droid -> {droid}")
print(repr(droid))  # __repr__


# ---------------------------------------------------------------------------
# C4. EJERCICIO DEL LIBRO: clase Fraction
# ---------------------------------------------------------------------------
class Fraction:
    def __init__(self, num: int, den: int):
        g = Fraction.gcd(abs(num), abs(den))
        if den < 0:  # el signo siempre en el numerador
            num, den = -num, -den
        self.num = num // g
        self.den = den // g

    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Algoritmo de Euclides para el máximo común divisor."""
        while b > 0:
            a, b = b, a % b
        return a

    def __add__(self, other: Fraction) -> Fraction:
        return Fraction(
            self.num * other.den + other.num * self.den, self.den * other.den
        )

    def __sub__(self, other: Fraction) -> Fraction:
        return Fraction(
            self.num * other.den - other.num * self.den, self.den * other.den
        )

    def __mul__(self, other: Fraction) -> Fraction:
        return Fraction(self.num * other.num, self.den * other.den)

    def __truediv__(self, other: Fraction) -> Fraction:
        return Fraction(self.num * other.den, self.den * other.num)

    def __str__(self) -> str:
        return f"{self.num}/{self.den}"


print("--- C4. Fraction ---")
a, b = Fraction(25, 30), Fraction(40, 45)
print(a + b)  # 31/18
print(a - b)  # -1/18
print(a * b)  # 20/27
print(a / b)  # 15/16


# ===========================================================================
# PARTE D. GESTORES DE CONTEXTO (with)
# ===========================================================================
# Permiten ejecutar acciones al ENTRAR y al SALIR de un bloque de código.
#   __enter__() -> al entrar al contexto
#   __exit__(exc_type, exc_value, exc_traceback) -> al salir (también si hay
#   excepción; los 3 parámetros describen esa excepción)


# ---------------------------------------------------------------------------
# D1. Timer: mide tiempos de ejecución
# ---------------------------------------------------------------------------
class Timer:
    def __enter__(self):
        self.start = time()

    def __exit__(self, exc_type, exc_value, exc_traceback):
        self.end = time()
        print(f"Execution time (seconds): {self.end - self.start:.5f}")


print("--- D1. Timer ---")
with Timer():
    for _ in range(1_000_000):
        x = 2**20

with Timer():
    x = 0
    for _ in range(1_000_000):
        x += 2**20


# ---------------------------------------------------------------------------
# D2. FrozenDroid: "congela" un droide y resetea su distancia al salir
# ---------------------------------------------------------------------------
class Droid:
    def __init__(self, name: str):
        self.name = name
        self.covered_distance = 0

    def move_up(self, steps: int) -> None:
        self.covered_distance += steps
        print(f"Moving {steps} steps")


class FrozenDroid:  # gestor de contexto
    # En el libro __enter__ recibe `name`, pero `with FrozenDroid()` no puede
    # pasarlo a __enter__; lo correcto es recibirlo en __init__.
    def __init__(self, name: str = "Droid"):
        self.name = name

    def __enter__(self):
        self.droid = Droid(self.name)
        return self.droid  # lo que se asigna con `as`

    def __exit__(self, *err):
        self.droid.covered_distance = 0


print("--- D2. FrozenDroid ---")
with FrozenDroid() as droid:
    droid.move_up(10)
    droid.move_up(20)
    droid.move_up(30)
    print(droid.covered_distance)  # 60
print(droid.covered_distance)  # 0 -> distancia reseteada


# ===========================================================================
# PARTE E. HERENCIA (introducción, nivel intermedio)
# ===========================================================================
# Construir una clase nueva a partir de otra existente, añadiendo o
# modificando aspectos. La clase derivada usa automáticamente todo el código
# de la clase base. (El PDF termina aquí; ejemplo mínimo:)
class Animal:
    def hablar(self):
        return "..."


class Perro(Animal):  # hereda de Animal
    def hablar(self):  # y modifica un comportamiento
        return "Guau"


print("--- E. Herencia ---")
print(Animal().hablar(), Perro().hablar())
