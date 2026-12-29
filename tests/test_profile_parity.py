"""Text, redirect, and link parity checks for the retired open-bricks redirect profile."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PROFILE_EN = REPO_ROOT / "profile" / "README.md"
PROFILE_DE = REPO_ROOT / "profile" / "README_de.md"
ROOT_README = REPO_ROOT / "README.md"
LLMS_TXT = REPO_ROOT / "llms.txt"


def test_files_exist_and_non_empty():
    for f in [PROFILE_EN, PROFILE_DE, ROOT_README, LLMS_TXT]:
        assert f.exists(), f"File {f.name} does not exist"
        assert f.stat().st_size > 200, f"File {f.name} is too small"


def test_timestamp_parity():
    en_content = PROFILE_EN.read_text(encoding="utf-8")
    de_content = PROFILE_DE.read_text(encoding="utf-8")
    root_content = ROOT_README.read_text(encoding="utf-8")
    llms_content = LLMS_TXT.read_text(encoding="utf-8")

    assert "<!-- last-checked: 2026-12-08 -->" in en_content
    assert "<!-- last-checked: 2026-12-08 -->" in de_content
    assert "Last verified: 2026-12-08" in root_content
    assert "## Last-checked: 2026-12-08" in llms_content


def test_redirect_status_and_zero_active_repos():
    en_content = PROFILE_EN.read_text(encoding="utf-8")
    de_content = PROFILE_DE.read_text(encoding="utf-8")
    root_content = ROOT_README.read_text(encoding="utf-8")
    llms_content = LLMS_TXT.read_text(encoding="utf-8")

    assert "Active_Domain_Repos-0_(Redirect)" in en_content
    assert "Aktive_Fach--Repos-0_(Wegweiser)" in de_content
    assert "`0` active domain repositories" in en_content
    assert "`0` aktive Fach-Repositories" in de_content
    assert "`0` active domain repositories" in root_content
    assert "0 active domain repositories" in llms_content


def test_all_destination_organizations_present():
    destination_orgs = [
        "13upto200",
        "open201miles",
        "research-line",
        "um-bruch",
        "entertain-and-more",
    ]
    for path in [PROFILE_EN, PROFILE_DE, ROOT_README, LLMS_TXT]:
        content = path.read_text(encoding="utf-8")
        for org in destination_orgs:
            assert f"https://github.com/{org}" in content, f"Missing {org} in {path.name}"


def test_no_forbidden_local_paths_or_private_orgs():
    forbidden = [
        r"C:\Users",
        "C:/Users",
        r"C:\_Local_DEV",
        "C:/_Local_DEV",
        "OneDrive",
        "within12miles",
    ]
    for path in [PROFILE_EN, PROFILE_DE, ROOT_README, LLMS_TXT]:
        content = path.read_text(encoding="utf-8")
        for pattern in forbidden:
            assert pattern not in content, f"Forbidden token '{pattern}' found in {path.name}"


def test_fenced_code_blocks_and_mermaid():
    for path in [PROFILE_EN, PROFILE_DE]:
        content = path.read_text(encoding="utf-8")
        backticks = content.count("```")
        assert backticks % 2 == 0, f"Odd number of backticks in {path.name}"
        assert "flowchart TD" in content, f"Missing flowchart TD in {path.name}"


def test_security_policy_text_and_link_parity():
    sec_path = REPO_ROOT / "SECURITY.md"
    assert sec_path.is_file(), "SECURITY.md does not exist"
    sec_content = sec_path.read_text(encoding="utf-8")
    assert "48 hours" in sec_content, "Missing organization response commitment in SECURITY.md"
    assert "kontakt@lukas-geiger-ai.de" in sec_content, "Missing primary security contact"

    profile_content = PROFILE_EN.read_text(encoding="utf-8")
    policy_href = "https://github.com/open-bricks/.github/blob/main/SECURITY.md"
    assert f'href="{policy_href}"' in profile_content
