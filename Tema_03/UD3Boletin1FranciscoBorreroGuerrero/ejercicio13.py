# 13. Crea una función es_spam(asunto, *palabras_prohibidas) que devuelva True si en el asunto aparece
# alguna de las palabras prohibidas (ignorando mayúsculas/minúsculas), y False en caso contrario.


def es_span(asunto: str, *palabras_prohibidas: str):

    if palabras_prohibidas in asunto:
        True
    else:
        False
