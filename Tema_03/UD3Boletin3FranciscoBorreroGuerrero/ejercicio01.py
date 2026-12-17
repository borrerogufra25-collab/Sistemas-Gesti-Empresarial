# mezcle estas dos grandes pasiones que calcule las calorías de yogures. Sabemos que un yogur normal,
# caracterizado por su sabor, marca, tamaño y si es con trocitos, siempre tiene 120.5 calorías por cada 100 ml.
# Crea un método que calcule las calorías dependiendo del tamaño.
# Por otro lado, sabemos que hay yogures desnatados donde las calorías se calculan como un porcentaje de las
# de un yogur normal, es decir, 30 % menos de calorías, por ejemplo. También hay algo parecido llamados
# postres de proteínas que tienen las mismas calorías de uno normal más una cantidad concreta por la parte
# proteica.
# Crea una clase para contar calorías con métodos para contar las calorías de un yogur pasado como parámetro,
# otro para calcular las calorías de un conjunto de yogures (a veces por la noche me como 3 seguidos) y otro que
# calcule solo las calorías aportadas por uno de los tipos.
# Prueba todo en una clase principal donde se lean los datos de los parámetros por teclado.


class Yogur:

    calorias_por_100 = 120.5

    def __init__(self, sabor: str, marca: str, tam: float, trocitos: bool):
        self.sabor = sabor
        self.marca = marca
        self.tam = tam
        self.trocitos = trocitos

    def calcular_calorias(self):

        return self.tam * self.calorias_por_100 / 100


class YogurDesnatado(Yogur):

    def __init__(
        self,
        sabor: str,
        marca: str,
        tam: float,
        trocitos: bool,
        porcentaje_reduccion: float,
    ):
        self.porcentaje_reduccion = porcentaje_reduccion

        super().__init__(sabor, marca, tam, trocitos)

    def calcular_calorias(self):
        return super().calcular_calorias() - (
            super().calcular_calorias() * self.porcentaje_reduccion / 100
        )


class PostreProteina(Yogur):

    def __init__(
        self, sabor: str, marca: str, tam: float, trocitos: bool, cantidad: float
    ):

        self.cantidad = cantidad
        super().__init__(sabor, marca, tam, trocitos)

    def calcular_calorias(self):
        return super().calcular_calorias() + self.cantidad
