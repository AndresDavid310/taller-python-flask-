from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Bienvenido."

@app.route("/ir")
def ir():
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(debug=True)