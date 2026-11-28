from pathlib import Path

from config import DEFAULT_RULES
from organizer import apply_organization, get_target_folder, plan_organization


def test_get_target_folder():
    assert get_target_folder("photo.jpg", DEFAULT_RULES) == "Images"
    assert get_target_folder("REPORT.PDF", DEFAULT_RULES) == "Documents"
    assert get_target_folder("unknown.xyz", DEFAULT_RULES) == "Other"


def test_full_organization_flow(tmp_path: Path):
    img_file = tmp_path / "cat.png"
    img_file.write_text("fake image data", encoding="utf-8")
    doc_file = tmp_path / "notes.txt"
    doc_file.write_text("hello world", encoding="utf-8")
    plan = plan_organization(str(tmp_path), DEFAULT_RULES)
    moved_count = apply_organization(plan)
    assert moved_count == 2
    assert (tmp_path / "Images" / "cat.png").exists()
    assert (tmp_path / "Documents" / "notes.txt").exists()
    assert not doc_file.exists()
