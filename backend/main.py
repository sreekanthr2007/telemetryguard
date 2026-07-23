import importlib
import pkgutil
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

# Import routes
from app.core.ingestion_service import router as ingestion_router
from app.simulator.telemetry_stream_replay import router as simulator_router
from app.core.websocket_broadcaster import broadcaster

# Auto-discover and register all detector plugins
import app.detectors.session_auth
import app.detectors.graph_compliance

for _, module_name, _ in pkgutil.walk_packages(app.detectors.session_auth.__path__, app.detectors.session_auth.__name__ + "."):
    importlib.import_module(module_name)

for _, module_name, _ in pkgutil.walk_packages(app.detectors.graph_compliance.__path__, app.detectors.graph_compliance.__name__ + "."):
    importlib.import_module(module_name)

app = FastAPI(
    title="TelemetryGuard API",
    description="AI-Driven Telemetry Correlation Agent for Banking Threat Detection (FinSpark'26)",
    version="1.0.0"
)

# CORS Setup for React Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(ingestion_router, prefix="/api", tags=["Ingestion"])
app.include_router(simulator_router, prefix="/api/simulator", tags=["Simulator"])

@app.get("/")
def read_root():
    return {
        "system": "TelemetryGuard",
        "status": "online",
        "description": "AI-Driven Cybersecurity Telemetry Correlation Engine"
    }

@app.websocket("/ws/alerts")
async def websocket_alerts(websocket: WebSocket):
    await broadcaster.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        broadcaster.disconnect(websocket)
