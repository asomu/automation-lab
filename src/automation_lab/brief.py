from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class PptBrief:
    title: str
    audience: str
    goal: str
    slide_count: int
    tone: str
    key_messages: list[str]
    sections: list[str]

    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError("title must not be empty")
        if not self.audience.strip():
            raise ValueError("audience must not be empty")
        if not self.goal.strip():
            raise ValueError("goal must not be empty")
        if self.slide_count < 2:
            raise ValueError("slide_count must be at least 2")
        if not self.key_messages:
            raise ValueError("key_messages must contain at least one item")
        if not self.sections:
            raise ValueError("sections must contain at least one item")


def load_ppt_brief(path: Path | str) -> PptBrief:
    input_path = Path(path)
    raw = input_path.read_text(encoding="utf-8")
    data = _load_structured_text(raw)
    return PptBrief(
        title=str(data.get("title", "")),
        audience=str(data.get("audience", "")),
        goal=str(data.get("goal", "")),
        slide_count=int(data.get("slide_count", 0)),
        tone=str(data.get("tone", "clear")),
        key_messages=_as_text_list(data.get("key_messages", [])),
        sections=_as_text_list(data.get("sections", [])),
    )


def _load_structured_text(raw: str) -> dict[str, Any]:
    stripped = raw.lstrip()
    if stripped.startswith("{"):
        loaded = json.loads(raw)
        if not isinstance(loaded, dict):
            raise ValueError("brief JSON must be an object")
        return loaded
    return _load_simple_yaml(raw)


def _load_simple_yaml(raw: str) -> dict[str, Any]:
    data: dict[str, Any] = {}
    current_list_key: str | None = None

    for line_number, raw_line in enumerate(raw.splitlines(), start=1):
        line = raw_line.rstrip()
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if stripped.startswith("- "):
            if current_list_key is None:
                raise ValueError(f"List item without key at line {line_number}")
            data.setdefault(current_list_key, []).append(_parse_scalar(stripped[2:].strip()))
            continue

        if ":" not in line:
            raise ValueError(f"Expected key: value at line {line_number}")

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if not key:
            raise ValueError(f"Empty key at line {line_number}")

        if value:
            data[key] = _parse_scalar(value)
            current_list_key = None
        else:
            data[key] = []
            current_list_key = key

    return data


def _parse_scalar(value: str) -> Any:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    try:
        return int(value)
    except ValueError:
        return value


def _as_text_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []

