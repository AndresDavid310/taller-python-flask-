#EJEMPLO FUNCIONAL PUNTO 7

try:
    numero = int(input("Ingrese un número: "))
    print(f"El número es {numero}.")

except ValueError:
    print("Error: debe ingresar solo números.")

finally:
    print("Fin del programa.")