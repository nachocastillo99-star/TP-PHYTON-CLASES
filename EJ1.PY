class Persona:
    def __init__(self, nombre, edad):  # A
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):  # B
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")

# C - Instanciamos dos objetos
persona1 = Persona("Juan", 25)
persona2 = Persona("Lucía", 30)

persona1.presentarse()
persona2.presentarse()
