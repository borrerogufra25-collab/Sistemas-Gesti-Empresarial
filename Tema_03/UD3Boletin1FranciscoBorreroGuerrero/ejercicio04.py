# 4 Escriba un programa que pida un número y dibuje dos cuadrados de ese número de estrellas en
# diagonal, como muestran los ejemplos siguientes:


num = 0


def dibujar_cuadrados(n: int):
    for i in range(n):
        print('* ' * n)
    for i in range(n):
        print(' ' * (n * 2) + '* ' * n)


num = int(input('Escriba un número entero positivo: '))
dibujar_cuadrados(num)
