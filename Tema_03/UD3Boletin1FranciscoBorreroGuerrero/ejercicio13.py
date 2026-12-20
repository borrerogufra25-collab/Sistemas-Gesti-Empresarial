# 13. Crea una función es_spam(asunto, *palabras_prohibidas) que devuelva True si en el asunto aparece
# alguna de las palabras prohibidas (ignorando mayúsculas/minúsculas), y False en caso contrario.


def es_spam(asunto: str, *palabras_prohibidas: str):
    asunto = asunto.lower()
    for palabra in palabras_prohibidas:
        if palabra.lower() in asunto:
            return True
    return False


print(es_spam('Gana DINERO fácil', 'dinero', 'oferta'))
print(es_spam('Reunión de equipo', 'dinero', 'oferta'))
