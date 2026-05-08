#!/usr/bin/env python3
"""
Binance Futures Testnet Trading Bot
Main entry point for the application.

Usage:
    python main.py init                                    # Initialize and test setup
    python main.py market --symbol BTCUSDT --side BUY     # Place market order
    python main.py limit --symbol ETHUSDT --side SELL --price 1900  # Place limit order
    python main.py account                                 # Check account info
"""

import sys
from cli import main

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)
