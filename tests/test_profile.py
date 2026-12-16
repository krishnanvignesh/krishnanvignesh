from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent


def test_dual_theme_banners_exist_and_are_valid_svg():
    for name in ("banner-dark.svg", "banner-light.svg"):
        path = ROOT / "assets" / name
        assert path.exists(), f"Missing {path}"
        tree = ET.parse(path)
        assert tree.getroot().tag.endswith("svg")
        text = path.read_text(encoding="utf-8")
        assert "Vignesh Anand Krishnan" in text
        assert "Wood Mackenzie" not in text


def test_readme_contains_required_sections_and_no_bloat():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for heading in ("Selected Work", "Engineering Focus", "Stack", "Connect"):
        assert heading in readme, f"Missing section: {heading}"
    for forbidden in (
        "github-readme-stats.vercel.app",
        "github-profile-trophy",
        "streak-stats.demolab.com",
        "Wood Mackenzie",
        "QF1355",
        "super-secure-dashboard-token",
    ):
        assert forbidden not in readme, f"Forbidden content found: {forbidden}"
    assert "prefers-color-scheme: dark" in readme
    assert "https://krishnanvignesh.github.io/" in readme
    assert "consulting" in readme.lower() or "advisory" in readme.lower()


def test_readme_local_assets_exist():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    matches = re.findall(r'(?:src|srcset)="(assets/[^"]+)"', readme)
    assert len(matches) >= 3, "Expected dark/light/fallback banner references"
    for match in matches:
        assert (ROOT / match).exists(), f"Broken local asset reference: {match}"
