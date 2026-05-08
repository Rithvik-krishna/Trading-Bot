# Setup Guide - Getting Binance Testnet API Credentials

This guide walks you through obtaining API credentials from Binance Futures Testnet.

## Step 1: Create a Testnet Account

1. Visit **https://testnet.binancefuture.com** in your browser
2. Click **"Register"** (top right)
3. Enter an email address and password
4. Complete the email verification
5. Log in to your new testnet account

> **Note**: Testnet account is separate from your mainnet account. No real money is involved.

## Step 2: Navigate to API Management

1. After logging in, click on your **profile icon** (top right)
2. Select **"API Management"** or **"My Account"** → **"API Management"**
3. You should see a screen titled "API Management"

## Step 3: Create an API Key

1. Enter a name for your API key (e.g., "Trading Bot", "Test Key")
2. Click **"Create"** button
3. Complete any security verification if prompted
4. Your new API key will be generated

## Step 4: Get API Key and Secret

The page will show:
- **API Key** (looks like: `abcd1234efgh5678ijkl9012mnop3456`)
- **Secret Key** (shown once, looks like: `qrst7890uvwx1234yzab5678cdef9012`)

**⚠️ IMPORTANT**: Copy the Secret Key immediately! It will only be shown once.

## Step 5: Restrict API Permissions (Recommended)

For security, restrict the API key permissions:

1. Find **"Edit Restrictions"** option next to your API key
2. Select restrictions:
   - ✓ Enable Futures Trading
   - ✓ Enable Reading Account Info
   - ✗ Disable Withdrawals
   - ✗ Disable IP Whitelist (optional, for testing)
3. Click **"Update Restrictions"**

## Step 6: Test the Credentials

Before using the bot, test the credentials:

```bash
# Set environment variables
export BINANCE_API_KEY="your_api_key"
export BINANCE_API_SECRET="your_api_secret"

# Test connection
python cli.py init
```

You should see a message like:
```
✓ API connection successful!
✓ Wallet Balance: 10000.0 USDT
```

If you see an error, double-check:
- API key and secret are copied correctly
- No extra spaces in the credentials
- Environment variables are set properly
- Your testnet account is active

## Step 7: Get Starting Balance

If your testnet account has zero balance:

1. Go to the **Dashboard** tab in Binance Testnet
2. Look for a **"Deposit"** or **"Transfer"** button
3. You can often claim free test balance from the faucet
4. Some testnet accounts start with default balance (usually 10,000 USDT)

## Security Best Practices

✅ **DO**:
- Use environment variables for credentials
- Restrict API key permissions
- Use testnet for development
- Rotate keys periodically
- Keep API secret private

❌ **DON'T**:
- Commit API credentials to version control
- Share API keys in messages or emails
- Use mainnet credentials for testing
- Enable IP whitelist to 0.0.0.0/0 on production
- Log sensitive API data

## Example Environment Setup

### Linux/Mac
```bash
# Set in current session
export BINANCE_API_KEY="your_key_here"
export BINANCE_API_SECRET="your_secret_here"

# Make permanent (add to ~/.bashrc or ~/.zshrc)
echo 'export BINANCE_API_KEY="your_key_here"' >> ~/.bashrc
echo 'export BINANCE_API_SECRET="your_secret_here"' >> ~/.bashrc
source ~/.bashrc
```

### Windows (PowerShell)
```powershell
# Set in current session
$env:BINANCE_API_KEY="your_key_here"
$env:BINANCE_API_SECRET="your_secret_here"

# Make permanent (set system environment variables)
# Settings → System → Advanced → Environment Variables
```

### Windows (Command Prompt)
```cmd
set BINANCE_API_KEY=your_key_here
set BINANCE_API_SECRET=your_secret_here
```

## Troubleshooting

### "Invalid API Key" Error
- Check API key is spelled correctly (no extra spaces)
- Verify it's a testnet API key, not mainnet
- Regenerate the key on Binance Testnet

### "Signature for this request is invalid"
- Check API secret is correct
- Make sure system clock is synchronized
- Try regenerating both key and secret

### "IP address not allowed"
- Check if IP whitelist is enabled
- Either disable whitelist or add your IP address
- For development, you can disable IP restrictions

### "Insufficient Balance"
- Your testnet account needs USDT balance
- Click "Deposit" on Binance Testnet Dashboard
- Request test balance from the faucet

## Next Steps

Once your credentials are set up:

1. Test the bot with `python cli.py init`
2. Place a test market order:
   ```bash
   python cli.py market --symbol BTCUSDT --side BUY --quantity 0.01
   ```
3. Check account information:
   ```bash
   python cli.py account
   ```
4. Review log files in the `logs/` directory

## Additional Resources

- **Binance Futures API Docs**: https://binance-docs.github.io/apidocs/futures/
- **Binance Testnet**: https://testnet.binancefuture.com
- **API Key Management**: https://www.binance.com/en/support/faq/how-to-create-an-api-key-on-binance

---

Need help? Check the README.md Troubleshooting section or review the bot logs in `logs/`.
