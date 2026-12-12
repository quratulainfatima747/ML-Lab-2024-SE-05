"""Vercel entrypoint compatibility wrapper.
The actual FastAPI application is maintained in api.main.
"""
from api.main import app

__all__ = ["app"]
