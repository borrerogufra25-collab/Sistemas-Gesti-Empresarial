# 2 Escriba un programa que pida tres números enteros distintos y que escriba una lista que empiece por
# el más pequeño y termine en el más grande.


a = 0
b = 0
c = 0
listaOrdenada = []


def ordenar_tres(x: int, y: int, z: int):
    lista = [x, y, z]
    lista.sort()
    return lista


a = int(input('Introduzca el primer número:\n'))
b = int(input('Introduzca el segundo número (distinto): '))
c = int(input('Introduzca el tercer número (distinto): '))

if a == b or a == c or b == c:
    print('Los números tienen que ser distintos')
else:
    listaOrdenada = ordenar_tres(a, b, c)
    print(f'Lista ordenada: {listaOrdenada}')
