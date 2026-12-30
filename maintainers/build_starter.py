#!/usr/bin/env python3
"""Build the starter ZIP for non-technical users from an explicit file list.

Usage: python3 maintainers/build_starter.py <output.zip>
"""

import sys
import zipfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "starter"
ZIP_NAME = "Mi-carrera.zip"

# source file in starter/ -> path inside the ZIP. Nothing else is shipped.
FILES = {
    "CLAUDE.template.md": "CLAUDE.md",
    "AGENTS.template.md": "AGENTS.md",
    "state.template.md": "state.md",
    "LEEME.txt": "LEEME.txt",
    "settings.template.json": ".claude/settings.json",
    "save.template.md": ".claude/skills/career-os-starter-save/SKILL.md",
    "linkedin.template.md": ".claude/skills/career-os-starter-linkedin/SKILL.md",
    "profile.template.md": ".claude/skills/career-os-starter-linkedin/profile-template.md",
}


def build(output: Path, source: Path = SOURCE) -> Path:
    """Write the ZIP and return its path. Reads everything first, so a missing
    source fails before a partial ZIP exists."""
    contents = {dest: (source / src).read_bytes() for src, dest in FILES.items()}
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for dest, data in contents.items():
            archive.writestr(dest, data)
    return output


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    print(f"Done → {build(Path(sys.argv[1]))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
