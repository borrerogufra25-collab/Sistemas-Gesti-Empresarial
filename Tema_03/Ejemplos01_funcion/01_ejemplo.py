# Haz una pregunta tipo test con 4 respuestas posibles indicando la correcta


def saludar():
    print('Hola mundo')


saludar()


# Retornar un valor
# Las funciones pueden retornar (o «devolver») un valor.
def uno():
    return 1


uno()


# 1. Una función donde se pasen parámetros, haga algo y devuelva algo
def sumar(num1, num2):
    return num1 + num2


print('Primera función:', sumar(2, 3))


# 2. Una función donde se pasen parámetros, haga algo y no devuelva nada
def media(num1, num2):
    resultado = (num1 + num2) / 2
    print('Segunda función (media):', resultado)


media(4, 8)


# 3. Una función donde NO se le pase nada, haga algo y devuelva algo
def saludo():
    mensaje = '¡Hola desde la tercera función!'
    return mensaje


print('Tercera función:', saludo())
