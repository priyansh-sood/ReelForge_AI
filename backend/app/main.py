from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.api.generation_routes import router as generation_router
from app.core.config import settings
from app.services.project_store import ProjectStore
from app.workers.gpu_client import GPUWorkerClient

app = FastAPI(title=settings.app_name, version="0.2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.state.project_store = ProjectStore(settings.resolved_data_dir)
app.state.gpu_worker = GPUWorkerClient(
    settings.gpu_worker_url,
    settings.gpu_worker_token,
)
app.state.settings = settings

app.include_router(router, prefix="/api/v1")
app.include_router(generation_router, prefix="/api/v1")
