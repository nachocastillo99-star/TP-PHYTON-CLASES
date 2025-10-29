class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura

    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)

# C - Instanciamos un objeto
rect = Rectangulo(5, 3)

print("Área:", rect.calcular_area())
print("Perímetro:", rect.calcular_perimetro())
