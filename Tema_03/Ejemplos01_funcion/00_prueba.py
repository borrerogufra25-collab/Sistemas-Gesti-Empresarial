def formatear_nombre(nombre):
    return nombre.strip().upper() + " (" + str(len(nombre.strip())) + " letras)"


def formatear_lista(nombres):
    resultado = []
    for nombre in nombres:
        resultado.append(formatear_nombre(nombre))
    return resultado


print(formatear_nombre("  ana "))
print(formatear_lista(["luis", "marta", "pedro"]))
