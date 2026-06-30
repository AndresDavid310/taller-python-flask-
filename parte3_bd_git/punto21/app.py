import sqlite3

conexion = sqlite3.connect("estudiantes.db")

cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS estudiantes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    edad INTEGER
)
""")

cursor.execute(
    "INSERT INTO estudiantes(nombre, edad) VALUES(?, ?)",
    ("Andres", 17)
)

conexion.commit()

cursor.execute("SELECT * FROM estudiantes")

datos = cursor.fetchall()

print("Lista de estudiantes:")

for estudiante in datos:
    print(estudiante)

conexion.close()
