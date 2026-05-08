#!/usr/bin/env python3
"""
Example usage of the trading bot library.
Demonstrates programmatic usage without CLI.

This script shows how to use the bot components directly in Python code.
"""

import os
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from bot.logging_config import setup_logging
from bot.client import BinanceClient, BinanceAPIError
from bot.orders import OrderPlacer
from bot.validators import OrderValidator


def setup():
    """Setup logging and client"""
    logger = setup_logging(log_dir="logs")
    
    try:
        client = BinanceClient()
        order_placer = OrderPlacer(client)
        return logger, client, order_placer
    except BinanceAPIError as e:
        print(f"Failed to initialize: {e}")
        sys.exit(1)


def example_market_order(order_placer):
    """Example: Place a market order programmatically"""
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Market Order")
    print("=" * 70)
    
    result = order_placer.place_order(
        symbol="BTCUSDT",
        side="BUY",
        order_type="MARKET",
        quantity="0.001"
    )
    
    print(result)
    return result.success


def example_limit_order(order_placer):
    """Example: Place a limit order programmatically"""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Limit Order")
    print("=" * 70)
    
    result = order_placer.place_order(
        symbol="ETHUSDT",
        side="SELL",
        order_type="LIMIT",
        quantity="0.1",
        price="1800.00"
    )
    
    print(result)
    return result.success


def example_validation(order_placer):
    """Example: Validate order parameters"""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Input Validation")
    print("=" * 70)
    
    test_cases = [
        {
            "name": "Valid Market Order",
            "symbol": "BTCUSDT",
            "side": "BUY",
            "order_type": "MARKET",
            "quantity": "0.01",
            "price": None
        },
        {
            "name": "Invalid Symbol",
            "symbol": "INVALID",
            "side": "BUY",
            "order_type": "MARKET",
            "quantity": "0.01",
            "price": None
        },
        {
            "name": "Missing Price for Limit",
            "symbol": "ETHUSDT",
            "side": "SELL",
            "order_type": "LIMIT",
            "quantity": "1.0",
            "price": None
        },
        {
            "name": "Invalid Quantity",
            "symbol": "BNBUSDT",
            "side": "BUY",
            "order_type": "MARKET",
            "quantity": "-1",
            "price": None
        },
    ]
    
    for test in test_cases:
        print(f"\nTest: {test['name']}")
        is_valid, error_msg, params = order_placer.validator.validate_order_request(
            test["symbol"],
            test["side"],
            test["order_type"],
            test["quantity"],
            test["price"]
        )
        
        if is_valid:
            print(f"  ✓ Valid: {params}")
        else:
            print(f"  ✗ Invalid: {error_msg}")


def example_account_info(order_placer):
    """Example: Get account information"""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Account Information")
    print("=" * 70)
    
    try:
        account_info = order_placer.get_account_info()
        
        if account_info:
            print(f"\nAccount Balance: {account_info.get('totalWalletBalance', 'N/A')} USDT")
            print(f"Unrealized P&L: {account_info.get('totalUnrealizedProfit', 'N/A')} USDT")
            
            positions = [p for p in account_info.get('positions', []) 
                        if float(p.get('positionAmt', 0)) != 0]
            print(f"Open Positions: {len(positions)}")
            
            for pos in positions[:3]:
                symbol = pos.get('symbol')
                amt = float(pos.get('positionAmt', 0))
                entry = float(pos.get('entryPrice', 0))
                print(f"  - {symbol}: {amt} @ {entry}")
        else:
            print("Failed to retrieve account information")
    
    except Exception as e:
        print(f"Error: {e}")


def example_field_validation():
    """Example: Validate individual fields"""
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Field-Level Validation")
    print("=" * 70)
    
    validator = OrderValidator()
    
    # Test symbol validation
    symbols = ["BTCUSDT", "ETHUSDT", "INVALID", "btcusdt"]
    print("\nSymbol Validation:")
    for symbol in symbols:
        is_valid, error = validator.validate_symbol(symbol)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {symbol}: {error if error else 'Valid'}")
    
    # Test side validation
    sides = ["BUY", "SELL", "LONG", "buy", "sell"]
    print("\nSide Validation:")
    for side in sides:
        is_valid, error = validator.validate_side(side)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {side}: {error if error else 'Valid'}")
    
    # Test quantity validation
    quantities = ["0.01", "1.5", "0", "-1", "0.0005", "invalid"]
    print("\nQuantity Validation:")
    for qty in quantities:
        is_valid, error, val = validator.validate_quantity(qty)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {qty}: {error if error else f'Valid ({val})'}")
    
    # Test price validation
    prices = ["1900.50", "0", "-100", "1900.123456", "invalid"]
    print("\nPrice Validation (for LIMIT orders):")
    for price in prices:
        is_valid, error, val = validator.validate_price(price, for_limit_order=True)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {price}: {error if error else f'Valid ({val})'}")


def main():
    """Run all examples"""
    print("\n" + "=" * 70)
    print("BINANCE TRADING BOT - USAGE EXAMPLES")
    print("=" * 70)
    print("\nThis script demonstrates how to use the trading bot library")
    print("programmatically (without CLI).\n")
    
    # Initialize
    logger, client, order_placer = setup()
    
    # Run examples
    try:
        # Example 1: Field validation (doesn't need API calls)
        example_field_validation()
        
        # Example 2: Order validation (doesn't need API calls)
        example_validation(order_placer)
        
        # Example 3: Account info (needs API)
        print("\nFetching account information from API...")
        example_account_info(order_placer)
        
        # Note: Market and Limit orders are commented out to avoid placing real orders
        # Uncomment these lines ONLY if you want to test on testnet
        # WARNING: These will place actual orders on testnet!
        """
        print("\nUncomment below to test actual order placement on testnet:")
        print("Placing test market order...")
        # example_market_order(order_placer)
        
        print("\nPlacing test limit order...")
        # example_limit_order(order_placer)
        """
        
        print("\n" + "=" * 70)
        print("✓ All examples completed successfully!")
        print("=" * 70 + "\n")
        print("To place actual orders, use the CLI:")
        print("  python cli.py market --symbol BTCUSDT --side BUY --quantity 0.01")
        print("  python cli.py limit --symbol ETHUSDT --side SELL --quantity 1.0 --price 1900")
        print()
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
