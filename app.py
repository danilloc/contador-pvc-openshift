from flask import Flask
import os

app = Flask(__name__)
FILE = "/data/contador.txt"

@app.route("/")
def index():
    if not os.path.exists(FILE):
        with open(FILE, "w") as f:
            f.write("1")
        return "Iniciado com contador 1"

    with open(FILE, "r+") as f:
        count = int(f.read())
        count += 1
        f.seek(0)
        f.write(str(count))
        f.truncate()
    return f"Contador atual: {count}"


@app.route("/resetar")
def resetar():
    with open(FILE, "w") as f:
        f.write("1")
    return "Contador resetado para 2"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)