#!/usr/bin/env python3
"""
Script untuk menjalankan API server
"""

import uvicorn
from config import Config

if __name__ == "__main__":
    config = Config.get_settings()
    
    uvicorn.run(
        "main:app",
        host=config["host"],
        port=config["port"],
        reload=config["debug"],
        log_level="info" if not config["debug"] else "debug"
    )