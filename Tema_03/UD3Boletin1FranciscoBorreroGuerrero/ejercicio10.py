# 10 Implementa generar_password(base="1234", repeticiones=3) que devuelva una contraseña formada
# por la cadena base repetida el número de veces indicado y seguida de "!" al final.
# Ejemplo: generar_password("abc", 2) → "abcabc!".


password = ''


def generar_password(base: str = '1234', repeticiones: int = 3):
    return base * repeticiones + '!'


password = generar_password('abc', 2)
print(password)
password = generar_password()
print(password)
