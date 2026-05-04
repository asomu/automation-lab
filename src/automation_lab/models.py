from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


def _require_text(value: str, field_name: str) -> str:
    normalized = value.strip()
    if not normalized:
        raise ValueError(f"{field_name} must not be empty")
    return normalized


def _require_items(values: list[str], field_name: str) -> list[str]:
    cleaned = [item.strip() for item in values if item.strip()]
    if not cleaned:
        raise ValueError(f"{field_name} must contain at least one item")
    return cleaned


@dataclass(frozen=True)
class AutomationIdea:
    name: str
    goal: str
    inputs: list[str]
    outputs: list[str]
    validation: list[str]
    status: str = "backlog"

    def __post_init__(self) -> None:
        object.__setattr__(self, "name", _require_text(self.name, "name"))
        object.__setattr__(self, "goal", _require_text(self.goal, "goal"))
        object.__setattr__(self, "inputs", _require_items(self.inputs, "inputs"))
        object.__setattr__(self, "outputs", _require_items(self.outputs, "outputs"))
        object.__setattr__(
            self,
            "validation",
            _require_items(self.validation, "validation"),
        )
        object.__setattr__(self, "status", _require_text(self.status, "status"))


@dataclass(frozen=True)
class PilotRun:
    pilot_name: str
    success: bool
    output_path: Path
    log_path: Path
    checks: dict[str, bool] = field(default_factory=dict)
    message: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "pilot_name", _require_text(self.pilot_name, "pilot_name"))
        object.__setattr__(self, "output_path", Path(self.output_path))
        object.__setattr__(self, "log_path", Path(self.log_path))

    def as_dict(self) -> dict[str, object]:
        return {
            "pilot_name": self.pilot_name,
            "success": self.success,
            "output_path": str(self.output_path),
            "log_path": str(self.log_path),
            "checks": self.checks,
            "message": self.message,
        }


@dataclass(frozen=True)
class SkillDraft:
    path: Path
    name: str
    description: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "path", Path(self.path))
        object.__setattr__(self, "name", _require_text(self.name, "name"))
        object.__setattr__(self, "description", _require_text(self.description, "description"))

    @classmethod
    def from_skill_dir(cls, path: Path | str) -> "SkillDraft":
        skill_dir = Path(path)
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            raise FileNotFoundError(f"Missing required file: {skill_md}")

        frontmatter = _read_frontmatter(skill_md.read_text(encoding="utf-8"))
        return cls(
            path=skill_dir,
            name=frontmatter.get("name", ""),
            description=frontmatter.get("description", ""),
        )


def _read_frontmatter(markdown: str) -> dict[str, str]:
    lines = markdown.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md must start with YAML frontmatter")

    values: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"')
    else:
        raise ValueError("SKILL.md frontmatter must end with ---")

    if "name" not in values:
        raise ValueError("SKILL.md frontmatter must include name")
    if "description" not in values:
        raise ValueError("SKILL.md frontmatter must include description")
    return values

