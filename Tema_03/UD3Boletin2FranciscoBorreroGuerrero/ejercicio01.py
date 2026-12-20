# 1. Escribir una función que aplique un descuento a un precio y otra que aplique el IVA a un precio. Escribir
# una tercera función que reciba un diccionario con los precios y porcentajes de una cesta de la compra, y una
# de las funciones anteriores, y utilice la función pasada para aplicar los descuentos o el IVA a los productos de
# la cesta y devolver el precio final de la cesta

cesta = {10.20: 10, 342: 25.2, 645: 12.3, 12: 9.7, 29.3: 60.2}


def aplicarDescuento(precio: float, descuento: float):

    return precio - (precio * descuento / 100)


def aplicarIVA(precio: float, iva=21):

    return precio + (precio * iva / 100)


def precioFinal(cesta: dict, funcion=aplicarDescuento):

    precioFinal = 0
    precioConFuncion = 0

    for precio, porcentaje in cesta.items():
        precioConFuncion = funcion(precio, porcentaje)
        precioFinal = precioFinal + precioConFuncion

    return precioFinal


print(f'Precio final con descuento: {precioFinal(cesta):.2f}€')
print(f'Precio final con IVA: {precioFinal(cesta, aplicarIVA):.2f}€')
