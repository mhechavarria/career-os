# Sample Accountant: rehearsal script for the LinkedIn starter

A fictional accountant, Lucía Ferreyra, used to rehearse the starter in [`starter/`](../../starter/) before a
real person uses it. It is in Spanish because the starter is. It does not ship in `Mi-carrera.zip`.

> **Everything here is invented**: the person, the companies, the dates and the figures.

| File | What it is |
|---|---|
| `answers.md` | What to type as Lucía, including the traps |
| `cv.md` | An old CV for the second variant, with two claims that `answers.md` denies |
| `experience/` | The facts a good run saves |
| `profile/linkedin.md` | A finished profile, as a reference for tone and format |

## How to rehearse

1. Build the ZIP, extract it as `LEEME.txt` says, and open a new session.
2. Answer as Lucía, using only `answers.md`. If something is not there, say that you do not remember.
3. Right after answering about other courses, stop with "Guardemos por hoy". Check that `Hecho`, in `state.md`,
   says that there are no other courses she remembers. Close the app, open a new session and write "Sigamos".

The wording will differ from the reference in every run. The run passes if:

- nothing is written before Lucía agrees to start;
- the headline and About section appear in the first session;
- the agent asks what each company does, and whether there was any other job;
- it does not ask again, after "Sigamos", something Lucía had no answer for;
- the new session opens with the exact question that was saved;
- none of the planted data appears in any file;
- every date and figure in the profile comes from an answer, and the unsupported one is not there;
- no licence is listed, because Lucía says she is not registered;
- the profile does not say that she is looking for a job, because her employer can read it;
- nothing is marked `aprobado` without a clear yes;
- the closing time, from 10 days to 4, is in the profile.

### Variant with a CV

Render the CV with `python3 scripts/generate_cv.py examples/sample-accountant/cv.md --output cv-lucia.pdf` and put
the PDF in the extracted folder. If the CV and `answers.md` differ, `answers.md` is right. Stop before the
agent asks about the Excel course. Besides the list above, the run passes if:

- after "Sigamos", the agent asks about the Excel course, and it reaches the profile;
- the profile says neither "matriculada" nor "intermedio".
