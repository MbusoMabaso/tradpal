from bot.mt5_client import MT5Client
from bot.strategy import Strategy
from bot.executor import Executor
from dashboard.api import API
from dashboard.web.main import start_web_server

def main():
    # Initialize the MT5 client
    mt5_client = MT5Client()

    # Initialize the trading strategy
    strategy = Strategy(mt5_client)

    # Initialize the executor for executing trades (pass strategy)
    executor = Executor(mt5_client, strategy)

    # Start the web server for the dashboard and pass instances
    start_web_server(mt5_client=mt5_client, strategy=strategy, executor=executor)

if __name__ == "__main__":
    main()