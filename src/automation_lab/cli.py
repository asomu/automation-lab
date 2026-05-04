from __future__ import annotations

import argparse
import json
from pathlib import Path

from automation_lab.ideas import list_default_ideas
from automation_lab.models import SkillDraft
from automation_lab.pilots.ppt_generation import run_ppt_generation


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "ideas" and args.ideas_command == "list":
        return _ideas_list()
    if args.command == "pilots" and args.pilot_name == "ppt" and args.pilot_command == "run":
        return _ppt_run(args)
    if args.command == "skills" and args.skills_command == "validate":
        return _skills_validate(args)

    parser.print_help()
    return 1


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="automation-lab")
    subparsers = parser.add_subparsers(dest="command")

    ideas = subparsers.add_parser("ideas")
    ideas_subparsers = ideas.add_subparsers(dest="ideas_command")
    ideas_subparsers.add_parser("list")

    pilots = subparsers.add_parser("pilots")
    pilot_subparsers = pilots.add_subparsers(dest="pilot_name")
    ppt = pilot_subparsers.add_parser("ppt")
    ppt_subparsers = ppt.add_subparsers(dest="pilot_command")
    ppt_run = ppt_subparsers.add_parser("run")
    ppt_run.add_argument("--input", required=True, help="Path to a PPT brief YAML or JSON file.")
    ppt_run.add_argument(
        "--output-dir",
        default="outputs/ppt_generation",
        help="Directory where the PPTX and run log will be written.",
    )

    skills = subparsers.add_parser("skills")
    skills_subparsers = skills.add_subparsers(dest="skills_command")
    skills_validate = skills_subparsers.add_parser("validate")
    skills_validate.add_argument("path", help="Path to a skill directory.")
    return parser


def _ideas_list() -> int:
    payload = [
        {
            "name": idea.name,
            "goal": idea.goal,
            "inputs": idea.inputs,
            "outputs": idea.outputs,
            "validation": idea.validation,
            "status": idea.status,
        }
        for idea in list_default_ideas()
    ]
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


def _ppt_run(args: argparse.Namespace) -> int:
    run = run_ppt_generation(Path(args.input), Path(args.output_dir))
    print(json.dumps(run.as_dict(), indent=2, ensure_ascii=False))
    return 0 if run.success else 2


def _skills_validate(args: argparse.Namespace) -> int:
    draft = SkillDraft.from_skill_dir(Path(args.path))
    print(
        json.dumps(
            {
                "path": str(draft.path),
                "name": draft.name,
                "description": draft.description,
                "valid": True,
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0

