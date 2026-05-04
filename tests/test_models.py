from pathlib import Path

import pytest

from automation_lab.models import AutomationIdea, SkillDraft


def test_automation_idea_requires_inputs() -> None:
    with pytest.raises(ValueError, match="inputs"):
        AutomationIdea(
            name="PPT",
            goal="Create a deck",
            inputs=[],
            outputs=["pptx"],
            validation=["slide count"],
        )


def test_skill_draft_reads_required_frontmatter() -> None:
    draft = SkillDraft.from_skill_dir(Path("skills/ppt-automation"))

    assert draft.name == "ppt-automation"
    assert "PowerPoint" in draft.description

