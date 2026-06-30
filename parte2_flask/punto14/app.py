from flask import Flask, request

app = Flask(__name__)

@app.route("/usuario/<nombre>")
def usuario(nombre):
    return f"Hola {nombre}"

@app.route("/buscar")
def buscar():
    ciudad = request.args.get("ciudad")
    return f"Ciudad: {ciudad}"

if __name__ == "__main__":
    app.run(debug=True)