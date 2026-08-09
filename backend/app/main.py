from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api import assistant, documents, search, timeline, upload
from app.config.settings import settings
from app.database.init_db import init_db


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Intelligent Digital Identity Platform",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Create database tables on startup
@app.on_event("startup")
def startup():
    init_db()


# API routes
app.include_router(upload.router)
app.include_router(documents.router)
app.include_router(search.router)
app.include_router(timeline.router)
app.include_router(assistant.router)


# Frontend
FRONTEND_DIR = Path(__file__).resolve().parents[2] / "frontend"


app.mount(
    "/css",
    StaticFiles(directory=FRONTEND_DIR / "css"),
    name="css",
)

app.mount(
    "/js",
    StaticFiles(directory=FRONTEND_DIR / "js"),
    name="js",
)


@app.get("/", include_in_schema=False)
def serve_home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/index.html", include_in_schema=False)
def serve_index():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/pages/{page_name}", include_in_schema=False)
def serve_page(page_name: str):
    return FileResponse(FRONTEND_DIR / "pages" / page_name)


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version,
    }
