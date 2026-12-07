# 1 Escriba un programa que pida un número. Después pregunte cuántos números se van a introducir, pida
# esos números, y escriba cuántos de esos números era mayor que el anterior.


num = 0.0
introducir = 0
listaNumeros = []
contador = 0


def num_mayor(primero: float, numeros: list):
    cuenta = 0
    anterior = primero
    for n in numeros:
        if n > anterior:
            cuenta += 1
        anterior = n
    return cuenta


num = float(input('Introduzca el primer número:\n'))
introducir = int(input('¿Cuántos números se van a introducir? '))

for i in range(introducir):
    listaNumeros.append(float(input('Dame un número: ')))

contador = num_mayor(num, listaNumeros)
print(f'{contador} números eran mayores que el anterior')
