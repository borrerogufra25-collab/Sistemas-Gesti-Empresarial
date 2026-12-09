# 7 Implementa una función modo_avion(texto, activar=True) que reciba una cadena y un booleano.
# - Si activar es True, devuelve la cadena "[MODO AVIÓN] " seguida del texto.
# - Si activar es False, devuelve solo el texto original.


texto = 'Sin cobertura'
resultado = ''


def modo_avion(texto: str, activar: bool = True):
    if activar:
        return '[MODO AVIÓN] ' + texto
    return texto


resultado = modo_avion(texto)
print(resultado)
resultado = modo_avion(texto, False)
print(resultado)
