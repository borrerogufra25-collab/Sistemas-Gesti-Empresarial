# 15. Implementa agregar_tarea (agenda, descripcion, prioridad=3) donde:
# - agenda es una lista de diccionarios con claves 'descripcion' y 'prioridad'.
# - La función añade una nueva tarea con la prioridad indicada (1 muy alta, 5 muy baja) y devuelve la
# agenda ordenada de menor a mayor prioridad.


agenda = [
    {'descripcion': 'Entregar boletín', 'prioridad': 1},
    {'descripcion': 'Ver series', 'prioridad': 5},
]


def agregar_tarea(agenda: list, descripcion: str, prioridad: int = 3):
    agenda.append({'descripcion': descripcion, 'prioridad': prioridad})
    agenda.sort(key=lambda tarea: tarea['prioridad'])
    return agenda


agenda = agregar_tarea(agenda, 'Hacer la compra')
agenda = agregar_tarea(agenda, 'Estudiar Python', 2)
for tarea in agenda:
    print(f"{tarea['prioridad']} - {tarea['descripcion']}")
