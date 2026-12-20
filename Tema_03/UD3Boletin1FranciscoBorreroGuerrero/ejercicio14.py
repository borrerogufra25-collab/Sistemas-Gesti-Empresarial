# 14. Escribe una función total_compra(lista_productos, iva=21) donde lista_productos es una lista de
# precios (floats).
# La función devuelve el total con IVA incluido.
# Si la lista está vacía, devuelve 0.


precios = [10.0, 5.5, 20.0]
total = 0


def total_compra(lista_productos: list, iva: int = 21):
    if len(lista_productos) == 0:
        return 0
    subtotal = sum(lista_productos)
    return subtotal * (1 + iva / 100)


total = total_compra(precios)
print(f'Total con IVA del 21%: {total:.2f}')
total = total_compra(precios, 10)
print(f'Total con IVA del 10%: {total:.2f}')
print(f'Lista vacía: {total_compra([])}')
