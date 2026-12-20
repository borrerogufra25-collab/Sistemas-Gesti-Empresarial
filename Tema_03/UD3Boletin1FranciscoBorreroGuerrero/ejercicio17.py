# 17. Escribe una función normalizar_usuario(nombre) que:
# - Elimine espacios al principio y final.
# - Reemplace los espacios intermedios por guiones bajos.
# - Convierta todo a minúsculas.
# Ejemplo: ' Juan Pérez López ' → 'juan_pérez_lópez'.


def normalizar_usuario(nombre: str):
    nombre = nombre.strip()
    nombre = nombre.replace(" ", "_")
    nombre = nombre.lower()
    return nombre


print(normalizar_usuario(' Juan Pérez López '))
