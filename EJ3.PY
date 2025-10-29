class Auto:
    ruedas = 4  # Atributo de clase

    def __init__(self, modelo, color):
        self.modelo = modelo
        self.color = color

    def mostrar_datos(self):
        print(f"Modelo: {self.modelo} - Color: {self.color} - Ruedas: {Auto.ruedas}")

# B y C
auto1 = Auto("Ford Fiesta", "Rojo")
auto2 = Auto("Chevrolet Onix", "Negro")
auto3 = Auto("Peugeot 208", "Blanco")

auto1.mostrar_datos()
auto2.mostrar_datos()
auto3.mostrar_datos()
