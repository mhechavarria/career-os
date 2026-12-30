"""Unit tests for maintainers/build_starter.py — the ZIP a non-technical user opens."""

import json
import re
import sys
import zipfile
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "maintainers"))

import build_starter as bs  # noqa: E402

SKILL = ".claude/skills/career-os-starter-save/SKILL.md"
EXPECTED = {
    "CLAUDE.md",
    "AGENTS.md",
    "state.md",
    "LEEME.txt",
    ".claude/settings.json",
    SKILL,
}

# Compared whole, so that a state file saved from a real session cannot ship.
BLANK_STATE = """\
# Estado

- Estado: new
- Última sesión: ninguna
- Hecho: nada todavía
- Pendiente: todo
- Próxima pregunta: ninguna
"""


@pytest.fixture(scope="module")
def shipped(tmp_path_factory):
    """Build the real ZIP once and return {archive name: text}."""
    out = bs.build(tmp_path_factory.mktemp("zip") / bs.ZIP_NAME)
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        # A Windows checkout may hold CRLF; these tests are about content.
        return {
            n: z.read(n).decode("utf-8").replace("\r\n", "\n") for n in z.namelist()
        }


def test_ships_exactly_the_expected_files_at_the_root(shipped):
    # Opening a folder inside the root drops the settings, so only .claude ships.
    assert set(shipped) == EXPECTED


def test_every_source_file_is_shipped():
    on_disk = {p.name for p in (REPO / "starter").iterdir()}
    assert on_disk == set(bs.FILES) | {"README.md"}


def test_a_missing_source_fails_and_leaves_no_zip(tmp_path):
    out = tmp_path / "x.zip"
    with pytest.raises(FileNotFoundError):
        bs.build(out, source=tmp_path)
    assert not out.exists()


def test_claude_md_imports_exist_and_come_after_the_guard(shipped):
    text = shipped["CLAUDE.md"]
    imports = re.findall(r"^@(\S+)$", text, flags=re.M)
    assert imports == ["AGENTS.md", "state.md"]
    # Imports do not load from a subfolder, so the guard has to be in this file.
    assert text.index("wrong folder") < text.index("@AGENTS.md")


def test_settings_remove_commands_web_and_app_tools(shipped):
    permissions = json.loads(shipped[".claude/settings.json"])["permissions"]
    assert permissions["defaultMode"] == "acceptEdits"
    assert permissions["disableAutoMode"] == "disable"
    assert permissions["blockWritesOutsideWorkingDirectories"] is True
    assert set(permissions["deny"]) == {
        "Bash",
        "PowerShell",
        "WebFetch",
        "WebSearch",
        "mcp__*",
    }


def test_memory_stays_inside_the_folder_the_zip_extracts_to(shipped):
    settings = json.loads(shipped[".claude/settings.json"])
    folder = Path(bs.ZIP_NAME).stem
    assert settings["autoMemoryDirectory"] == f"~/{folder}/memory"
    assert f"\\{folder}" in shipped["LEEME.txt"]


def test_state_ships_blank(shipped):
    assert shipped["state.md"] == BLANK_STATE


def test_instructions_fit_the_codex_limit(shipped):
    assert len(shipped["AGENTS.md"].encode()) < 32 * 1024


def test_save_skill_needs_no_shell_and_has_its_own_name(shipped):
    # A personal skill with the same name would win, so save-memory is not usable.
    skill = shipped[SKILL]
    assert skill.startswith("---\nname: career-os-starter-save\n")
    assert "`career-os-starter-save` skill" in shipped["AGENTS.md"]
    assert "```" not in skill
    assert "Never run commands" in skill


def test_nothing_is_saved_before_consent(shipped):
    agents = " ".join(shipped["AGENTS.md"].split())
    skill = " ".join(shipped[SKILL].split())
    assert "Wait for a clear yes and write nothing before it." in agents
    assert "If they stop before agreeing to start, write nothing" in agents
    assert (
        "If `state.md` still says `new` and the user has not agreed to start, "
        "stop here: write nothing"
    ) in skill
    # Claude keeps transcripts outside the folder, so "nothing was saved" is false.
    for text in (agents, skill):
        assert "saved nothing in their folder" in text
        assert "may remain in Claude's history" in text


def test_root_entry_files_load_for_both_agents():
    assert "@AGENTS.md" in (REPO / "CLAUDE.md").read_text(encoding="utf-8").split()
    root = (REPO / "AGENTS.md").read_text(encoding="utf-8")
    for target in ("AGENT.md", "CONTRIBUTING.md", "starter/"):
        assert target in root
    assert len(root.encode()) < 32 * 1024


def test_release_workflow_builds_then_attaches_the_zip():
    path = REPO / ".github/workflows/release.yml"
    steps = yaml.safe_load(path.read_text(encoding="utf-8"))["jobs"]["release"]["steps"]
    command = f"python3 maintainers/build_starter.py dist/{bs.ZIP_NAME}"
    build = [i for i, s in enumerate(steps) if s.get("run", "").strip() == command]
    release = [i for i, s in enumerate(steps) if "gh-release" in s.get("uses", "")]
    assert len(build) == len(release) == 1
    assert build[0] < release[0]
    for step in (steps[build[0]], steps[release[0]]):
        assert not {"if", "continue-on-error"} & set(step)
    inputs = steps[release[0]]["with"]
    assert inputs["files"] == f"dist/{bs.ZIP_NAME}"
    assert inputs["fail_on_unmatched_files"] is True
