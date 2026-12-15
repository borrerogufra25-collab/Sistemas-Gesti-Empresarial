"""
APUNTES: OBJETOS Y CLASES (Aprende Python, cap. 6.2)
====================================================
Programación orientada a objetos (POO / OOP): intro, clases, objetos,
métodos, atributos, __init__ y acceso directo.
Ejecuta el archivo entero para ver la salida de todos los ejemplos.
"""

# ---------------------------------------------------------------------------
# 1. PROGRAMACIÓN ORIENTADA A OBJETOS
# ---------------------------------------------------------------------------
# En Python TODO es un objeto (números, funciones...).
# Beneficios de la POO:
#   - Encapsulamiento: empaquetar código en una unidad (objeto).
#   - Abstracción:     generalizar tipos de objetos mediante clases.
#   - Herencia:        reutilizar atributos y comportamientos de otra clase.
#   - Polimorfismo:    crear múltiples objetos a partir de un mismo código flexible.
#
# ¿Qué es un objeto? Una estructura de datos personalizada con:
#   Datos  -> variables -> ATRIBUTOS -> se identifican con SUSTANTIVOS
#   Código -> funciones -> MÉTODOS   -> se identifican con VERBOS
# Un objeto es una INSTANCIA única de una entidad (según los valores de sus
# atributos) e interactúa con otros objetos mediante sus métodos.
#
# ¿Qué es una clase? El MOLDE con el que se crean objetos. Al diseñarla,
# conviene aplicar el principio de responsabilidad única (SOLID): atributos y
# métodos enfocados a un objetivo único y bien definido.


# ---------------------------------------------------------------------------
# 2. CREANDO OBJETOS
# ---------------------------------------------------------------------------
# Se usa `class` + nombre. Convención (PEP8): CamelCase y en singular.
class StarWarsDroid:
    pass


c3po = StarWarsDroid()
r2d2 = StarWarsDroid()
bb8 = StarWarsDroid()

print("--- 2. Creando objetos ---")
print(type(c3po), type(r2d2), type(bb8))


# ---------------------------------------------------------------------------
# 3. AÑADIENDO MÉTODOS
# ---------------------------------------------------------------------------
# Método de instancia = función dentro de una clase, con un primer parámetro
# `self` que referencia a la instancia actual (nombre por convención).
class Droid:
    def switch_on(self):
        print("Hi! I'm a droid. Can I help you?")

    def switch_off(self):
        print("Bye! I'm going to sleep")


print("--- 3. Métodos ---")
k2so = Droid()
k2so.switch_on()
k2so.switch_off()


# ---------------------------------------------------------------------------
# 4. AÑADIENDO ATRIBUTOS
# ---------------------------------------------------------------------------
# Un atributo es una variable que vive dentro de un objeto. Para acceder a
# atributos/métodos del propio objeto SIEMPRE se usa `self`.
class Droid:  # redefinimos la clase con el atributo power_on
    def switch_on(self):
        self.power_on = True
        print("Hi! I'm a droid. Can I help you?")

    def switch_off(self):
        self.power_on = False
        print("Bye! I'm going to sleep")


print("--- 4. Atributos ---")
k2so = Droid()
k2so.switch_on()
print(k2so.power_on)  # True
k2so.switch_off()
print(k2so.power_on)  # False


# ---------------------------------------------------------------------------
# 5. INICIALIZACIÓN: __init__ (el "constructor")
# ---------------------------------------------------------------------------
# Se ejecuta automáticamente al crear una instancia.
class Droid:
    def __init__(self, name: str):
        self.name = name


print("--- 5. __init__ ---")
droid = Droid("BB-8")  # llamada implícita al constructor
print(droid.name)  # BB-8


# Sin `self` se crea una variable LOCAL, no un atributo (¡error típico!):
class DroidMal:
    def __init__(self, name: str):
        name = name  # No lo hagas!


droid_mal = DroidMal("BB-8")
try:
    droid_mal.name
except AttributeError as e:
    print("AttributeError:", e)


# ---------------------------------------------------------------------------
# 6. EJERCICIO DEL LIBRO: clase MobilePhone
# ---------------------------------------------------------------------------
class MobilePhone:
    def __init__(self, manufacturer: str, screen_size: float, num_cores: int):
        self.manufacturer = manufacturer
        self.screen_size = screen_size
        self.num_cores = num_cores
        self.apps: list[str] = []
        self.status = False  # False: apagado, True: encendido

    def power_on(self):
        self.status = True

    def power_off(self):
        self.status = False

    def install_app(self, *apps: str):
        """Instala una o varias apps (extensión propuesta en el libro).
        No instala las que ya existen."""
        for app in apps:
            if app not in self.apps:
                self.apps.append(app)

    def uninstall_app(self, app: str):
        """No borra la app si no existe."""
        if app in self.apps:
            self.apps.remove(app)


print("--- 6. MobilePhone ---")
phone = MobilePhone("Acme", 6.1, 8)
phone.power_on()
phone.install_app("WhatsApp", "Maps", "WhatsApp")  # el duplicado se ignora
phone.uninstall_app("Calculadora")  # no existe -> no pasa nada
print(phone.status, phone.apps)


# ---------------------------------------------------------------------------
# 7. ATRIBUTOS: ACCESO DIRECTO
# ---------------------------------------------------------------------------
# Los atributos son públicos: se pueden leer y modificar desde "fuera".
# Además, Python permite AÑADIR atributos dinámicamente tras crear el objeto.
class Droid:
    def __init__(self, name: str):
        self.name = name


print("--- 7. Acceso directo ---")
droid = Droid("C-3PO")
print(droid.name)
droid.name = "waka-waka"  # válido
droid.manufacturer = "Cybot Galactica"  # atributo nuevo, dinámico
droid.height = 1.77
print(droid.name, droid.manufacturer, droid.height)

# Nota: con objetos se usa obj.attribute; con diccionarios, d["attribute"].
