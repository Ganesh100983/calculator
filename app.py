from flask import Flask, request, jsonify

app = Flask(__name__)

def calculate(a, b, op):
    if op == 'add':
        return a + b
    if op == 'subtract':
        return a - b
    if op == 'multiply':
        return a * b
    if op == 'divide':
        if b == 0:
            raise ValueError('Division by zero')
        return a / b
    raise ValueError('Invalid operation')

@app.route('/calculate', methods=['GET'])
def calculate_endpoint():
    try:
        a = float(request.args.get('a', ''))
        b = float(request.args.get('b', ''))
        op = request.args.get('op', '')
        result = calculate(a, b, op)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
