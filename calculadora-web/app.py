from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calcular", methods=["POST"])
def calcular():
    data = request.get_json()
    a        = data.get("a")
    b        = data.get("b")
    operador = data.get("operador")

    try:
        a = float(a)
        b = float(b)
    except (TypeError, ValueError):
        return jsonify({"error": "Números inválidos"}), 400

    if operador == "+":
        resultado = a + b
    elif operador == "-":
        resultado = a - b
    elif operador == "*":
        resultado = a * b
    elif operador == "/":
        if b == 0:
            return jsonify({"error": "No se puede dividir entre cero"}), 400
        resultado = a / b
    else:
        return jsonify({"error": "Operador no válido"}), 400

    # Devolver entero si no hay decimales significativos
    if resultado == int(resultado):
        resultado = int(resultado)
    else:
        resultado = round(resultado, 10)

    return jsonify({"resultado": resultado})


if __name__ == "__main__":
    app.run(debug=True)
