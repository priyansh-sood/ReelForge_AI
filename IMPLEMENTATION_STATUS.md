# Implementation Status

## Implemented

- FastAPI application and Swagger UI.
- Health and GPU worker status endpoints.
- Create, list, and retrieve projects.
- JSON-file persistence for local development.
- Save storyboard and approve project endpoints.
- Pydantic project and scene schemas.
- Gemini SDK configuration through environment variables.
- Gemini structured-output storyboard generation endpoint.
- Human approval is still required after storyboard generation.
- Initial API tests for health and project creation.

## Known limitations

- Scene timing validation is incomplete. A Gemini response with invalid timing can fail schema validation; retries and stronger timing normalization are not implemented yet.
- Only the initial API tests have been run successfully (2 passed). Dedicated Gemini route tests are not currently included.
- The GPU worker client is an adapter only; no Modal worker has been deployed.
- There is no end-to-end video or audio generation/rendering pipeline.
- No Next.js frontend or conversational revision interface exists yet.

## Not implemented yet

- LangGraph orchestration.
- Research and citation capture.
- Stock-media search, usage-rights validation, and asset provenance manifests.
- AI image/video generation.
- TTS, music, sound effects, and subtitle rendering.
- Remotion compositions and FFmpeg rendering.
- Frontend, durable job queue, and cloud object storage.

These are separate future milestones. The current repository is a working backend foundation, not a finished video generator.
