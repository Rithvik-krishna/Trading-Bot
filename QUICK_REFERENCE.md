# 🚀 Quick Reference - Binance Trading Bot

## One-Time Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set credentials
export BINANCE_API_KEY="your_key_here"
export BINANCE_API_SECRET="your_secret_here"

# 3. Test connection
python cli.py init
```

---

## Common Commands

### Market Orders (Best for Quick Entry/Exit)

```bash
# Interactive (prompts for input)
python cli.py market

# Non-interactive
python cli.py market --symbol BTCUSDT --side BUY --quantity 0.01
python cli.py market --symbol ETHUSDT --side SELL --quantity 1.0
```

### Limit Orders (Best for Precise Pricing)

```bash
# Interactive (prompts for input)
python cli.py limit

# Non-interactive
python cli.py limit --symbol BTCUSDT --side BUY --quantity 0.01 --price 30000
python cli.py limit --symbol ETHUSDT --side SELL --quantity 1.0 --price 1900
```

### Account Information

```bash
python cli.py account
```

Shows: Balance, P&L, Open Positions

---

## Examples by Asset

### Bitcoin (BTCUSDT)
```bash
# Buy 0.001 BTC at market
python cli.py market --symbol BTCUSDT --side BUY --quantity 0.001

# Sell 0.002 BTC at limit price 40000
python cli.py limit --symbol BTCUSDT --side SELL --quantity 0.002 --price 40000
```

### Ethereum (ETHUSDT)
```bash
# Buy 0.1 ETH at market
python cli.py market --symbol ETHUSDT --side BUY --quantity 0.1

# Sell 0.5 ETH at limit price 2000
python cli.py limit --symbol ETHUSDT --side SELL --quantity 0.5 --price 2000
```

### Other Popular Pairs
```bash
BNBUSDT   # Binance Coin
ADAUSDT   # Cardano
DOGEUSDT  # Dogecoin
XRPUSDT   # Ripple
SOLUSDT   # Solana
MATICUSDT # Polygon
AVAXUSDT  # Avalanche
LINKUSDT  # Chainlink
```

---

## Options Reference

### Market Order Options
```
--symbol TEXT      Trading pair (e.g., BTCUSDT) [required]
--side TEXT        BUY or SELL [required]
--quantity TEXT    Order size [required]
```

### Limit Order Options
```
--symbol TEXT      Trading pair (e.g., BTCUSDT) [required]
--side TEXT        BUY or SELL [required]
--quantity TEXT    Order size [required]
--price TEXT       Limit price [required for LIMIT]
```

### Command Help
```bash
python cli.py --help
python cli.py market --help
python cli.py limit --help
python cli.py account --help
python cli.py init --help
```

---

## Troubleshooting Quick Fixes

| Problem | Fix |
|---------|-----|
| API not found | `echo $BINANCE_API_KEY` - check env vars are set |
| Invalid symbol | Use format `[ASSET]USDT` like `BTCUSDT` |
| Insufficient balance | Click Deposit on Binance Testnet Dashboard |
| Timeout | Check internet, Testnet may be slow |
| "No module bot" | Make sure you're in `trading_bot` directory |

---

## File Locations

```
trading_bot/
├── cli.py              # Main entry point
├── logs/               # Order execution logs (auto-created)
├── README.md           # Full documentation
├── SETUP.md            # API credential setup
└── examples.py         # Code examples
```

Latest log file: `logs/trading_bot_YYYYMMDD_HHMMSS.log`

---

## Validation Rules

✅ **Symbol**: Must end with USDT (e.g., BTCUSDT)
✅ **Side**: BUY or SELL (case-insensitive)
✅ **Quantity**: Must be positive (e.g., 0.01, 1.5)
✅ **Price** (LIMIT only): Must be positive

---

## Tips & Tricks

### Test Small First
```bash
# Start with minimum size
python cli.py market --symbol BTCUSDT --side BUY --quantity 0.001
```

### Review Logs
```bash
# Watch logs in real-time
tail -f logs/trading_bot_*.log

# View latest order
cat logs/trading_bot_*.log | tail -30
```

### Check Account
```bash
# Before placing large order
python cli.py account
```

### Use Environment File
```bash
# Save credentials (use with caution!)
export $(cat .env | xargs)
```

---

## Order Outcomes

### Market Orders
- ✅ **Status: FILLED** - Order executed immediately at market price
- ℹ️ **Status: PARTIALLY_FILLED** - Part of order filled
- ⏳ **Status: PENDING_CANCEL** - Order being cancelled

### Limit Orders
- ✅ **Status: FILLED** - Order filled at your price
- ⏳ **Status: NEW** - Waiting for price to hit limit
- 🚫 **Status: EXPIRED** - Order expired (time-out)
- ℹ️ **Status: PARTIALLY_FILLED** - Part filled, waiting for rest

---

## Safety Checklist Before Trading

- [ ] Read SETUP.md for credential setup
- [ ] Tested with `python cli.py init`
- [ ] Started with small quantities (0.001-0.1)
- [ ] Checked account balance with `python cli.py account`
- [ ] Reviewed first order log file
- [ ] Understand MARKET vs LIMIT difference
- [ ] Know how to cancel orders on Binance dashboard
- [ ] Confirmed using TESTNET, not MAINNET

---

## Important Reminders

⚠️ **TESTNET ONLY** - This bot is for testing only
⚠️ **NO REAL MONEY** - Testnet funds are fake
⚠️ **NO LEVERAGE** - All orders use 1x leverage
⚠️ **API KEYS** - Never share your API secret
⚠️ **ENVIRONMENT VARS** - Don't hardcode credentials

---

## Environment Variables

```bash
# Set your API credentials
export BINANCE_API_KEY="pk_test_1234567890..."
export BINANCE_API_SECRET="sk_test_0987654321..."

# Verify they're set
echo $BINANCE_API_KEY
echo $BINANCE_API_SECRET
```

---

## Resources

📖 **Full Guide**: README.md (500+ lines)
🔧 **API Setup**: SETUP.md (Step-by-step)
💻 **Code Examples**: examples.py
📊 **Architecture**: PROJECT_OVERVIEW.md
🔗 **Binance Docs**: https://binance-docs.github.io/apidocs/futures/

---

## Getting Help

1. **Setup Issues** → Read SETUP.md
2. **Usage Questions** → Check README.md Troubleshooting
3. **Code Problems** → Look at examples.py
4. **API Questions** → See Binance documentation
5. **Order Not Working** → Check logs/ directory

---

**Version**: 1.0.0 | **Status**: Ready to Use | **Date**: May 2024
