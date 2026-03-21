from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    data = request.get_json()
    tipo = data.get('tipo')
    valor = data.get('valor')
    direccion = data.get('direccion')

    try:
        valor = float(valor)
    except (TypeError, ValueError):
        return jsonify({'error': 'Valor inválido'}), 400

    resultado = None

    if tipo == 'temperatura':
        if direccion == 'C_a_F':
            resultado = (valor * 9/5) + 32
            unidad = '°F'
        elif direccion == 'F_a_C':
            resultado = (valor - 32) * 5/9
            unidad = '°C'
    elif tipo == 'distancia':
        if direccion == 'KM_a_MI':
            resultado = valor * 0.621371
            unidad = 'mi'
        elif direccion == 'MI_a_KM':
            resultado = valor * 1.60934
            unidad = 'km'

    if resultado is None:
        return jsonify({'error': 'Conversión no válida'}), 400

    return jsonify({'resultado': round(resultado, 4), 'unidad': unidad})

if __name__ == '__main__':
    app.run(debug=True)
