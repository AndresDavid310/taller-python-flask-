from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api/estudiante")
def estudiante():
    datos = {
        "nombre": "Andres",
        "edad": 17,
        "curso": "Python y Flask"
    }

    return jsonify(datos)

if __name__ == "__main__":
    app.run(debug=True)