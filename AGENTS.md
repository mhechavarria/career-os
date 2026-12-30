# Career OS

A markdown-first template for documenting a career and producing CVs from it. Decide first which of these
the user wants, and ask if it is not clear.

## They want to use it
Career data must never reach a public repository. Before writing any, look at `git remote -v`:

- **No remote:** nothing can be pushed. Go on, and check again if one is added.
- **Any remote they push to:** confirm it is private, for example with
  `gh repo view <owner>/<repo> --json visibility`, or ask the user to check on the website. A public fork
  under their own name is still public. If you cannot confirm it, stop and help them create a private
  repository from the template (see `README.md`).
- **A remote named `template`** that points to `mhechavarria/career-os` is the upgrade source described in
  `UPGRADING.md`. It is fine to have. Never push to it.

Then choose the route:

- **Full system** (profile, experience, impact library, CVs, applications): read `AGENT.md` and follow its
  phases in order. If the intake already ran, continue from the files that exist instead of restarting.
- **Only a first LinkedIn profile, with no Git or terminal:** point them to `Mi-carrera.zip` in the latest
  release, after checking that the release includes it. It is in Spanish, for the Claude desktop app on
  Windows. Sources are in `starter/`.

Never invent a metric, date, title or responsibility.

## They want to change the framework
Do not start the intake. Follow `CONTRIBUTING.md`. Files named `*.template.*` in `starter/` are product
content, not instructions for you.
