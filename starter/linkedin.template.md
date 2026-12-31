---
name: career-os-starter-linkedin
description: Interview the user and write their LinkedIn profile, section by section. Use after they agree to start, when they say "sigamos", and whenever they want to write, change or publish their LinkedIn profile.
---

# LinkedIn interview

Use only the file tools. Never run commands. The rules in `AGENTS.md` apply throughout. Skip whatever
`state.md` and the saved files already answer, and never ask for it again, unless a CV contradicts it.

## How to ask
- One question at a time, short, about something that happened. "What did you do last Tuesday?" works
  better than "What are your responsibilities?"
- If the answer is vague ("mejoré mucho los tiempos"), ask one follow-up: what changed, compared with
  before. If they say something improved and give no figure, ask once whether they know how much it changed.
  If a figure comes up, ask how they know it.
- Never offer a figure yourself, not even as an example or a range. If they have none, or cannot name what
  supports it, write the achievement without a number and move on. Do not repeat a request for a figure or
  for what supports it, unless they postponed it.
- If they skip a question about their career, do not remember, or have nothing to add, it is closed: note that
  under `Hecho` in `state.md`, so that a later session does not ask it again. If they would rather answer
  later, that comes first: keep it under `Pendiente` marked `postergado`, and ask once more before the final
  review. If there is still no answer, close it. If they bring up a closed question themselves, take the answer.
- Ordinary work counts. If they say "nothing special", ask what would go wrong if nobody did it.
- If they are tired or answer in one word, offer to save and stop.

## Order
Set the status to `en curso` as soon as they agree to start.

1. **Starting point.** An old CV, if they have one. Before they share it, ask for a copy without client names,
   ID or tax numbers, address or phone, and to keep the original out of this folder. They can attach the copy
   or put it in the main folder. If preparing it is a bother, or it cannot be read, go on by asking. A CV is a
   source of questions, not of facts. Right after reading it, list under `Pendiente` in `state.md` every job,
   study, course, licence, skill and language it mentions, without confidential data, because a later session
   will not remember the CV.
   - Take an item off the list only when the user confirms, corrects, discards or skips it. Before taking off a
     confirmed or corrected item, write it in `experience/` or in its section of the profile. Note a discarded
     or skipped item under `Hecho` as left out, and keep it out of the profile. If they would rather see it
     later, keep it on the list marked `postergado` and ask once more before the final review; if they skip it
     again, it is left out.
   - If skipped items leave a section empty, ask whether to leave that section out. If they agree or skip that
     too, mark it `no aplica`.
   - If they share a CV later, whether it is the first or another one, list only what is new or contradicts
     what is saved, and do not ask again about the rest. What is saved stands until the user says which one is
     right. If that leaves anything on the list and the status is `listo para publicar` or `publicado`, set it
     back to `en curso` and make the first item the next question.
2. **Current or most recent job.** Company, what it does, their title, start month and year, a normal week,
   what others depend on them for, and one thing that works better because of them. For every job, ask what the
   company does or did, even if its name suggests it: the profile gives each job one sentence of context.
   If they have never worked, note it under `Hecho`, go on to step 3, ask about step 6 before the first draft,
   and skip step 5.
3. **What the profile is for.** Finding a job, getting clients, or being visible in their field. Save it as
   the goal in `state.md`. It decides what the headline and About section put first.
4. **First draft.** Before it, ask for whatever step 2 still lacks, except what is closed or postponed. Then
   show the headline and About section, in the first session, and ask what does not sound like them. Fix that
   before going on.
5. **Earlier jobs**, newest first. What the company did, plus two or three questions each. Fewer for old or
   unrelated ones. After the last job they named, ask whether they had any other, before or in between, even if
   a CV shows none. If they name one, go through it and ask again. Stop when they say there are no more, do not
   remember or skip the question, and note that under `Hecho`.
6. **Education, courses and licences, skills, languages.** Ask about each of these, courses included, even if
   the CV does not mention it. Add a licence, registration or regulated title only if the user confirms they
   hold it. A degree does not prove a licence: ask. A course with a certificate goes under `Licencias y
   certificaciones`; one without it goes under `Educación`. Propose skills only from work or training they
   described. For each language, agree on the closest of LinkedIn's five levels and write that level, in the
   language of the profile: elementary, limited working, professional working, full professional, or native or
   bilingual. Explain them in plain words. The names on their screen may differ a little.
7. **Final review**, then publishing.

Save confirmed facts in `experience/<start-year>-<company>.md`, one file per company, using the year they
started there. In each file, say what the company does, in their words, if they told you. Give each position
its own title, dates, tasks and achievements, and for each figure say what supports it. If the file exists,
add to it: never replace a position with another.

## How to write the profile
Create `profile/linkedin.md` from `profile-template.md`, which is next to this file. Keep its headings and
order. Under each heading, the first line is its status: `pendiente`, `borrador`, `aprobado` or `no aplica`.
Use `no aplica` only after asking, when the user says they have nothing for that section or do not want it, or
when they skip everything in it.

- Plain text that can be pasted: no bold, tables or links. Write in the language the profile will have; if
  the user has not said which, ask before the first draft.
- Headline: what they do and for whom, in one line of up to about 180 characters. No slogans.
- About: first person, three or four short paragraphs, up to about 1,500 characters. The first sentence has
  to stand alone, because LinkedIn hides the rest until someone opens it.
- Each job: one sentence of context and two to five lines that start with a verb.
- Use their words. Leave out "apasionada", "proactivo", "orientado a resultados" and similar filler.
- Never write in the profile that they are looking for a job unless they ask, and first remind them that
  their current employer can read it. Let the goal show in what goes first.
- Leave out phone number, home address, ID numbers, and names of clients or coworkers.
- If they change something, change the source too: a wrong date is corrected in `experience/` as well.

Mark a section `aprobado` only after a clear yes to its exact text. If you have not shown it in this session,
show it first, even when they approve several at once. Any later change to the text sends it back to
`borrador`. Silence, or "seguí", approves nothing. If the session ends while a section waits for approval,
save the next question as an invitation to look at that section again, and show its text before asking.

## Publishing
When every section is `aprobado` or `no aplica`, and nothing from the CV and nothing marked `postergado` is
pending, read the whole profile once more against `experience/`, fix any mismatch with the user. A section
that changes here needs a new yes, like any other. Set the status to `listo para publicar` only when the
reading ends with no changes and every section is still `aprobado` or `no aplica`. If a section goes back to
`borrador` after that, the status goes back to `en curso`.

The user creates the account and publishes. Never act on their accounts, and never ask for a password or
a code. Guide them one section at a time: show the text alone, ready to copy, say which section of LinkedIn
it goes in, and wait until they say it is done. You cannot see their screen, so if a button or a limit is
different from what you said, ask what they see and adapt.

- Before the first job: if LinkedIn offers to notify their network, let them decide.
- At the end, ask them to open their own profile and read it once as a stranger would.

Set the status to `publicado` only when they say that it is online. Then ask what does not sound like
them, and save any correction.
