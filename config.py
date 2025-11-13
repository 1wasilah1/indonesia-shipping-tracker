import os
from typing import Dict, Any

class Config:
    # API Configuration
    API_TITLE = "Indonesia Shipping Tracker API"
    API_VERSION = "1.0.0"
    API_DESCRIPTION = "API untuk tracking resi pengiriman dari berbagai ekspedisi di Indonesia"
    
    # Server Configuration
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", 8000))
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    
    # External API Keys (Optional)
    BINDERBYTE_API_KEY = os.getenv("BINDERBYTE_API_KEY", "")
    
    # Rate Limiting
    RATE_LIMIT_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", 100))
    RATE_LIMIT_WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", 3600))  # 1 hour
    
    # Timeout Configuration
    REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", 30))
    
    @classmethod
    def get_settings(cls) -> Dict[str, Any]:
        return {
            "title": cls.API_TITLE,
            "version": cls.API_VERSION,
            "description": cls.API_DESCRIPTION,
            "host": cls.HOST,
            "port": cls.PORT,
            "debug": cls.DEBUG
        }