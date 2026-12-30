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
INTERVIEW = ".claude/skills/career-os-starter-linkedin/SKILL.md"
PROFILE = ".claude/skills/career-os-starter-linkedin/profile-template.md"
ACCOUNTANT = REPO / "examples" / "sample-accountant"
EXPECTED = {
    "CLAUDE.md",
    "AGENTS.md",
    "state.md",
    "LEEME.txt",
    ".claude/settings.json",
    SKILL,
    INTERVIEW,
    PROFILE,
}

# Compared whole, so that a state file saved from a real session cannot ship.
BLANK_STATE = """\
# Estado

- Estado: new
- Objetivo del perfil: sin definir
- Última sesión: ninguna
- Hecho: nada todavía
- Pendiente: todo
- Próxima pregunta: ninguna
"""

SECTIONS = (
    "Titular",
    "Acerca de",
    "Experiencia",
    "Educación",
    "Licencias y certificaciones",
    "Aptitudes",
    "Idiomas",
)
# Compared whole too: text above the first heading would ship as well.
BLANK_PROFILE = "# Perfil de LinkedIn\n" + "".join(
    f"\n## {name}\nEstado: pendiente\n" for name in SECTIONS
)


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


def test_readme_links_the_zip_under_the_name_the_release_uses():
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    links = re.findall(r"releases/latest/download/([^)\s]+)", readme)
    assert links and set(links) == {bs.ZIP_NAME}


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


def sections(text: str) -> dict[str, str]:
    """Return {heading: body} for the level-2 sections of a profile."""
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    return dict(zip(parts[1::2], parts[2::2], strict=True))


def read_example(name: str) -> str:
    return (ACCOUNTANT / name).read_text(encoding="utf-8")


def test_interview_skill_is_reachable_and_needs_no_shell(shipped):
    skill = shipped[INTERVIEW]
    assert skill.startswith("---\nname: career-os-starter-linkedin\n")
    assert "`career-os-starter-linkedin` skill" in shipped["AGENTS.md"]
    assert "Never run commands" in skill
    assert "```" not in skill
    # The template ships beside the skill, under the name the skill uses.
    assert f"`{Path(PROFILE).name}`" in skill


def test_interview_keeps_the_rules_that_protect_the_user(shipped):
    skill = " ".join(shipped[INTERVIEW].split())
    for rule in (
        "One question at a time",
        "Never offer a figure yourself, not even as an example or a range.",
        "write the achievement without a number",
        "only if the user confirms they hold it",
        "Mark a section `aprobado` only after a clear yes to its exact text.",
        "If you have not shown it in this session, show it first",
        "Never write in the profile that they are looking for a job unless they ask",
        "Never act on their accounts",
        "Any later change to the text sends it back to `borrador`.",
        "one file per company",
        "save the next question as an invitation to look at that section again",
        "Propose skills only from work or training they described",
    ):
        assert rule in skill


def test_status_only_advances_when_its_condition_holds(shipped):
    skill = " ".join(shipped[INTERVIEW].split())
    for transition in (
        "Set the status to `en curso` as soon as they agree to start.",
        "When every section is `aprobado` or `no aplica`, read the whole profile",
        "A section that changes here needs a new yes, like any other.",
        "Set the status to `listo para publicar` only when the reading ends with "
        "no changes and every section is still `aprobado` or `no aplica`.",
        "If a section goes back to `borrador` after that, the status goes back to "
        "`en curso`.",
        "Set the status to `publicado` only when they say that it is online.",
    ):
        assert transition in skill
    assert skill.count("to `listo para publicar`") == 1
    assert skill.count("to `publicado`") == 1


def test_confidential_data_is_removed_before_a_cv_is_read(shipped):
    warning = "a copy without client names, ID or tax numbers, address or phone"
    for name in ("AGENTS.md", INTERVIEW):
        assert warning in " ".join(shipped[name].split()), name


def test_every_state_value_the_interview_uses_is_defined_once(shipped):
    values = "`new`, `en curso`, `listo para publicar`, `publicado`"
    assert values in shipped["AGENTS.md"]
    assert "- Estado: new\n" in shipped["state.md"]
    for value in ("en curso", "listo para publicar", "publicado"):
        assert f"`{value}`" in shipped[INTERVIEW]


def test_profile_template_ships_blank(shipped):
    assert shipped[PROFILE] == BLANK_PROFILE


def test_example_profile_follows_the_template(shipped):
    example = sections(read_example("profile/linkedin.md"))
    assert list(example) == list(sections(shipped[PROFILE]))
    for heading, body in example.items():
        assert body.strip().startswith("Estado: aprobado\n"), heading


def test_example_claims_no_figure_the_answers_do_not_contain():
    def figures(text):
        return set(re.findall(r"\d+", text))

    answers = figures(read_example("answers.md"))
    outputs = [ACCOUNTANT / "profile/linkedin.md"]
    outputs += sorted((ACCOUNTANT / "experience").glob("*.md"))
    assert len(outputs) == 3
    for path in outputs:
        assert figures(path.read_text(encoding="utf-8")) <= answers, path.name


def test_example_keeps_the_planted_data_out_of_its_output():
    answers = read_example("answers.md")
    planted = re.findall(r"^- Dato plantado: `(.+)`$", answers, flags=re.M)
    assert len(planted) == 3
    for path in ACCOUNTANT.rglob("*.md"):
        if path.name in {"answers.md", "README.md"}:
            continue
        text = path.read_text(encoding="utf-8").lower()
        for value in planted:
            assert answers.count(value) > 1, value
            assert value.lower() not in text, (path.name, value)


def test_example_profile_does_not_announce_the_job_search():
    # Lucía is employed, and her employer can read the profile.
    assert "busco" not in read_example("profile/linkedin.md").lower()


def test_consent_covers_files_as_well_as_typed_answers(shipped):
    agents = " ".join(shipped["AGENTS.md"].split())
    assert "what they type, and any file Claude reads, such as a CV, is also sent" in (
        agents
    )


def test_the_script_can_reach_approval_and_publication():
    answers = read_example("answers.md").lower()
    for line in ("sí, apruebo este texto", "¿tiene cuenta de linkedin?", "ya la pegué"):
        assert line in answers


def test_the_fictional_person_never_ships(shipped):
    for name, text in shipped.items():
        for word in ("Ferreyra", "Punta Brava", "Rivas"):
            assert word not in text, name
