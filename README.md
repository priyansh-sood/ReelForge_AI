# ReelForge AI

**An AI-native short-form video creation agent for Instagram Reels and YouTube Shorts.**

ReelForge AI is an early-stage project exploring how an AI agent can turn a natural-language idea into an original, polished 30–45 second vertical video. The intended workflow combines research, scriptwriting, storyboard planning, licensed or generated visuals, voiceover, sound design, and programmatic editing—with creator approval before production.

> **Development status:** Early development (v0.2). The current repository contains a FastAPI backend foundation, local project persistence, project/storyboard endpoints, and a Gemini-powered storyboard-generation route. End-to-end video rendering is not implemented yet.

## Current capabilities

| Area | Status |
|---|---|
| FastAPI backend and Swagger UI | Implemented |
| Project creation and retrieval | Implemented |
| JSON-based local project persistence | Implemented |
| Storyboard save and approval endpoints | Implemented |
| Gemini script/storyboard generation endpoint | Integrated; output validation needs hardening |
| Remote GPU worker adapter | Scaffold only; Modal not connected |
| Research and source attribution | Planned |
| Stock/AI visual acquisition and generation | Planned |
| Voiceover, music, SFX and captions | Planned |
| Remotion/FFmpeg video composition | Planned |
| Conversational scene-level revisions | Planned |
| Next.js frontend | Planned |

## Product principles

- **Creator control:** generated scripts and storyboards should be reviewed before production.
- **Originality and provenance:** publicly viewable media is not automatically licensed for reuse. Reference videos guide high-level editing style; do not copy their footage, scripts, branding, or copyrighted music.
- **Factual reliability:** informative videos should be grounded in research and retain source notes.
- **Recoverability:** generation and rendering workflows should support checkpoints, retries, and durable artifact storage.

## Architecture

The intended system is modular so model and infrastructure providers can be replaced independently.

```text
Creator
  |
  v
Next.js + Tailwind frontend                 (planned)
  |
  v
FastAPI backend
  |
  +--> Project and storyboard management    (implemented)
  +--> Gemini script/storyboard generation  (integrated in v0.2)
  +--> Research and source tracking          (planned)
  +--> Asset planning and acquisition       (planned)
  +--> Cloud GPU worker (Modal)              (planned)
  +--> Voice, music and sound design         (planned)
  +--> Remotion + FFmpeg composition         (planned)
  |
  v
Rendered vertical video                     (planned)
```

**Current technology choices**
- Python, FastAPI and Pydantic for the backend and API schemas.
- Google Gemini API through the Google Gen AI Python SDK for text/storyboard generation.
- JSON files for local development persistence.
- FastAPI Swagger UI for API exploration.
- LangGraph, Modal, Remotion and FFmpeg are planned components, not yet integrated end-to-end.

## Getting started

### Prerequisites
- Python 3.11+
- pip
- Google AI Studio API key for Gemini generation

### 1. Clone
```bash
git clone https://github.com/priyansh-sood/ReelForge_AI.git
cd ReelForge_AI
```

### 2. Install backend dependencies
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

### 3. Configure secrets
```bash
cp .env.example .env
```

Add your own key to `backend/.env`:
```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash
```

Never commit `.env`, API keys, access tokens, or other credentials. The committed `.env.example` should contain placeholders only.

### 4. Run the API
From `backend/`:
```bash
uvicorn app.main:app --reload
```

- Swagger UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/api/v1/health

## API workflow

The current API exposes project and storyboard operations under `/api/v1`:

1. `POST /projects` — create a project.
2. `POST /projects/{project_id}/generate-storyboard` — request a Gemini-generated storyboard.
3. Review the storyboard response.
4. `POST /projects/{project_id}/approve` — approve only after review.
5. `GET /projects/{project_id}` — retrieve the project.

Example create-project body:
```json
{
  "prompt": "Explain how large language models work in a visually engaging way.",
  "duration_seconds": 40,
  "language": "English",
  "tone": "curious and cinematic",
  "audience": "college students"
}
```

Generation currently depends on a valid Gemini API key. Generated model output is validated against Pydantic schemas; scene-timing validation and retry behavior are an active improvement area.

## Tests

From `backend/` with the virtual environment active:
```bash
python -m pytest -v
```

The initial API test suite currently covers health and project creation. Additional tests are needed for provider failures, generated storyboard validation, scene timing, and approval behavior.

## Repository structure

```text
ReelForge_AI/
├── backend/
│   ├── app/
│   │   ├── api/          # API routes
│   │   ├── core/         # Configuration
│   │   ├── schemas/      # Pydantic models
│   │   ├── services/     # Project and generation services
│   │   └── workers/      # External worker clients
│   ├── tests/
│   ├── .env.example
│   └── requirements.txt
├── docs/                 # Architecture notes
├── storage/              # Local runtime data
├── .gitignore
└── README.md
```

## Roadmap

### Phase 1 — Reliable creative planning
- Harden Gemini output validation and retry behavior.
- Enforce positive, ordered, contiguous scene timings within the requested duration.
- Add tests for malformed model output and provider errors.
- Improve storyboard quality and reference-reel analysis.

### Phase 2 — Research and visual assets
- Research topics with source citations.
- Add asset search, licensing checks, and provenance metadata.
- Support user uploads and generated visual assets.

### Phase 3 — Audio and video production
- Add voiceover, background music, sound effects, and subtitles.
- Deploy a Modal worker for supported heavy inference.
- Compose videos with Remotion and FFmpeg.

### Phase 4 — Creator experience
- Build a Next.js interface.
- Add job progress, checkpoints, retries, and artifact management.
- Support targeted conversational revisions and export-ready output.

## Security and media use

- Keep API keys in local environment files or a secrets manager.
- Never commit `.env`, credentials, tokens, virtual environments, or private user media.
- Do not assume social media content is reusable because it is publicly viewable.
- Use reference videos to analyze editing style, not to reproduce their protected creative assets.
- Track source URLs and usage rights for external media.

## Project note

ReelForge AI is an experimental engineering project under active development. Features marked as planned are not yet available. Review generated scripts, claims, and media rights before publishing.
