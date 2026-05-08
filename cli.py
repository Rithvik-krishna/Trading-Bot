"""
Command-line interface for the trading bot.
Uses Click for elegant CLI handling with validation and help.
"""

import click
import sys
from pathlib import Path
from bot.client import BinanceClient, BinanceAPIError
from bot.orders import OrderPlacer
from bot.logging_config import setup_logging, get_logger

logger = None  # Will be initialized in main


class Config:
    """Configuration object for Click commands"""
    def __init__(self):
        self.client = None
        self.order_placer = None


@click.group()
@click.pass_context
def cli(ctx):
    """
    Trading Bot CLI - Place orders on Binance Futures Testnet
    
    Example usage:
        python cli.py market --symbol BTCUSDT --side BUY --quantity 0.01
        python cli.py limit --symbol ETHUSDT --side SELL --quantity 1.0 --price 1900
    """
    # Initialize logging
    global logger
    logger = setup_logging(log_dir="logs")
    
    # Initialize config
    ctx.ensure_object(Config)
    
    # Initialize Binance client
    try:
        ctx.obj.client = BinanceClient()
        ctx.obj.order_placer = OrderPlacer(ctx.obj.client)
        logger.info("CLI initialized successfully")
    except BinanceAPIError as e:
        click.echo(click.style(f"Error: {str(e)}", fg='red'), err=True)
        sys.exit(1)


@cli.command()
@click.option(
    '--symbol',
    required=True,
    prompt='Trading Symbol (e.g., BTCUSDT)',
    help='Trading pair symbol (e.g., BTCUSDT, ETHUSDT)'
)
@click.option(
    '--side',
    required=True,
    type=click.Choice(['BUY', 'SELL'], case_sensitive=False),
    prompt='Order Side',
    help='Order side: BUY or SELL'
)
@click.option(
    '--quantity',
    required=True,
    prompt='Quantity',
    help='Order quantity (e.g., 0.01, 1.5)'
)
@click.pass_context
def market(ctx, symbol, side, quantity):
    """
    Place a MARKET order
    
    Example:
        python cli.py market --symbol BTCUSDT --side BUY --quantity 0.01
    """
    _place_order(ctx, symbol, side, 'MARKET', quantity, None)


@cli.command()
@click.option(
    '--symbol',
    required=True,
    prompt='Trading Symbol (e.g., BTCUSDT)',
    help='Trading pair symbol (e.g., BTCUSDT, ETHUSDT)'
)
@click.option(
    '--side',
    required=True,
    type=click.Choice(['BUY', 'SELL'], case_sensitive=False),
    prompt='Order Side',
    help='Order side: BUY or SELL'
)
@click.option(
    '--quantity',
    required=True,
    prompt='Quantity',
    help='Order quantity (e.g., 0.01, 1.5)'
)
@click.option(
    '--price',
    required=True,
    prompt='Limit Price',
    help='Limit price for the order'
)
@click.pass_context
def limit(ctx, symbol, side, quantity, price):
    """
    Place a LIMIT order
    
    Example:
        python cli.py limit --symbol ETHUSDT --side SELL --quantity 1.0 --price 1900
    """
    _place_order(ctx, symbol, side, 'LIMIT', quantity, price)


@cli.command()
@click.pass_context
def account(ctx):
    """Display account information"""
    logger.info("Fetching account information")
    click.echo("\nFetching account information...\n")
    
    try:
        account_info = ctx.obj.order_placer.get_account_info()
        
        if not account_info:
            click.echo(click.style("Failed to retrieve account information", fg='red'))
            return
        
        click.echo("=" * 70)
        click.echo(f"{'ACCOUNT INFORMATION':^70}")
        click.echo("=" * 70 + "\n")
        
        # Display key account info
        if 'totalWalletBalance' in account_info:
            balance = float(account_info['totalWalletBalance'])
            click.echo(f"Total Wallet Balance: {balance:.4f} USDT")
        
        if 'totalUnrealizedProfit' in account_info:
            profit = float(account_info['totalUnrealizedProfit'])
            color = 'green' if profit >= 0 else 'red'
            click.echo(
                f"Total Unrealized P&L: "
                f"{click.style(f'{profit:.4f}', fg=color)} USDT"
            )
        
        if 'positions' in account_info:
            positions = [p for p in account_info['positions'] if float(p.get('positionAmt', 0)) != 0]
            if positions:
                click.echo(f"\nOpen Positions: {len(positions)}")
                for pos in positions[:5]:  # Show first 5
                    symbol = pos.get('symbol')
                    amt = float(pos.get('positionAmt', 0))
                    entry = float(pos.get('entryPrice', 0))
                    click.echo(f"  {symbol}: {amt} @ {entry}")
                if len(positions) > 5:
                    click.echo(f"  ... and {len(positions) - 5} more")
        
        click.echo("\n" + "=" * 70)
        logger.info("Account information displayed successfully")
    
    except Exception as e:
        click.echo(click.style(f"Error: {str(e)}", fg='red'))
        logger.error(f"Failed to display account info: {str(e)}")


def _place_order(ctx, symbol, side, order_type, quantity, price):
    """
    Internal function to place order and display result.
    
    Args:
        ctx: Click context
        symbol: Trading symbol
        side: Order side (BUY/SELL)
        order_type: Order type (MARKET/LIMIT)
        quantity: Order quantity
        price: Order price (None for MARKET)
    """
    click.echo("\n" + "=" * 70)
    click.echo(f"{'ORDER PLACEMENT REQUEST':^70}")
    click.echo("=" * 70)
    
    click.echo(f"\nSymbol:      {symbol.upper()}")
    click.echo(f"Side:        {side.upper()}")
    click.echo(f"Type:        {order_type}")
    click.echo(f"Quantity:    {quantity}")
    if order_type == 'LIMIT':
        click.echo(f"Price:       {price}")
    
    click.echo("\nProcessing...\n")
    
    # Place order
    result = ctx.obj.order_placer.place_order(
        symbol, side, order_type, quantity, price
    )
    
    # Display result
    click.echo(result)
    
    # Set exit code based on result
    if not result.success:
        sys.exit(1)


@cli.command()
def init():
    """Initialize configuration and test API connection"""
    click.echo("\n" + "=" * 70)
    click.echo(f"{'BINANCE TESTNET TRADING BOT - INITIALIZATION':^70}")
    click.echo("=" * 70 + "\n")
    
    click.echo("Setting up logging and testing API connection...\n")
    
    try:
        # Initialize logging
        global logger
        logger = setup_logging(log_dir="logs")
        
        # Test API connection
        click.echo("Testing API credentials...")
        client = BinanceClient()
        
        click.echo("Fetching account information...")
        info = client.get_account_info()
        
        click.echo(click.style("✓ API connection successful!", fg='green'))
        click.echo(f"✓ Wallet Balance: {info.get('totalWalletBalance', 'N/A')} USDT\n")
        
        logger.info("Initialization completed successfully")
        
        click.echo("=" * 70)
        click.echo("Ready to place orders! Try:\n")
        click.echo("  python cli.py market --symbol BTCUSDT --side BUY --quantity 0.01")
        click.echo("  python cli.py limit --symbol ETHUSDT --side SELL --quantity 1.0 --price 1900")
        click.echo("\n" + "=" * 70 + "\n")
    
    except BinanceAPIError as e:
        click.echo(click.style(f"✗ Error: {str(e)}", fg='red'))
        logger.error(f"Initialization failed: {str(e)}")
        sys.exit(1)


def main():
    """Entry point for the CLI"""
    try:
        cli(obj=Config())
    except KeyboardInterrupt:
        click.echo("\n\nInterrupted by user")
        sys.exit(1)
    except Exception as e:
        click.echo(click.style(f"Fatal error: {str(e)}", fg='red'), err=True)
        if logger:
            logger.critical(f"Fatal error: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
