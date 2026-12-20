# 16. Define una función contar_excusa(texto) que reciba un texto y devuelva cuántas veces aparecen
# palabras típicas de excusa: 'perro', 'ordenador', 'luz', 'internet'.
# No hace falta distinguir mayúsculas/minúsculas.


texto = (
    'Mi perro se comió el cable del ordenador y se fue la luz, sin internet. Perro malo'
)
cantidad = 0


def contar_excusa(texto: str):
    excusas = ['perro', 'ordenador', 'luz', 'internet']
    textoMinusculas = texto.lower()
    total = 0
    for palabra in excusas:
        total += textoMinusculas.count(palabra)
    return total


cantidad = contar_excusa(texto)
print(f'Palabras de excusa encontradas: {cantidad}')
