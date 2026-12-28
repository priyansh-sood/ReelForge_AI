import json
from pathlib import Path
from threading import RLock

from app.schemas.project import Project


class ProjectStore:
    """Small JSON-file store for the local MVP; replace with SQLite when needed."""

    def __init__(self, root: Path):
        self.root = root / "projects"
        self.root.mkdir(parents=True, exist_ok=True)
        self._lock = RLock()

    def _path(self, project_id: str) -> Path:
        return self.root / f"{project_id}.json"

    def save(self, project: Project) -> Project:
        with self._lock:
            self._path(project.project_id).write_text(
                project.model_dump_json(indent=2),
                encoding="utf-8",
            )
        return project

    def get(self, project_id: str) -> Project | None:
        path = self._path(project_id)
        if not path.exists():
            return None
        return Project.model_validate_json(path.read_text(encoding="utf-8"))

    def list(self) -> list[Project]:
        projects = [
            Project.model_validate_json(p.read_text(encoding="utf-8"))
            for p in self.root.glob("*.json")
        ]
        return sorted(projects, key=lambda p: p.created_at, reverse=True)
