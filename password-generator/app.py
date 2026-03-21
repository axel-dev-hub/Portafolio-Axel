from flask import Flask, render_template, request, jsonify
import random
import string

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    length = int(data.get('length', 16))
    use_upper = data.get('uppercase', True)
    use_digits = data.get('digits', True)
    use_symbols = data.get('symbols', True)

    # Validar longitud
    if length < 4:
        length = 4
    if length > 128:
        length = 128

    chars = string.ascii_lowercase
    required = [random.choice(string.ascii_lowercase)]

    if use_upper:
        chars += string.ascii_uppercase
        required.append(random.choice(string.ascii_uppercase))
    if use_digits:
        chars += string.digits
        required.append(random.choice(string.digits))
    if use_symbols:
        chars += string.punctuation
        required.append(random.choice(string.punctuation))

    remaining = [random.choice(chars) for _ in range(length - len(required))]
    password_list = required + remaining
    random.shuffle(password_list)
    password = ''.join(password_list)

    # Calcular fuerza
    entropy = length * (
        26 * (1 if use_upper else 0) +
        26 +
        (10 if use_digits else 0) +
        (32 if use_symbols else 0)
    )
    if length < 8:
        strength = "Débil"
        strength_level = 1
    elif length < 12:
        strength = "Moderada"
        strength_level = 2
    elif length < 16:
        strength = "Fuerte"
        strength_level = 3
    else:
        strength = "Muy Fuerte"
        strength_level = 4

    return jsonify({
        'password': password,
        'strength': strength,
        'strength_level': strength_level,
        'length': length
    })

if __name__ == '__main__':
    app.run(debug=True)
