# 6 Escribe una función filtrar_calorias (lista_comidas, max_calorias) que reciba una lista de tuplas
# (nombre_comida, calorías) y devuelva una nueva lista solo con las comidas cuya cantidad de calorías
# sea menor o igual que max_calorias. Si la lista está vacía, devuelve una lista vacía.


comidas = [('Ensalada', 150), ('Hamburguesa', 650), ('Yogur', 90), ('Pizza', 800)]
maxCalorias = 200
resultado = []


def filtrar_calorias(lista_comidas: list, max_calorias: int):
    filtradas = []
    for comida in lista_comidas:
        if comida[1] <= max_calorias:
            filtradas.append(comida)
    return filtradas


resultado = filtrar_calorias(comidas, maxCalorias)
print(f'Comidas con {maxCalorias} calorías o menos: {resultado}')
print(f'Lista vacía: {filtrar_calorias([], maxCalorias)}')
