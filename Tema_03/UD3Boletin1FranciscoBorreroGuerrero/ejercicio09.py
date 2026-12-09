# 9 Define una función mas_procrastina(diccionario_horas) que reciba un diccionario con pares {nombre:
# horas_procrastinando} y devuelva el nombre de la persona que más horas ha procrastinado.
# Si el diccionario está vacío, devuelve None.


horasProcrastinando = {'Ana': 10, 'Luis': 25, 'Marta': 18}
ganador = None


def mas_procrastina(diccionario_horas: dict):
    if len(diccionario_horas) == 0:
        return None
    mejorNombre = None
    mejorHoras = -1
    for nombre in diccionario_horas:
        if diccionario_horas[nombre] > mejorHoras:
            mejorHoras = diccionario_horas[nombre]
            mejorNombre = nombre
    return mejorNombre


ganador = mas_procrastina(horasProcrastinando)
print(f'Quien más procrastina: {ganador}')
print(f'Diccionario vacío: {mas_procrastina({})}')
