from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Pagina principal."

@app.route("/acerca")
def acerca():
    return "Esta es la pagina Acerca de."

if __name__ == "__main__":
    app.run(debug=True)