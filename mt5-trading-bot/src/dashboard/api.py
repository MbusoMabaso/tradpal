from bot.mt5_client import MT5Client
from flask import Flask, jsonify, request

class API:
    def __init__(self, app: Flask):
        self.app = app
        self.client = MT5Client()

        @self.app.route('/api/assets', methods=['GET'])
        def get_assets():
            assets = self.client.get_available_assets()
            return jsonify(assets)

        @self.app.route('/api/trade_status', methods=['GET'])
        def get_trade_status():
            status = self.client.get_trade_status()
            return jsonify(status)

        @self.app.route('/api/execute_trade', methods=['POST'])
        def execute_trade():
            data = request.json
            result = self.client.execute_trade(data['symbol'], data['volume'], data['action'])
            return jsonify(result)