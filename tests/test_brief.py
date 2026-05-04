from automation_lab.brief import load_ppt_brief


def test_load_ppt_brief_from_simple_yaml() -> None:
    brief = load_ppt_brief("examples/ppt_brief.yaml")

    assert brief.title == "Codex Automation Lab Kickoff"
    assert brief.slide_count == 5
    assert len(brief.key_messages) == 3
    assert brief.sections[0] == "Why Automation Lab"

