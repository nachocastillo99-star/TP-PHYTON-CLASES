class Mascota:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie

    def __del__(self):
        print(f"La mascota {self.nombre} ha sido eliminada de la memoria.")

# B
mascota1 = Mascota("Toby", "Perro")
mascota2 = Mascota("Michi", "Gato")

del mascota1
del mascota2
