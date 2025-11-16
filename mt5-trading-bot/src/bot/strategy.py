class Strategy:
    def __init__(self):
        self.signals = []

    def generate_signals(self, market_data):
        # Implement signal generation logic here
        # Example: self.signals.append(signal)
        pass

    def evaluate_performance(self, trades):
        # Implement performance evaluation logic here
        # Example: return performance_metrics
        pass

    def execute_trades(self, executor):
        for signal in self.signals:
            executor.execute_trade(signal)