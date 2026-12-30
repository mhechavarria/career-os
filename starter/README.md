# LinkedIn starter (Spanish, Windows, Claude desktop app)

Sources for `Mi-carrera.zip`, attached to each release. It is for someone who has never used a terminal:
they extract one folder, open it in the Claude app and write one sentence. It needs a paid Claude plan
and no Git, GitHub or Python. For the full system, start from the repository's [README](../README.md).

Build it with `python3 maintainers/build_starter.py Mi-carrera.zip`.

- Files end in `.template` so that an agent working on this repository never loads them as its own
  instructions.
- `settings.template.json` removes command, web and app tools and turns Auto mode off. The app applies it
  only when `Mi-carrera` itself is opened. From a folder inside it, neither the settings nor the imported
  files load, so the check in `CLAUDE.template.md` has to be self-contained.
- `linkedin.template.md` is the interview and `profile.template.md` the blank profile it fills in. To
  rehearse them, answer as the fictional person in
  [`examples/sample-accountant/`](../examples/sample-accountant/).
- For the same reason the ZIP ships no folder except `.claude`, which Windows does show. The rest are
  created on the first save.
- The save skill has its own name because a personal skill wins over a project one with the same name, and
  the flywheel can install a global `save-memory`.
- `autoMemoryDirectory` keeps the agent's memory inside the folder, so copying the folder backs it up. It
  expects the folder at `C:\Users\<user>\Mi-carrera`.
- The write block needs Claude Code 2.1.314 or later.
