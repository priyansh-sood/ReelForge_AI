from datetime import datetime, timezone
from uuid import uuid4

from fastapi import APIRouter, HTTPException, Request

from app.schemas.project import Project, ProjectCreate, ProjectStatus, Storyboard

router = APIRouter()


@router.get("/health")
def health(request: Request):
    return {"status": "ok", "app": "ReelForge AI", "version": "0.2.0"}


@router.get("/gpu/status")
async def gpu_status(request: Request):
    return await request.app.state.gpu_worker.health()


@router.post("/projects", response_model=Project, status_code=201)
def create_project(body: ProjectCreate, request: Request):
    project = Project(
        project_id=f"rf_{uuid4().hex[:12]}",
        prompt=body.prompt,
        duration_seconds=body.duration_seconds,
        language=body.language,
        tone=body.tone,
        audience=body.audience,
        reference_url=body.reference_url,
        status=ProjectStatus.DRAFT,
    )
    return request.app.state.project_store.save(project)


@router.get("/projects", response_model=list[Project])
def list_projects(request: Request):
    return request.app.state.project_store.list()


@router.get("/projects/{project_id}", response_model=Project)
def get_project(project_id: str, request: Request):
    project = request.app.state.project_store.get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.put("/projects/{project_id}/storyboard", response_model=Project)
def save_storyboard(project_id: str, storyboard: Storyboard, request: Request):
    project = request.app.state.project_store.get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    if storyboard.duration_seconds != project.duration_seconds:
        raise HTTPException(
            status_code=422,
            detail="Storyboard duration must match the project duration",
        )
    project.storyboard = storyboard
    project.status = ProjectStatus.AWAITING_APPROVAL
    project.updated_at = datetime.now(timezone.utc)
    project.revision += 1
    return request.app.state.project_store.save(project)


@router.post("/projects/{project_id}/approve", response_model=Project)
def approve_project(project_id: str, request: Request):
    project = request.app.state.project_store.get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    if project.storyboard is None:
        raise HTTPException(
            status_code=409,
            detail="Create and save a storyboard before approval",
        )
    project.status = ProjectStatus.APPROVED
    project.updated_at = datetime.now(timezone.utc)
    project.revision += 1
    return request.app.state.project_store.save(project)
