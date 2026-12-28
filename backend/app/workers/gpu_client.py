"""Remote GPU worker contract.

Notebook GPUs are ephemeral. The API must not assume a notebook is always online.
A production worker should expose an authenticated HTTPS endpoint and durable job
status. For the prototype, submit batch experiments manually and persist outputs.
"""
from dataclasses import dataclass
from typing import Any

import httpx


@dataclass
class GPUWorkerClient:
    base_url: str | None
    token: str | None

    @property
    def configured(self) -> bool:
        return bool(self.base_url and self.token)

    async def health(self) -> dict[str, Any]:
        if not self.configured:
            return {
                "configured": False,
                "available": False,
                "message": "No remote GPU worker configured.",
            }
        headers = {"Authorization": f"Bearer {self.token}"}
        try:
            async with httpx.AsyncClient(timeout=8) as client:
                response = await client.get(
                    f"{self.base_url.rstrip('/')}/health",
                    headers=headers,
                )
                response.raise_for_status()
                return {
                    "configured": True,
                    "available": True,
                    "worker": response.json(),
                }
        except (httpx.HTTPError, ValueError) as exc:
            return {
                "configured": True,
                "available": False,
                "message": str(exc),
            }

    async def submit(
        self,
        task_type: str,
        payload: dict[str, Any],
    ) -> dict[str, Any]:
        if not self.configured:
            raise RuntimeError(
                "GPU worker is not configured. Configure GPU_WORKER_URL and "
                "GPU_WORKER_TOKEN before submitting remote jobs."
            )
        headers = {"Authorization": f"Bearer {self.token}"}
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(
                f"{self.base_url.rstrip('/')}/jobs",
                headers=headers,
                json={"task_type": task_type, "payload": payload},
            )
            response.raise_for_status()
            return response.json()
