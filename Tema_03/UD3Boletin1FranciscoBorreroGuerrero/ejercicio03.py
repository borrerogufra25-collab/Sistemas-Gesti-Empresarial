# 3 Escriba un programa que pregunte cuántos números se van a introducir, pida esos números, y muestre
# un mensaje cada vez que un número no sea mayor que el anterior.


introducir = 0
listaNumeros = []


def avisar_no_mayores(numeros: list):
    for i in range(1, len(numeros)):
        if numeros[i] <= numeros[i - 1]:
            print(
                f'El número {numeros[i]} no es mayor que el anterior ({numeros[i - 1]})'
            )


introducir = int(input('¿Cuántos números se van a introducir?\n'))

for i in range(introducir):
    listaNumeros.append(float(input('Dame un número: ')))

avisar_no_mayores(listaNumeros)
