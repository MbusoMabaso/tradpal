# Configuration settings for the trading bot application

API_KEY = "your_api_key_here"
API_SECRET = "your_api_secret_here"
TRADING_SYMBOL = "EURUSD"
LOT_SIZE = 0.1
STOP_LOSS = 50  # in pips
TAKE_PROFIT = 100  # in pips
TIMEFRAME = "M1"  # 1-minute timeframe
LOGGING_LEVEL = "INFO"  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
DATABASE_URL = "sqlite:///trading_bot.db"  # Database connection string
ENABLE_LOGGING = True  # Set to False to disable logging
MAX_OPEN_TRADES = 5  # Maximum number of open trades at a time
