"""
Vercel Serverless Function entry point.

Vercel's Python runtime natively supports ASGI apps (like FastAPI).
No Mangum needed — just export the app variable.

We wrap the existing FastAPI app to strip the /api prefix,
since the backend routes are defined without it.
"""

import sys
from pathlib import Path

# Add backend source to Python path so imports resolve correctly
backend_path = str(Path(__file__).resolve().parent.parent / "backend" / "souhail-edge-sim")
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.main import app as backend_app

# Create a wrapper app that mounts the backend under /api
# This way /api/auth/login -> backend sees /auth/login
app = FastAPI()

# CORS must be on the outer app too
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/api", backend_app)
