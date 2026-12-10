# 12. Escribe una función contador_likes(*likes_por_dia) que reciba un número variable de enteros (likes
# de cada día) y devuelva: (Si no lo sabes, busca qué significa el asterisco como parte del parámetro de
# una función en Python)
# - El total de likes.
# - La media de likes.
# - El día con más likes (posición empezando en 1).


lista = [100, 200, 300, 400, 500]


def contador_likes(*likes_por_dia: list):
    if not likes_por_dia:
        return (0, 0, None)

    total = sum(likes_por_dia)
    media = total / len(likes_por_dia)
    maximo = likes_por_dia.index(max(likes_por_dia)) + 1

    return (total, media, maximo)


print(contador_likes(*lista))
