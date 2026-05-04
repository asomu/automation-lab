from automation_lab.cli import main


def test_cli_validates_skill() -> None:
    assert main(["skills", "validate", "skills/ppt-automation"]) == 0


def test_cli_lists_ideas() -> None:
    assert main(["ideas", "list"]) == 0

