from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def crear_bd():
    conexion = sqlite3.connect("libros.db")
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS libros(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            autor TEXT,
            categoria TEXT
        )
    """)

    conexion.commit()
    conexion.close()


crear_bd()


@app.route("/")
def inicio():
    conexion = sqlite3.connect("libros.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM libros")
    libros = cursor.fetchall()

    conexion.close()

    return render_template("index.html", libros=libros)


@app.route("/agregar", methods=["GET", "POST"])
def agregar():

    if request.method == "POST":

        nombre = request.form["nombre"]
        autor = request.form["autor"]
        categoria = request.form["categoria"]

        conexion = sqlite3.connect("libros.db")
        cursor = conexion.cursor()

        cursor.execute(
            "INSERT INTO libros(nombre, autor, categoria) VALUES(?, ?, ?)",
            (nombre, autor, categoria)
        )

        conexion.commit()
        conexion.close()

        return redirect("/")

    return render_template("agregar.html")


@app.route("/buscar", methods=["GET", "POST"])
def buscar():

    libros = []

    if request.method == "POST":

        nombre = request.form["nombre"]

        conexion = sqlite3.connect("libros.db")
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT * FROM libros WHERE nombre LIKE ?",
            ("%" + nombre + "%",)
        )

        libros = cursor.fetchall()

        conexion.close()

    return render_template("buscar.html", libros=libros)


@app.route("/eliminar/<int:id>")
def eliminar(id):

    conexion = sqlite3.connect("libros.db")
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM libros WHERE id=?", (id,))

    conexion.commit()
    conexion.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)