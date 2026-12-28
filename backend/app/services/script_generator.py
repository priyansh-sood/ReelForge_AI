from __future__ import annotations

from google import genai
from google.genai import types

from app.schemas.project import Project, Storyboard


class ScriptGenerationError(RuntimeError):
    """Raised when the configured LLM cannot produce a valid storyboard."""


class GeminiScriptGenerator:
    """Generate a validated ReelForge storyboard using Gemini structured output."""

    def __init__(self, api_key: str, model: str = "gemini-3.8-flash"):
        if not api_key:
            raise ValueError("Gemini API key is required")
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate(self, project: Project) -> Storyboard:
        prompt = f"""
You are the scriptwriter and creative director for ReelForge AI.
Create an original, engaging vertical short-form video plan.

PROJECT BRIEF
Idea: {project.prompt}
Duration: exactly {project.duration_seconds} seconds
Language: {project.language}
Tone: {project.tone}
Audience: {project.audience}

REQUIREMENTS
- Make the opening hook compelling within the first 2 seconds.
- Write narration that can be spoken naturally within the requested duration.
- Divide the video into 4 to 7 scenes.
- Scene timings must be contiguous, start at 0, and end exactly at {project.duration_seconds}.
- Every scene must have start_seconds >= 0 and end_seconds > start_seconds.
- Give every scene a concrete, production-ready visual description.
- Choose visual_type from: stock_video, stock_image, ai_image, ai_video, motion_graphics.
- Use on-screen text sparingly and keep it readable on a phone.
- Include a transition suggestion for every scene.
- Do not invent factual statistics, quotations, or sources. If the topic is factual, flag uncertain claims rather than fabricating them.
- The script and scene narration must be in {project.language}.
- Return a complete storyboard, not advice about making one.
""".strip()
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=Storyboard,
                    temperature=0.7,
                    max_output_tokens=5000,
                ),
            )
            if not response.text:
                raise ScriptGenerationError("The model returned an empty response")
            storyboard = Storyboard.model_validate_json(response.text)
            if storyboard.duration_seconds != project.duration_seconds:
                raise ScriptGenerationError(
                    "Generated storyboard duration did not match the project"
                )
            if not storyboard.scenes:
                raise ScriptGenerationError("The model returned no scenes")
            for scene in storyboard.scenes:
                if scene.end_seconds <= scene.start_seconds:
                    raise ScriptGenerationError(
                        f"Scene {scene.scene_id} has invalid timing"
                    )
            return storyboard
        except ScriptGenerationError:
            raise
        except Exception as exc:
            raise ScriptGenerationError(
                f"Storyboard generation failed: {exc}"
            ) from exc
