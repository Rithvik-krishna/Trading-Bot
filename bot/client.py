"""
Binance Futures API client wrapper.
Handles authentication, API requests, and error handling.
"""

import os
import json
import hmac
import hashlib
import time
from typing import Optional, Dict, Any
import requests
from bot.logging_config import get_logger

logger = get_logger("trading_bot.client")


class BinanceAPIError(Exception):
    """Custom exception for Binance API errors"""
    pass


class BinanceClient:
    """
    Client for interacting with Binance Futures Testnet API.
    Supports placing market and limit orders.
    """
    
    # Testnet base URL
    BASE_URL = "https://testnet.binancefuture.com"
    
    # API endpoints
    ENDPOINTS = {
        'new_order': '/fapi/v1/order',
        'query_order': '/fapi/v1/openOrders',
        'account': '/fapi/v2/account',
        'ticker': '/fapi/v1/ticker/24hr',
    }
    
    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        """
        Initialize Binance client with API credentials.
        
        Args:
            api_key: Binance API key (reads from env if not provided)
            api_secret: Binance API secret (reads from env if not provided)
        
        Raises:
            BinanceAPIError: If credentials are not provided and not in environment
        """
        self.api_key = api_key or os.getenv('BINANCE_API_KEY')
        self.api_secret = api_secret or os.getenv('BINANCE_API_SECRET')
        
        if not self.api_key or not self.api_secret:
            error_msg = (
                "API credentials not provided. Set BINANCE_API_KEY and "
                "BINANCE_API_SECRET environment variables or pass them directly."
            )
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
        
        logger.info("Binance client initialized successfully")
    
    def _get_signature(self, params: Dict[str, Any]) -> str:
        """
        Generate HMAC SHA256 signature for API requests.
        
        Args:
            params: Request parameters
        
        Returns:
            Signature string
        """
        query_string = '&'.join([f"{k}={v}" for k, v in sorted(params.items())])
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature
    
    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: Dict[str, Any],
        signed: bool = True
    ) -> Dict[str, Any]:
        """
        Make authenticated request to Binance API.
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint path
            params: Request parameters
            signed: Whether to sign the request
        
        Returns:
            Response JSON as dictionary
        
        Raises:
            BinanceAPIError: If request fails
        """
        url = f"{self.BASE_URL}{endpoint}"
        headers = {'X-MBX-APIKEY': self.api_key}
        
        try:
            # Add timestamp
            params['timestamp'] = int(time.time() * 1000)
            
            # Add signature
            if signed:
                params['signature'] = self._get_signature(params)
            
            logger.debug(f"Making {method} request to {endpoint}")
            logger.debug(f"Parameters: {params}")
            
            if method.upper() == 'POST':
                response = requests.post(url, headers=headers, params=params, timeout=10)
            else:
                response = requests.get(url, headers=headers, params=params, timeout=10)
            
            logger.debug(f"Response status: {response.status_code}")
            
            # Check for HTTP errors
            if response.status_code != 200:
                error_msg = f"HTTP {response.status_code}: {response.text}"
                logger.error(error_msg)
                raise BinanceAPIError(error_msg)
            
            response_data = response.json()
            logger.debug(f"Response data: {json.dumps(response_data, indent=2)}")
            
            return response_data
        
        except requests.exceptions.RequestException as e:
            error_msg = f"Network error: {str(e)}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
        except json.JSONDecodeError as e:
            error_msg = f"Invalid JSON response: {str(e)}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> Dict[str, Any]:
        """
        Place a market order.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
        
        Returns:
            Order response from API
        
        Raises:
            BinanceAPIError: If order placement fails
        """
        params = {
            'symbol': symbol,
            'side': side.upper(),
            'type': 'MARKET',
            'quantity': quantity,
        }
        
        logger.info(f"Placing MARKET order: {symbol} {side} {quantity}")
        
        try:
            response = self._make_request('POST', self.ENDPOINTS['new_order'], params)
            logger.info(f"Market order placed successfully: Order ID {response.get('orderId')}")
            return response
        except BinanceAPIError as e:
            logger.error(f"Failed to place market order: {str(e)}")
            raise
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        time_in_force: str = 'GTC'
    ) -> Dict[str, Any]:
        """
        Place a limit order.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force ('GTC' = Good Till Cancel)
        
        Returns:
            Order response from API
        
        Raises:
            BinanceAPIError: If order placement fails
        """
        params = {
            'symbol': symbol,
            'side': side.upper(),
            'type': 'LIMIT',
            'timeInForce': time_in_force,
            'quantity': quantity,
            'price': price,
        }
        
        logger.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")
        
        try:
            response = self._make_request('POST', self.ENDPOINTS['new_order'], params)
            logger.info(f"Limit order placed successfully: Order ID {response.get('orderId')}")
            return response
        except BinanceAPIError as e:
            logger.error(f"Failed to place limit order: {str(e)}")
            raise
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get account information.
        
        Returns:
            Account data from API
        
        Raises:
            BinanceAPIError: If request fails
        """
        logger.info("Fetching account information")
        try:
            response = self._make_request('GET', self.ENDPOINTS['account'], {})
            logger.info(f"Account info retrieved: Balance = {response.get('totalWalletBalance', 'N/A')}")
            return response
        except BinanceAPIError as e:
            logger.error(f"Failed to fetch account info: {str(e)}")
            raise
    
    def get_ticker(self, symbol: str) -> Dict[str, Any]:
        """
        Get 24hr ticker price statistics.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
        
        Returns:
            Ticker data
        
        Raises:
            BinanceAPIError: If request fails
        """
        params = {'symbol': symbol}
        logger.info(f"Fetching ticker for {symbol}")
        try:
            response = self._make_request('GET', self.ENDPOINTS['ticker'], params, signed=False)
            logger.info(f"Ticker retrieved for {symbol}: {response.get('lastPrice', 'N/A')}")
            return response
        except BinanceAPIError as e:
            logger.error(f"Failed to fetch ticker: {str(e)}")
            raise
