from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "ReelForge AI"
    app_env: str = "development"
    data_dir: Path = Path("../storage")
    gpu_worker_url: str | None = None
    gpu_worker_token: str | None = None
    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.8-flash"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def resolved_data_dir(self) -> Path:
        path = self.data_dir
        if not path.is_absolute():
            path = (Path(__file__).resolve().parents[2] / path).resolve()
        path.mkdir(parents=True, exist_ok=True)
        return path


settings = Settings()
