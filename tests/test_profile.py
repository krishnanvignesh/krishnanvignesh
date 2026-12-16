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


def test_readme_contains_required_sections_and_no_bloat_or_leaks():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for heading in ("Selected Public Work", "Architecture &amp; Career Highlights"):
        assert heading in readme, f"Missing section: {heading}"
    for expected in ("AI &amp; Systems Architect", "Courtroom", "NGO-Farmer-Analysis", "Wood Mackenzie", "Delhivery", "https://krishnanvignesh.github.io/"):
        assert expected in readme, f"Missing expected entry: {expected}"
    for forbidden in (
        "github-readme-stats.vercel.app",
        "github-profile-trophy",
        "streak-stats.demolab.com",
        "QF1355",
        "super-secure-dashboard-token",
        "9873906651",
        "919952582236",
        "TradingAgents",
        "Zerodha",
        "Ox-ford",
        "fourx-take-home",
        "ScalerHackathon",
    ):
        assert forbidden not in readme, f"Forbidden content found: {forbidden}"
    assert "prefers-color-scheme: dark" in readme


def test_readme_local_assets_exist():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    matches = re.findall(r'(?:src|srcset)="(assets/[^"]+)"', readme)
    assert len(matches) >= 3, "Expected dark/light/fallback banner references"
    for match in matches:
        assert (ROOT / match).exists(), f"Broken local asset reference: {match}"
