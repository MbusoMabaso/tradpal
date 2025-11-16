def format_asset_data(asset_data):
    # Function to format asset data for better readability
    formatted_data = {
        'symbol': asset_data['symbol'],
        'price': round(asset_data['price'], 2),
        'volume': asset_data['volume'],
        'timestamp': asset_data['timestamp'].strftime('%Y-%m-%d %H:%M:%S')
    }
    return formatted_data

def log_trade_execution(trade_details):
    # Function to log trade execution details
    with open('trade_log.txt', 'a') as log_file:
        log_file.write(f"Trade executed: {trade_details}\n")

def calculate_risk_reward(entry_price, target_price, stop_loss):
    # Function to calculate risk-reward ratio
    risk = entry_price - stop_loss
    reward = target_price - entry_price
    if risk == 0:
        return float('inf')  # Avoid division by zero
    return reward / risk

def validate_asset_symbol(symbol):
    # Function to validate asset symbol
    valid_symbols = ['EURUSD', 'GBPUSD', 'USDJPY', 'AUDUSD']  # Example valid symbols
    return symbol in valid_symbols