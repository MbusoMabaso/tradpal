"""
Lightweight MT5 client wrapper.
Uses MetaTrader5 if installed; otherwise runs in demo/mock mode.
"""
from typing import List, Dict, Any
import time
import random

try:
    import MetaTrader5 as mt5  # type: ignore
    _HAS_MT5 = True
except Exception:
    mt5 = None  # type: ignore
    _HAS_MT5 = False


class MT5Client:
    def __init__(self):
        if _HAS_MT5:
            try:
                mt5.initialize()
            except Exception:
                # initialization may fail; surface when real calls are used
                pass
        else:
            print("[mt5_client] MetaTrader5 not available — running in demo/mock mode")

    def get_asset_data(self, symbol: str, timeframe: str = "H1", n: int = 100) -> List[Dict[str, Any]]:
        if _HAS_MT5:
            try:
                tf = getattr(mt5, f"TIMEFRAME_{timeframe}", mt5.TIMEFRAME_H1)
                rates = mt5.copy_rates_from_pos(symbol, tf, 0, n)
                # convert structured array rows to dicts
                return [{k: (float(v) if isinstance(v, (int, float)) else v) for k, v in row.items()} for row in rates]
            except Exception:
                return []
        else:
            now = int(time.time())
            base = 1.1000 + (abs(hash(symbol)) % 1000) * 1e-5
            data = []
            for i in range(n):
                t = now - (n - i - 1) * 3600
                noise = ((i % 7) - 3) * 0.0001
                close = round(base + noise + random.uniform(-0.00005, 0.00005), 5)
                open_p = round(close + random.uniform(-0.0002, 0.0002), 5)
                high = round(max(open_p, close) + random.uniform(0, 0.0002), 5)
                low = round(min(open_p, close) - random.uniform(0, 0.0002), 5)
                data.append({"time": t, "open": open_p, "high": high, "low": low, "close": close, "tick_volume": random.randint(1, 100)})
            return data

    def execute_trade(self, action: str, symbol: str, volume: float = 0.01) -> Dict[str, Any]:
        action = action.lower()
        if _HAS_MT5:
            try:
                # Placeholder real order request — adapt to your account and needs
                request = {
                    "action": mt5.TRADE_ACTION_DEAL,
                    "symbol": symbol,
                    "volume": float(volume),
                    "type": mt5.ORDER_TYPE_BUY if action == "buy" else mt5.ORDER_TYPE_SELL,
                    "price": mt5.symbol_info_tick(symbol).ask if action == "buy" else mt5.symbol_info_tick(symbol).bid,
                    "deviation": 10,
                    "magic": 234000,
                    "type_filling": mt5.ORDER_FILLING_FOK,
                }
                result = mt5.order_send(request)
                return {"ticket": getattr(result, "order", None), "status": getattr(result, "retcode", None), "raw": result}
            except Exception as e:
                return {"ticket": None, "status": "error", "error": str(e)}
        else:
            ticket = random.randint(100000, 999999)
            status = "filled"
            print(f"[demo] {action.upper()} {symbol} vol={volume} -> ticket={ticket}")
            return {"ticket": ticket, "status": status}

    def buy(self, symbol: str, volume: float = 0.01) -> Dict[str, Any]:
        return self.execute_trade("buy", symbol, volume)

    def sell(self, symbol: str, volume: float = 0.01) -> Dict[str, Any]:
        return self.execute_trade("sell", symbol, volume)

    def get_trade_status(self, ticket: int) -> Dict[str, Any]:
        if _HAS_MT5:
            try:
                orders = mt5.orders_get(ticket=ticket)
                return {"ticket": ticket, "status": "unknown", "raw": orders}
            except Exception as e:
                return {"ticket": ticket, "status": "error", "error": str(e)}
        else:
            return {"ticket": ticket, "status": "filled"}