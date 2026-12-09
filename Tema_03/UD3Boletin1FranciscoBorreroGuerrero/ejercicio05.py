# 5 Escriba un programa que pida dos números (m y n) y que escriba n segmentos de m estrellas
# separados por m espacios, como muestran los ejemplos siguientes:


m = 0
n = 0


def dibujar_segmentos(tamanio: int, segmentos: int):
    for i in range(segmentos):
        print('* ' * tamanio + ' ' * tamanio, end='')
    print()


m = int(input('Escriba el tamaño del segmento: '))
n = int(input('Escriba el número de segmentos: '))
dibujar_segmentos(m, n)
