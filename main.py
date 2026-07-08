"""
Application entry point.
Run with: python main.py  OR  uvicorn main:app --reload
"""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

import uvicorn
from utils.config import get_settings

if __name__ == "__main__":
    settings = get_settings()
    uvicorn.run(
        "api.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.debug,
        log_level=settings.log_level.lower(),
    )
