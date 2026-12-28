from datetime import datetime, timezone
from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class ProjectStatus(str, Enum):
    DRAFT = "draft"
    PLANNING = "planning"
    AWAITING_APPROVAL = "awaiting_approval"
    APPROVED = "approved"
    GENERATING = "generating"
    RENDERED = "rendered"
    FAILED = "failed"


class Scene(BaseModel):
    scene_id: str
    start_seconds: float = Field(ge=0)
    end_seconds: float = Field(gt=0)
    narration: str
    visual_description: str
    visual_type: Literal[
        "stock_video",
        "stock_image",
        "ai_image",
        "ai_video",
        "motion_graphics",
        "user_asset",
    ]
    on_screen_text: str = ""
    transition: str = "cut"
    asset_ids: list[str] = Field(default_factory=list)


class Storyboard(BaseModel):
    title: str
    hook: str
    script: str
    language: str = "English"
    target_audience: str = "General audience"
    tone: str = "Engaging"
    duration_seconds: int = Field(default=40, ge=30, le=45)
    scenes: list[Scene] = Field(default_factory=list)


class ProjectCreate(BaseModel):
    prompt: str = Field(min_length=8, max_length=3000)
    duration_seconds: int = Field(default=40, ge=30, le=45)
    language: str = "English"
    tone: str = "Engaging"
    audience: str = "General audience"
    reference_url: str | None = None


class Project(BaseModel):
    project_id: str
    prompt: str
    duration_seconds: int
    language: str
    tone: str
    audience: str
    reference_url: str | None = None
    status: ProjectStatus = ProjectStatus.DRAFT
    storyboard: Storyboard | None = None
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)
    revision: int = 1
