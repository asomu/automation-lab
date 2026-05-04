from zipfile import ZipFile

from automation_lab.pilots.ppt_generation import build_slides, run_ppt_generation
from automation_lab.brief import load_ppt_brief


def test_build_slides_matches_requested_count() -> None:
    brief = load_ppt_brief("examples/ppt_brief.yaml")

    slides = build_slides(brief)

    assert len(slides) == brief.slide_count
    assert slides[0].title == brief.title


def test_run_ppt_generation_creates_pptx_and_log(tmp_path) -> None:
    run = run_ppt_generation("examples/ppt_brief.yaml", tmp_path)

    assert run.success is True
    assert run.output_path.exists()
    assert run.log_path.exists()

    with ZipFile(run.output_path) as deck:
        names = set(deck.namelist())

    assert "[Content_Types].xml" in names
    assert "ppt/presentation.xml" in names
    assert "ppt/slides/slide1.xml" in names

