# IgranSense

IgranSense is an irrigation decision-support platform for Mediterranean agriculture. It combines field readings, NDVI-style snapshots, sensor information, and agronomic rules with a role-based dashboard.

![Farmer dashboard](screenshots_frontend/farmer_dashboard.png)

## Features

- Farmer field overview and detailed field views
- Soil moisture, temperature, humidity, and sensor readings
- Irrigation alerts and alert filtering
- NDVI and field-health information
- Enterprise and administrator dashboards
- User, organization, sensor, and diagnostics management
- FastAPI JSON data API
- React/Vite frontend

## Repository layout

```text
api/                         Vercel ASGI entry point
backend/souhail-edge-sim/    FastAPI application and JSON data
frontend/                    React and Vite dashboard
docs/                        Architecture, roadmap, hardware, and project notes
screenshots_frontend/        Interface screenshots
```

## Requirements

- Python 3.10+
- Node.js 20+
- npm 10+

## Run locally

Create the Python environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start the backend from `backend/souhail-edge-sim`:

```bash
cd backend/souhail-edge-sim
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Start the frontend in another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the Vite URL printed in the terminal, normally `http://localhost:5173`.

## Vercel entry point

`api/index.py` exposes the FastAPI application under `/api` for serverless deployment.

## Additional documentation

- [Quick start](QUICKSTART.md)
- [Setup guide](SETUP.md)
- [Launch notes](launch.md)
- [Backend README](backend/souhail-edge-sim/README.md)
- [Frontend README](frontend/README.md)
