from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import assistant, documents, search, timeline, upload
from app.config.settings import settings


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


app.include_router(upload.router)
app.include_router(documents.router)
app.include_router(search.router)
app.include_router(timeline.router)
app.include_router(assistant.router)


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version,
    }