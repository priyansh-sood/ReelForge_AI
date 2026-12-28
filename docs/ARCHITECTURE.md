# ReelForge AI — Architecture

## Deployment direction: cloud-GPU-first, local control plane

During early development, the Mac runs the FastAPI control plane, local JSON project store, and API documentation. Heavy inference is intended to run on remote workers after that infrastructure is implemented.

```text
Browser / Next.js frontend (planned)
          |
          v
FastAPI control plane
  |-- Project store (JSON for MVP)
  |-- Gemini script/storyboard service (integrated in v0.2)
  |-- Creator approval gate
  |-- GPU worker adapter (scaffold)
          |
          +---- Remote GPU worker (Modal planned)
          |
          +---- Research and asset provenance (planned)
          |
          +---- Voice / music / SFX (planned)
          |
          +---- Remotion + FFmpeg rendering (planned)
```

## Current implementation

- FastAPI routes for health, GPU status, project creation/list/retrieval, storyboard saving, and project approval.
- JSON file persistence for local development.
- Gemini structured-output integration for draft storyboard generation.
- Pydantic models for project and scene data.
- A remote GPU worker client contract; there is no deployed Modal worker yet.

## GPU worker constraints

Notebook GPUs are ephemeral interactive compute, not dependable always-on services. The application should not assume a notebook remains connected. A future worker integration should:

- Persist inputs, checkpoints, outputs, and job state outside ephemeral runtimes.
- Make jobs resumable and safe to retry.
- Require authenticated HTTPS requests.
- Use bounded task timeouts and explicit resource budgets.
- Store large media in object storage rather than embedding it in JSON.

## Expected worker contract

- `GET /health` — worker availability and capabilities.
- `POST /jobs` — submit a task and receive a durable job identifier.
- `GET /jobs/{job_id}` — inspect job status.
- `GET /jobs/{job_id}/artifacts` — retrieve an output manifest.

## Human approval gate

Script and storyboard generation must stop for creator review. Expensive asset generation and rendering must not begin until the storyboard is approved.

## Project source of truth

The structured project should remain authoritative. Scenes should have stable IDs. The future data model should retain the source prompt, script, storyboard, assets, license/provenance, audio tracks, caption styles, transitions, render settings, and revision history.

## Next engineering priorities

1. Strengthen model output validation: positive scene durations, contiguous timing, total duration, scene count, and narrative coverage.
2. Add mocked tests for Gemini success, malformed output, missing credentials, and provider errors.
3. Add research provenance and asset licensing metadata.
4. Implement durable asynchronous jobs and a remote GPU worker.
5. Build audio and video rendering workflows.
