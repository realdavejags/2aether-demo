from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from data.database import engine, Base

# 🔥 Routers
from api.routes.events_routes import router as events_router
from api.routes.whisper_routes import router as whisper_router
from api.routes.intelligence_routes import router as intelligence_router
from api.routes.dashboard_routes import router as dashboard_router
from api.routes.event_ingest import router as event_ingest_router
# Wired Dec 2026: endpoints the frontend calls
from api.routes.issues_routes import router as issues_router
from api.routes.health_routes import router as health_router
from api.routes.chatbot_routes import router as chatbot_router


# -----------------------------------------------------
# Database Initialization
# -----------------------------------------------------

Base.metadata.create_all(bind=engine)


# -----------------------------------------------------
# FastAPI App
# -----------------------------------------------------

app = FastAPI(title="2Aether QA Intelligence Platform")


# -----------------------------------------------------
# CORS
# -----------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------------------------------
# Static frontend (deploy): when frontend/dist exists, this
# single server hosts both the UI and the API on one port.
# Local dev without a built frontend behaves exactly as before.
# -----------------------------------------------------
import os
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

_DIST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend", "dist")
_HAS_UI = os.path.isfile(os.path.join(_DIST, "index.html"))


# -----------------------------------------------------
# Root Endpoint
# -----------------------------------------------------

@app.get("/")
def root():
    if _HAS_UI:
        return FileResponse(os.path.join(_DIST, "index.html"))
    return {"message": "2Aether QA Intelligence Platform API is running"}

# -----------------------------------------------------
# Middleware
# -----------------------------------------------------

@app.middleware("http")
async def capture_errors(request, call_next):
    try:
        response = await call_next(request)
        return response
    except Exception as e:
        import requests
        requests.post("http://127.0.0.1:8000/event", json={
            "type": "backend_error",
            "message": str(e),
            "endpoint": str(request.url)
        })
        raise e

# -----------------------------------------------------
# Routers
# -----------------------------------------------------

app.include_router(events_router)
app.include_router(whisper_router)
app.include_router(intelligence_router)
app.include_router(dashboard_router)
app.include_router(event_ingest_router)
app.include_router(issues_router)
app.include_router(health_router)
app.include_router(chatbot_router)


# SPA catch-all: registered LAST so it never shadows the API
if _HAS_UI:
    app.mount("/assets", StaticFiles(directory=os.path.join(_DIST, "assets")), name="assets")

    @app.get("/{full_path:path}", include_in_schema=False)
    def serve_spa(full_path: str):
        candidate = os.path.join(_DIST, full_path)
        if full_path and os.path.isfile(candidate):
            return FileResponse(candidate)
        return FileResponse(os.path.join(_DIST, "index.html"))
