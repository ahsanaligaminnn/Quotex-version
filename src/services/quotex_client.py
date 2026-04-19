from src.api.real_quotex import REAL_QUOTEX

class QuotexClient:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def get_signal(self, market, timeframe):
        """Get REAL signal from YOUR account"""
        return REAL_QUOTEX.get_real_signal(market, timeframe)
    
    @classmethod
    def connect_account(cls):
        """Connect once at startup"""
        return REAL_QUOTEX.connect()