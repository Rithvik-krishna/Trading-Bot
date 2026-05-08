"""
Input validators for trading orders.
Validates symbols, sides, order types, quantities, and prices.
"""

import re
from typing import Tuple
from enum import Enum
from bot.logging_config import get_logger

logger = get_logger("trading_bot.validators")


class OrderSide(str, Enum):
    """Valid order sides"""
    BUY = "BUY"
    SELL = "SELL"


class OrderType(str, Enum):
    """Valid order types"""
    MARKET = "MARKET"
    LIMIT = "LIMIT"


class OrderValidator:
    """Validates order parameters"""
    
    # Binance symbol format: 2+ uppercase letters/numbers + USDT
    SYMBOL_PATTERN = re.compile(r'^[A-Z0-9]{2,}USDT$')
    
    # Common trading pairs (for quick validation)
    COMMON_SYMBOLS = {
        'BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'ADAUSDT', 'DOGEUSDT',
        'XRPUSDT', 'SOLusdt', 'MATICUSDT', 'AVAXUSDT', 'LINKUSDT'
    }
    
    @staticmethod
    def validate_symbol(symbol: str) -> Tuple[bool, str]:
        """
        Validate trading symbol format.
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not symbol:
            return False, "Symbol cannot be empty"
        
        symbol = symbol.upper().strip()
        
        if not OrderValidator.SYMBOL_PATTERN.match(symbol):
            return False, (
                f"Invalid symbol format: '{symbol}'. "
                "Expected format: [ASSET]USDT (e.g., BTCUSDT)"
            )
        
        logger.info(f"Symbol validated: {symbol}")
        return True, ""
    
    @staticmethod
    def validate_side(side: str) -> Tuple[bool, str]:
        """
        Validate order side (BUY or SELL).
        
        Args:
            side: Order side ('BUY' or 'SELL')
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not side:
            return False, "Side cannot be empty"
        
        side = side.upper().strip()
        
        try:
            OrderSide(side)
            logger.info(f"Side validated: {side}")
            return True, ""
        except ValueError:
            return False, (
                f"Invalid side: '{side}'. "
                f"Must be one of: {', '.join([s.value for s in OrderSide])}"
            )
    
    @staticmethod
    def validate_order_type(order_type: str) -> Tuple[bool, str]:
        """
        Validate order type (MARKET or LIMIT).
        
        Args:
            order_type: Order type ('MARKET' or 'LIMIT')
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not order_type:
            return False, "Order type cannot be empty"
        
        order_type = order_type.upper().strip()
        
        try:
            OrderType(order_type)
            logger.info(f"Order type validated: {order_type}")
            return True, ""
        except ValueError:
            return False, (
                f"Invalid order type: '{order_type}'. "
                f"Must be one of: {', '.join([t.value for t in OrderType])}"
            )
    
    @staticmethod
    def validate_quantity(quantity: str) -> Tuple[bool, str, float]:
        """
        Validate order quantity.
        
        Args:
            quantity: Order quantity as string
        
        Returns:
            Tuple of (is_valid, error_message, quantity_float)
        """
        if not quantity:
            return False, "Quantity cannot be empty", 0.0
        
        try:
            qty_float = float(quantity)
            if qty_float <= 0:
                return False, "Quantity must be greater than 0", 0.0
            if qty_float < 0.001:  # Binance minimum
                return False, "Quantity is too small (minimum: 0.001)", 0.0
            
            logger.info(f"Quantity validated: {qty_float}")
            return True, "", qty_float
        except ValueError:
            return False, f"Invalid quantity: '{quantity}'. Must be a number", 0.0
    
    @staticmethod
    def validate_price(price: str, for_limit_order: bool = True) -> Tuple[bool, str, float]:
        """
        Validate order price.
        
        Args:
            price: Price as string
            for_limit_order: Whether this is for a LIMIT order
        
        Returns:
            Tuple of (is_valid, error_message, price_float)
        """
        if for_limit_order and not price:
            return False, "Price is required for LIMIT orders", 0.0
        
        if not price:
            # Price is optional for MARKET orders
            return True, "", 0.0
        
        try:
            price_float = float(price)
            if price_float <= 0:
                return False, "Price must be greater than 0", 0.0
            
            logger.info(f"Price validated: {price_float}")
            return True, "", price_float
        except ValueError:
            return False, f"Invalid price: '{price}'. Must be a number", 0.0
    
    @staticmethod
    def validate_order_request(
        symbol: str,
        side: str,
        order_type: str,
        quantity: str,
        price: str = None
    ) -> Tuple[bool, str, dict]:
        """
        Validate complete order request.
        
        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT)
        
        Returns:
            Tuple of (is_valid, error_message, validated_params_dict)
        """
        validated_params = {}
        
        # Validate symbol
        is_valid, error = OrderValidator.validate_symbol(symbol)
        if not is_valid:
            return False, error, {}
        validated_params['symbol'] = symbol.upper().strip()
        
        # Validate side
        is_valid, error = OrderValidator.validate_side(side)
        if not is_valid:
            return False, error, {}
        validated_params['side'] = side.upper().strip()
        
        # Validate order type
        is_valid, error = OrderValidator.validate_order_type(order_type)
        if not is_valid:
            return False, error, {}
        validated_params['order_type'] = order_type.upper().strip()
        
        # Validate quantity
        is_valid, error, qty_float = OrderValidator.validate_quantity(quantity)
        if not is_valid:
            return False, error, {}
        validated_params['quantity'] = qty_float
        
        # Validate price (required for LIMIT orders)
        is_limit = validated_params['order_type'] == 'LIMIT'
        is_valid, error, price_float = OrderValidator.validate_price(price, for_limit_order=is_limit)
        if not is_valid:
            return False, error, {}
        if is_limit:
            validated_params['price'] = price_float
        
        logger.info(f"Order request fully validated: {validated_params}")
        return True, "", validated_params
