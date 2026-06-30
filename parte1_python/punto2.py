# EJEMPLO FUNCIONAL PARTE 2

nota = 4.2

if nota >= 4.5:
    print(f"Excelente, tu nota es {nota}")    #Si esta no se cumple pasa a la sigueinte
elif nota >= 3.0:
    print(f"Aprobado, tu nota es {nota}")     #Si esta tampoco se cumple sigue la ultima
else:
    print(f"Reprobado, tu nota es {nota}")    #y por ultimo si ninguna de las anteriores se cumple se ejecuta esta     