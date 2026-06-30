from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Bienvenido a mi aplicacion con Flask."

@app.route("/perfil")
def perfil():
    return "Esta es la pagina de perfil."

if __name__ == "__main__":
    app.run(debug=True)