#EJEMPLO FUNCIONAL PUNTO 8

class Estudiante:

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")


estudiante_1 = Estudiante("Andres", 17)
estudiante_1.mostrar_datos()