from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/health')
def health():
    return jsonify(status='ok')

@app.route('/api/hello')
def hello():
    return jsonify(message='Hello from EC2!')

if __name__ == '__main__':
    # This block is only for local debugging
    app.run(host='0.0.0.0', port=5000, debug=False)