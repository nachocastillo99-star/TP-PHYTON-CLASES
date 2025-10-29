class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def __str__(self):
        return f"Alumno: {self.nombre} - Nota: {self.nota}"

    def estado(self):
        if self.nota >= 6:
            print(f"{self.nombre} está Aprobado.")
        else:
            print(f"{self.nombre} está Desaprobado.")

# B y C
alumno1 = Alumno("Sofía", 8)
alumno2 = Alumno("Matías", 4)

print(alumno1)
print(alumno2)

alumno1.estado()
alumno2.estado()
