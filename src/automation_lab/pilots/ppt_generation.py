from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from automation_lab.brief import PptBrief, load_ppt_brief
from automation_lab.models import PilotRun
from automation_lab.pptx_writer import SlideSpec, write_pptx


def run_ppt_generation(input_path: Path | str, output_dir: Path | str = "outputs/ppt_generation") -> PilotRun:
    brief = load_ppt_brief(input_path)
    slides = build_slides(brief)

    output_root = Path(output_dir)
    output_root.mkdir(parents=True, exist_ok=True)
    slug = _slugify(brief.title)
    pptx_path = output_root / f"{slug}.pptx"
    log_path = output_root / f"{slug}.json"

    write_pptx(pptx_path, slides)
    checks = {
        "slide_count_matches": len(slides) == brief.slide_count,
        "titles_present": all(slide.title.strip() for slide in slides),
        "key_messages_covered": all(
            any(message in bullet for slide in slides for bullet in slide.bullets)
            for message in brief.key_messages
        ),
    }
    run = PilotRun(
        pilot_name="ppt_generation",
        success=all(checks.values()),
        output_path=pptx_path,
        log_path=log_path,
        checks=checks,
        message="PPT pilot completed" if all(checks.values()) else "PPT pilot completed with failed checks",
    )

    log_path.write_text(
        json.dumps(
            {
                **run.as_dict(),
                "input_path": str(input_path),
                "created_at": datetime.now(timezone.utc).isoformat(),
                "brief": {
                    "title": brief.title,
                    "audience": brief.audience,
                    "goal": brief.goal,
                    "slide_count": brief.slide_count,
                    "tone": brief.tone,
                    "key_messages": brief.key_messages,
                    "sections": brief.sections,
                },
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    return run


def build_slides(brief: PptBrief) -> list[SlideSpec]:
    slides = [
        SlideSpec(
            title=brief.title,
            bullets=[
                f"Audience: {brief.audience}",
                f"Goal: {brief.goal}",
                f"Tone: {brief.tone}",
            ],
        )
    ]

    body_slide_count = brief.slide_count - 2
    for index in range(body_slide_count):
        section = brief.sections[index % len(brief.sections)]
        message = brief.key_messages[index % len(brief.key_messages)]
        slides.append(
            SlideSpec(
                title=section,
                bullets=[
                    message,
                    f"Why it matters for {brief.audience}",
                    "Next step: validate this point with source material or stakeholder review.",
                ],
            )
        )

    slides.append(
        SlideSpec(
            title="Next Steps",
            bullets=[
                "Review generated structure and adjust narrative flow.",
                "Replace placeholder evidence with verified source material.",
                "Package stable workflow decisions into a Codex skill.",
            ],
        )
    )
    return slides


def _slugify(value: str) -> str:
    chars: list[str] = []
    for char in value.lower():
        if char.isalnum():
            chars.append(char)
        elif chars and chars[-1] != "-":
            chars.append("-")
    slug = "".join(chars).strip("-")
    return slug or "deck"

