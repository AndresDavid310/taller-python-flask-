#EJEMPLO FUNCIONAL PUNTO 6

with open("estudiantes.txt", "w") as archivo:
    archivo.write("Andres\n")      # Escribir datos
    archivo.write("Sofia\n")
    archivo.write("Camila\n")

with open("estudiantes.txt", "a") as archivo:
    archivo.write("Juan\n")        # Agregar un estudiante

with open("estudiantes.txt", "r") as archivo:
    print("Lista de estudiantes:")

    for linea in archivo:
        print(linea.strip())       # Leer línea por línea