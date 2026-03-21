from flask import Flask, render_template, request, session, jsonify
import random

app = Flask(__name__)
app.secret_key = "supersecretkey_adivina"

@app.route("/")
def index():
    session["numero"] = random.randint(1, 100)
    session["intentos"] = 0
    session["max_intentos"] = 10
    return render_template("index.html")

@app.route("/adivinar", methods=["POST"])
def adivinar():
    data = request.get_json()
    intento = int(data.get("numero", 0))
    
    numero_secreto = session.get("numero")
    session["intentos"] = session.get("intentos", 0) + 1
    intentos = session["intentos"]
    max_intentos = session["max_intentos"]
    restantes = max_intentos - intentos

    if intento == numero_secreto:
        return jsonify({
            "resultado": "ganaste",
            "mensaje": f"¡Correcto! Era el {numero_secreto}",
            "intentos": intentos,
            "restantes": 0
        })
    elif restantes <= 0:
        return jsonify({
            "resultado": "perdiste",
            "mensaje": f"¡Se acabaron los intentos! Era el {numero_secreto}",
            "intentos": intentos,
            "restantes": 0
        })
    elif intento < numero_secreto:
        pista = "🔥 ¡Más alto!" if numero_secreto - intento <= 10 else "⬆️ Sube más"
        return jsonify({
            "resultado": "pista",
            "mensaje": pista,
            "intentos": intentos,
            "restantes": restantes
        })
    else:
        pista = "🧊 ¡Más bajo!" if intento - numero_secreto <= 10 else "⬇️ Baja más"
        return jsonify({
            "resultado": "pista",
            "mensaje": pista,
            "intentos": intentos,
            "restantes": restantes
        })

@app.route("/reiniciar", methods=["POST"])
def reiniciar():
    session["numero"] = random.randint(1, 100)
    session["intentos"] = 0
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(debug=True)
