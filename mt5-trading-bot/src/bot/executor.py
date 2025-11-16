class Executor:
    def __init__(self, mt5_client, strategy):
        self.mt5_client = mt5_client
        self.strategy = strategy

    def execute_trade(self, signal):
        if signal['action'] == 'buy':
            self.mt5_client.buy(signal['symbol'], signal['volume'])
        elif signal['action'] == 'sell':
            self.mt5_client.sell(signal['symbol'], signal['volume'])

    def run(self):
        signals = self.strategy.generate_signals()
        for signal in signals:
            self.execute_trade(signal)