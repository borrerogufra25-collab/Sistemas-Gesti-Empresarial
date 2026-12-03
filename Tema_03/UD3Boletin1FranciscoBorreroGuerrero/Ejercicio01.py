# 1 Escriba un programa que pida un número. Después pregunte cuántos números se van a introducir, pida
# esos números, y escriba cuántos de esos números era mayor que el anterior.

num = 0.0
introducir = 0
listaNumberos = []


num = float(input('Introduzca el primer número:\n'))

introducir = int(input('¿Cuántos números se van a introducir?'))

for numRecibir in range(introducir):
    numRecibir = float(input('Dame un número'))
    listaNumberos.append(numRecibir)


def num_mayor(num = , introducir: int, numRecibir: float):

    for i in introducir:
        numRecibir = float(input(''))
