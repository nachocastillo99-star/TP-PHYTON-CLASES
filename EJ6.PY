class Dueño:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

class Perro:
    def __init__(self, nombre, dueño):
        self.nombre = nombre
        self.dueño = dueño  # Dueño es un objeto

    def presentar_perro(self):
        print(f"El perro {self.nombre} pertenece a {self.dueño.nombre}.")

# D
dueño1 = Dueño("Carlos", 40)
perro1 = Perro("Rex", dueño1)

perro1.presentar_perro()
