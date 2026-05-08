"""
Trading Bot Package
A simplified trading bot for Binance Futures Testnet (USDT-M)
"""

__version__ = "1.0.0"
__author__ = "Trading Bot Dev"

from bot.client import BinanceClient
from bot.orders import OrderPlacer
from bot.validators import OrderValidator

__all__ = ["BinanceClient", "OrderPlacer", "OrderValidator"]
