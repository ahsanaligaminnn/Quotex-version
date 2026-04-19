"""
Quotex API wrapper - REAL DATA ONLY
This wrapper ONLY uses real Quotex API - NO SIMULATION.
"""

from typing import Dict, Optional, Any, List
from .quotex_real_api import QuotexRealAPI

class QuotexAPI:
    """
    Quotex API wrapper - REAL DATA ONLY
    NO SIMULATION OR DUMMY DATA ALLOWED.
    """
    
    def __init__(self, use_real_api: bool = True):
        """
        Initialize Quotex API wrapper - REAL ONLY.
        
        Args:
            use_real_api (bool): Must be True - no simulation allowed
        """
        if not use_real_api:
            raise ValueError("❌ SIMULATION NOT ALLOWED - REAL DATA ONLY")
        
        self.real_api = None
        self.connected = False
        self.valid_timeframes = [1, 5, 10, 15, 30, 60]
        
        try:
            self.real_api = QuotexRealAPI()
            print("🔗 Real Quotex API wrapper initialized - LIVE DATA ONLY")
        except Exception as e:
            print(f"❌ Real API initialization failed: {str(e)}")
            raise Exception("❌ Cannot initialize without real API connection")
    
    def get_signal(self, asset: str, timeframe: int = 1) -> Optional[Dict[str, Any]]:
        """
        Get real trading signal from Quotex - NO SIMULATION.
        
        Args:
            asset (str): Asset symbol (e.g., 'EURUSD')
            timeframe (int): Timeframe in minutes
            
        Returns:
            Optional[Dict[str, Any]]: Real signal data from Quotex or None
        """
        if timeframe not in self.valid_timeframes:
            print(f"❌ Invalid timeframe: {timeframe}. Valid: {self.valid_timeframes}")
            return None
        
        if not self.real_api:
            print("❌ Not connected to real Quotex")
            return None
        
        try:
            signal = self.real_api.get_signal(asset, timeframe)
            if signal:
                return signal
            else:
                return None
        except Exception as e:
            print(f"❌ Real signal error: {str(e)}")
            return None