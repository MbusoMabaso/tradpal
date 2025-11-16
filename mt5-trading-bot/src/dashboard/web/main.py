from flask import Flask, render_template, request, jsonify
from src.dashboard.api import API

app = Flask(__name__)
api = API()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/assets', methods=['GET'])
def get_assets():
    assets = api.get_assets()
    return jsonify(assets)

@app.route('/api/trade', methods=['POST'])
def execute_trade():
    data = request.json
    result = api.execute_trade(data['symbol'], data['action'], data['volume'])
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)