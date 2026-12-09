# 8 Crea una función maraton_series(horas) que reciba un número de horas vistas de series y devuelva
# una tupla con (dias, horas_restantes).
# Ejemplo: 27 horas → (1, 3).


horas = 27
resultado = ()


def maraton_series(horas: int):
    dias = horas // 24
    horas_restantes = horas % 24
    return (dias, horas_restantes)


resultado = maraton_series(horas)
print(f'{horas} horas → {resultado}')
