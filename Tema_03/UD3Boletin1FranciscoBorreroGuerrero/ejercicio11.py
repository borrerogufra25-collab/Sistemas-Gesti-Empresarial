# 11. Crea una función estado_bateria(porcentaje) que:
# - Devuelva "Perfecto" si porcentaje está entre 80 y 100.
# - Devuelva "Aceptable" entre 30 y 79.
# - Devuelva "Modo ahorro YA" entre 10 y 29.
# - Devuelva "Busca un enchufe" si es menor que 10.


def estado_bateria(porcentaje: int):
    if porcentaje >= 80 and porcentaje <= 100:
        return 'Perfecto'

    elif porcentaje >= 30 and porcentaje <= 79:
        return 'Aceptable'

    elif porcentaje >= 10 and porcentaje <= 29:
        return 'Modo ahorro YA'

    elif porcentaje >= 0 and porcentaje < 10:
        return 'Busca un enchufe'

    else:
        return 'Valor incorrecto'


print(estado_bateria(50))
