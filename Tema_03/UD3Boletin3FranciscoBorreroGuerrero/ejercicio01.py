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


class yogures:

    def __init__(self, sabor: str, marca: str, tam: float, trocitos: bool):
        self.sabor = sabor
        self.marca = marca
        self.tam = tam
        self.trocitos = trocitos

    def calcular_calorias(self, calorias=120.5):

        return self.tam * calorias / 100
