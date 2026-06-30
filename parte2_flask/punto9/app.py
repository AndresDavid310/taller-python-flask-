from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Buenos días, estrellitas, la tierra les dice hola jajajaja "

if __name__ == "__main__":
    app.run(debug=True)