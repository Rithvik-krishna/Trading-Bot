# Binance Futures Testnet Trading Bot

A professional Python application for placing orders on Binance Futures Testnet (USDT-M). Features structured code, comprehensive logging, and robust error handling.

## ✨ Features

- **Market & Limit Orders**: Place both market and limit orders
- **Full Validation**: Input validation for symbols, quantities, and prices
- **Clean CLI**: User-friendly command-line interface with Click
- **Comprehensive Logging**: Detailed logging to file and console
- **Error Handling**: Graceful error handling for API and network issues
- **Account Info**: Check wallet balance and positions
- **Testnet Safe**: Uses Binance Futures Testnet for testing

## 📋 Prerequisites

- **Python 3.8+**
- Binance Futures Testnet Account
- API Key and Secret from Binance Testnet

## 🚀 Quick Start

### 1. Register for Binance Futures Testnet

1. Visit: https://testnet.binancefuture.com
2. Register a new account (separate from mainnet)
3. Go to Dashboard → API Management
4. Create an API Key
5. Copy both the API Key and Secret

### 2. Set Up Environment

```bash
# Clone or download the repository
cd trading_bot

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up API credentials
export BINANCE_API_KEY="your_api_key_here"
export BINANCE_API_SECRET="your_api_secret_here"

# On Windows (PowerShell):
# $env:BINANCE_API_KEY="your_api_key_here"
# $env:BINANCE_API_SECRET="your_api_secret_here"
```

### 3. Test Configuration

```bash
python cli.py init
```

This will:
- ✓ Verify API credentials are valid
- ✓ Test connection to Binance Testnet
- ✓ Display your account balance

## 📖 Usage

### Place a Market Order

```bash
# Interactive mode (prompts for input)
python cli.py market

# Non-interactive mode (with options)
python cli.py market --symbol BTCUSDT --side BUY --quantity 0.01
```

**Example Output:**
```
======================================================================
                    ORDER PLACEMENT REQUEST
======================================================================

Symbol:      BTCUSDT
Side:        BUY
Type:        MARKET
Quantity:    0.01

Processing...

======================================================================
                    ORDER PLACEMENT RESULT
======================================================================

✓ ORDER PLACED SUCCESSFULLY

  Symbol           : BTCUSDT
  Order ID         : 9864398632
  Side             : BUY
  Type             : MARKET
  Status           : FILLED
  Quantity         : 0.01
  Executed Qty     : 0.01

======================================================================
```

### Place a Limit Order

```bash
# Interactive mode
python cli.py limit

# Non-interactive mode
python cli.py limit --symbol ETHUSDT --side SELL --quantity 1.0 --price 1900
```

**Example Output:**
```
======================================================================
                    ORDER PLACEMENT REQUEST
======================================================================

Symbol:      ETHUSDT
Side:        SELL
Type:        LIMIT
Quantity:    1.0
Price:       1900

Processing...

======================================================================
                    ORDER PLACEMENT RESULT
======================================================================

✓ ORDER PLACED SUCCESSFULLY

  Symbol           : ETHUSDT
  Order ID         : 8923741023
  Side             : SELL
  Type             : LIMIT
  Status           : NEW
  Quantity         : 1.0
  Executed Qty     : 0.0
  Price            : 1900.0
  Avg Price        : 0.0

======================================================================
```

### Check Account Information

```bash
python cli.py account
```

This displays:
- Total wallet balance
- Unrealized P&L
- Open positions

## 📁 Project Structure

```
trading_bot/
├── bot/                      # Main package
│   ├── __init__.py          # Package initialization
│   ├── client.py            # Binance API client wrapper
│   ├── orders.py            # Order placement logic
│   ├── validators.py        # Input validation
│   └── logging_config.py    # Logging setup
├── cli.py                   # CLI entry point
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── .gitignore             # Git ignore rules
└── logs/                  # Log files (auto-created)
    └── trading_bot_YYYYMMDD_HHMMSS.log
```

## 🔧 Configuration

### API Credentials

Set via environment variables:
```bash
export BINANCE_API_KEY="your_key"
export BINANCE_API_SECRET="your_secret"
```

Or create a `.env` file (not recommended for production):
```
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret
```

### Logging

Logs are created in the `logs/` directory with the format:
```
trading_bot_YYYYMMDD_HHMMSS.log
```

Example log entries:
```
2024-01-15 14:30:45 - trading_bot - INFO - Binance client initialized successfully
2024-01-15 14:30:46 - trading_bot.validators - INFO - Symbol validated: BTCUSDT
2024-01-15 14:30:47 - trading_bot.orders - INFO - Placing MARKET order: BTCUSDT BUY 0.01
2024-01-15 14:30:48 - trading_bot.client - INFO - Market order placed successfully: Order ID 9864398632
```

## 📝 Supported Symbols

The bot works with any Binance Futures Testnet USDT-M trading pair:

Common symbols:
- `BTCUSDT` - Bitcoin
- `ETHUSDT` - Ethereum
- `BNBUSDT` - Binance Coin
- `ADAUSDT` - Cardano
- `DOGEUSDT` - Dogecoin
- `XRPUSDT` - Ripple
- `SOLUSDT` - Solana
- `MATICUSDT` - Polygon
- `AVAXUSDT` - Avalanche
- `LINKUSDT` - Chainlink

Check Binance Testnet for a complete list of available pairs.

## ✅ Validation Rules

### Symbol
- Format: `[ASSET]USDT` (e.g., BTCUSDT)
- Case-insensitive
- Required

### Side
- `BUY` or `SELL`
- Case-insensitive
- Required

### Order Type
- `MARKET` - Executed at current market price
- `LIMIT` - Executed at specified price or better
- Case-insensitive
- Required

### Quantity
- Must be positive number
- Minimum: 0.001
- Supports decimals (e.g., 0.01, 1.5)
- Required

### Price (LIMIT orders only)
- Must be positive number
- Supports decimals
- Required for LIMIT orders
- Optional for MARKET orders

## 🐛 Troubleshooting

### "API credentials not provided"
```bash
# Check if environment variables are set
echo $BINANCE_API_KEY
echo $BINANCE_API_SECRET

# Set them again:
export BINANCE_API_KEY="your_key"
export BINANCE_API_SECRET="your_secret"
```

### "HTTP 400: Invalid symbol"
- Make sure symbol ends with `USDT` (e.g., `BTCUSDT`)
- Check symbol is listed on Binance Futures Testnet
- Try `python cli.py market` with uppercase symbol

### "Insufficient balance"
- Your testnet account has insufficient USDT balance
- Click "Deposit" on Binance Testnet Dashboard
- Testnet gives free balance regularly

### "Invalid price for LIMIT order"
- Price must be greater than 0
- Use proper decimal format (e.g., `1900.50`)
- Check price is reasonable for the symbol

### Network timeouts
- Check internet connection
- Testnet servers may be slow, try again
- Check logs in `logs/` directory for details

## 📊 Logging

All API requests, responses, and errors are logged to:
- **File**: `logs/trading_bot_YYYYMMDD_HHMMSS.log` (detailed)
- **Console**: Display important messages

Log levels:
- `DEBUG`: Detailed debugging information
- `INFO`: General information about operations
- `WARNING`: Warning messages
- `ERROR`: Error messages
- `CRITICAL`: Critical errors

## 🔐 Security Notes

⚠️ **Important Security Considerations:**

1. **Never commit API credentials** to version control
2. **Use environment variables** for credentials, not hardcoded strings
3. **Restrict API key permissions** on Binance (Futures Trading only)
4. **Use testnet credentials** for development
5. **Rotate keys regularly** for production accounts
6. **Keep logs private** - they may contain sensitive information

## 📚 API Reference

### BinanceClient

```python
from bot.client import BinanceClient

client = BinanceClient(api_key="...", api_secret="...")

# Place market order
response = client.place_market_order(
    symbol="BTCUSDT",
    side="BUY",
    quantity=0.01
)

# Place limit order
response = client.place_limit_order(
    symbol="ETHUSDT",
    side="SELL",
    quantity=1.0,
    price=1900
)

# Get account info
account = client.get_account_info()
```

### OrderValidator

```python
from bot.validators import OrderValidator

# Validate individual fields
is_valid, error = OrderValidator.validate_symbol("BTCUSDT")
is_valid, error = OrderValidator.validate_side("BUY")
is_valid, error, quantity = OrderValidator.validate_quantity("0.01")

# Validate entire order
is_valid, error, params = OrderValidator.validate_order_request(
    symbol="BTCUSDT",
    side="BUY",
    order_type="LIMIT",
    quantity="0.01",
    price="30000"
)
```

## 🧪 Example Commands

```bash
# Buy 0.01 BTC at market price
python cli.py market --symbol BTCUSDT --side BUY --quantity 0.01

# Sell 1 ETH at limit price 1900
python cli.py limit --symbol ETHUSDT --side SELL --quantity 1.0 --price 1900

# Buy 10 ADA with interactive prompts
python cli.py market --symbol ADAUSDT --side BUY

# Check account balance and positions
python cli.py account

# Initialize and test setup
python cli.py init
```

## 📋 Assumptions

1. **Testnet Only**: This bot is designed for Binance Futures Testnet, not mainnet
2. **USDT-M Perpetual**: Only supports USDT-margined perpetual contracts
3. **GTC for Limits**: Limit orders use "Good Till Cancel" (GTC) time-in-force by default
4. **Timestamps**: Server time is synchronized; API handles timestamp validation
5. **Minimal Lot Size**: Bot assumes minimum lot size of 0.001 for any pair
6. **No Leverage**: Currently places orders with 1x leverage (default)
7. **Synchronous**: API calls are synchronous; waits for response before returning
8. **Single Testnet Account**: Designed for one account per run

## 🚀 Future Enhancements

Potential features for future versions:
- [ ] Stop-Loss and Take-Profit orders
- [ ] OCO (One-Cancels-Other) orders
- [ ] Advanced order types (Trailing Stop, TWAP, etc.)
- [ ] Portfolio tracking and statistics
- [ ] WebSocket support for real-time updates
- [ ] Order management (cancel, modify)
- [ ] Risk management tools
- [ ] GUI interface

## 📄 License

This project is provided as-is for educational and testing purposes.

## ⚠️ Disclaimer

This trading bot is provided for testing on Binance Futures Testnet only. 

**NEVER use this on mainnet with real funds unless thoroughly tested and understood.**

The authors assume no responsibility for:
- Trading losses or gains
- API errors or failures
- Network issues or downtime
- Incorrect order placement
- Any other trading-related issues

**Use at your own risk!**

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review logs in the `logs/` directory
3. Check Binance Futures API documentation: https://binance-docs.github.io/apidocs/futures/
4. Verify API credentials on Binance Testnet Dashboard

## 🙏 Acknowledgments

- Binance API Documentation
- python-binance library
- Click framework for CLI

---

**Last Updated**: 2024
**Version**: 1.0.0
