"""
Order placement logic and result formatting.
Handles placing orders and formatting responses for display.
"""

from typing import Dict, Any, Tuple
from bot.client import BinanceClient, BinanceAPIError
from bot.validators import OrderValidator
from bot.logging_config import get_logger

logger = get_logger("trading_bot.orders")


class OrderResult:
    """Represents the result of an order placement"""
    
    def __init__(self, success: bool, message: str, data: Dict[str, Any] = None):
        self.success = success
        self.message = message
        self.data = data or {}
    
    def __str__(self) -> str:
        """String representation of order result"""
        result_str = "=" * 70 + "\n"
        result_str += f"{'ORDER PLACEMENT RESULT':^70}\n"
        result_str += "=" * 70 + "\n\n"
        
        if self.success:
            result_str += "✓ ORDER PLACED SUCCESSFULLY\n\n"
            result_str += self._format_success_details()
        else:
            result_str += f"✗ ORDER FAILED\n"
            result_str += f"Reason: {self.message}\n"
        
        result_str += "\n" + "=" * 70
        return result_str
    
    def _format_success_details(self) -> str:
        """Format successful order details"""
        details = ""
        
        # Key fields to display
        fields = [
            ('Symbol', 'symbol'),
            ('Order ID', 'orderId'),
            ('Side', 'side'),
            ('Type', 'type'),
            ('Status', 'status'),
            ('Quantity', 'origQty'),
            ('Executed Qty', 'executedQty'),
        ]
        
        # For LIMIT orders, include price info
        if self.data.get('type') == 'LIMIT':
            fields.extend([
                ('Price', 'price'),
                ('Avg Price', 'avgPrice'),
            ])
        
        for label, key in fields:
            value = self.data.get(key, 'N/A')
            
            # Format values
            if key in ['origQty', 'executedQty', 'price', 'avgPrice']:
                if value != 'N/A':
                    value = f"{float(value):.8f}".rstrip('0').rstrip('.')
            
            details += f"  {label:<15} : {value}\n"
        
        if self.data.get('updateTime'):
            details += f"  {'Time':<15} : {self.data['updateTime']}\n"
        
        return details


class OrderPlacer:
    """Handles order placement and validation"""
    
    def __init__(self, client: BinanceClient):
        """
        Initialize order placer with API client.
        
        Args:
            client: BinanceClient instance
        """
        self.client = client
        self.validator = OrderValidator()
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: str,
        price: str = None
    ) -> OrderResult:
        """
        Place an order with full validation.
        
        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT)
        
        Returns:
            OrderResult with success status and details
        """
        logger.info(f"Processing order request: {symbol} {side} {order_type} {quantity}")
        
        # Validate all parameters
        is_valid, error_msg, validated_params = self.validator.validate_order_request(
            symbol, side, order_type, quantity, price
        )
        
        if not is_valid:
            logger.error(f"Order validation failed: {error_msg}")
            return OrderResult(False, error_msg)
        
        # Log validated parameters
        logger.info(f"Order parameters validated: {validated_params}")
        
        # Place the order
        try:
            if validated_params['order_type'] == 'MARKET':
                response = self.client.place_market_order(
                    validated_params['symbol'],
                    validated_params['side'],
                    validated_params['quantity']
                )
            else:  # LIMIT
                response = self.client.place_limit_order(
                    validated_params['symbol'],
                    validated_params['side'],
                    validated_params['quantity'],
                    validated_params['price']
                )
            
            # Check for order errors in response
            if 'code' in response and response['code'] != 0:
                error_msg = response.get('msg', 'Unknown error')
                logger.error(f"API returned error: {error_msg}")
                return OrderResult(False, f"API Error: {error_msg}")
            
            success_msg = f"Order {response.get('orderId')} placed successfully"
            logger.info(success_msg)
            return OrderResult(True, success_msg, response)
        
        except BinanceAPIError as e:
            error_msg = f"Failed to place order: {str(e)}"
            logger.error(error_msg)
            return OrderResult(False, str(e))
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            return OrderResult(False, error_msg)
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get account information.
        
        Returns:
            Account data or empty dict if error
        """
        try:
            logger.info("Retrieving account information")
            return self.client.get_account_info()
        except BinanceAPIError as e:
            logger.error(f"Failed to get account info: {str(e)}")
            return {}
