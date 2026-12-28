from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Request

from app.schemas.project import ProjectStatus
from app.services.script_generator import (
    GeminiScriptGenerator,
    ScriptGenerationError,
)

router = APIRouter()


@router.post("/projects/{project_id}/generate-storyboard")
def generate_storyboard(project_id: str, request: Request):
    """Generate and save a draft storyboard. It is not approved automatically."""
    project = request.app.state.project_store.get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    settings = request.app.state.settings
    if not settings.gemini_api_key:
        raise HTTPException(
            status_code=503,
            detail=(
                "Gemini is not configured. Add GEMINI_API_KEY to "
                "backend/.env and restart the API."
            ),
        )

    try:
        generator = GeminiScriptGenerator(
            api_key=settings.gemini_api_key,
            model=settings.gemini_model,
        )
        storyboard = generator.generate(project)
    except ScriptGenerationError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    project.storyboard = storyboard
    project.status = ProjectStatus.AWAITING_APPROVAL
    project.updated_at = datetime.now(timezone.utc)
    project.revision += 1
    return request.app.state.project_store.save(project)
