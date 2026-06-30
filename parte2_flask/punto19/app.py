from flask import Flask, session

app = Flask(__name__)

app.secret_key = "12345"

@app.route("/")
def inicio():
    session["usuario"] = "Andres"
    return "Sesion iniciada."

@app.route("/perfil")
def perfil():
    usuario = session.get("usuario", "Invitado")
    return f"Hola {usuario}"

if __name__ == "__main__":
    app.run(debug=True)