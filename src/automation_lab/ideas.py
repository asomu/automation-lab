from __future__ import annotations

from automation_lab.models import AutomationIdea


DEFAULT_IDEAS = [
    AutomationIdea(
        name="PPT generation automation",
        goal="Turn a structured brief into a draft presentation and quality report.",
        inputs=["presentation brief", "audience", "key messages", "slide count"],
        outputs=["pptx deck", "run log", "quality checks"],
        validation=["slide count matches", "no empty title", "key messages are covered"],
        status="pilot",
    ),
    AutomationIdea(
        name="Image generation automation",
        goal="Create reusable prompt workflows for consistent image generation.",
        inputs=["subject", "style guide", "aspect ratio", "usage context"],
        outputs=["image prompt", "generated assets", "quality notes"],
        validation=["style consistency", "prompt completeness", "asset dimensions"],
    ),
    AutomationIdea(
        name="Video generation automation",
        goal="Convert a story brief into scene prompts, narration, and subtitle drafts.",
        inputs=["story outline", "target duration", "visual style", "voice tone"],
        outputs=["storyboard", "scene prompts", "narration script", "subtitle draft"],
        validation=["scene continuity", "duration fit", "message coverage"],
    ),
    AutomationIdea(
        name="Research-to-deck automation",
        goal="Summarize source material into a presentation-ready outline.",
        inputs=["source documents", "research question", "target audience"],
        outputs=["summary", "slide outline", "source list"],
        validation=["source traceability", "claim coverage", "audience fit"],
    ),
    AutomationIdea(
        name="Meeting-to-action automation",
        goal="Turn meeting notes into decisions, action items, and follow-up drafts.",
        inputs=["meeting transcript", "participant list", "project context"],
        outputs=["decision log", "action list", "follow-up email"],
        validation=["owner assigned", "due dates captured", "decisions separated"],
    ),
]


def list_default_ideas() -> list[AutomationIdea]:
    return list(DEFAULT_IDEAS)

