from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Bienvenido."

@app.errorhandler(404)
def error_404(error):
    return render_template("e404.html"), 404

@app.errorhandler(500)
def error_500(error):
    return render_template("e500.html"), 500

if __name__ == "__main__":
    app.run(debug=True)