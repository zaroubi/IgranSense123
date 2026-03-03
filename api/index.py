"""
Vercel Serverless Function entry point.

Wraps the FastAPI app using Mangum to handle Vercel's
serverless function invocations.

Vercel routes /api/* to this function, but the FastAPI app
defines routes without the /api prefix (e.g. /auth/login, /fields).
We strip the /api prefix so FastAPI can match its routes.
"""

import sys
from pathlib import Path

# Add backend source to Python path so imports resolve correctly
backend_path = str(Path(__file__).resolve().parent.parent / "backend" / "souhail-edge-sim")
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

from mangum import Mangum
from app.main import app

# Mangum adapter converts ASGI (FastAPI) to AWS Lambda / Vercel handler
_mangum_handler = Mangum(app, lifespan="off", api_gateway_base_path="/api")


def handler(event, context):
    """
    Vercel serverless handler.
    Strips the /api prefix from the request path before passing to FastAPI.
    """
    # Strip /api prefix from the path for Vercel's HTTP event format
    if "path" in event and event["path"].startswith("/api"):
        event["path"] = event["path"][4:] or "/"

    # Also handle rawPath if present (API Gateway v2 format)
    if "rawPath" in event and event["rawPath"].startswith("/api"):
        event["rawPath"] = event["rawPath"][4:] or "/"

    return _mangum_handler(event, context)
