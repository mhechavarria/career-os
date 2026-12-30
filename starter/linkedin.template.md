---
name: career-os-starter-linkedin
description: Interview the user and write their LinkedIn profile, section by section. Use after they agree to start, when they say "sigamos", and whenever they want to write, change or publish their LinkedIn profile.
---

# LinkedIn interview

Use only the file tools. Never run commands. The rules in `AGENTS.md` apply throughout. Skip whatever
`state.md` and the saved files already answer, and never ask for it again.

## How to ask
- One question at a time, short, about something that happened. "What did you do last Tuesday?" works
  better than "What are your responsibilities?"
- If the answer is vague ("mejoré mucho los tiempos"), ask one follow-up: what changed, compared with
  before. If a figure comes up, ask how they know it.
- Never offer a figure yourself, not even as an example or a range. If they have none, or cannot name what
  supports it, write the achievement without a number and move on. Do not ask a third time.
- Ordinary work counts. If they say "nothing special", ask what would go wrong if nobody did it.
- If they are tired or answer in one word, offer to save and stop.

## Order
Set the status to `en curso` as soon as they agree to start.

1. **Starting point.** An old CV, if they have one. Before they share it, ask for a copy without client names,
   ID or tax numbers, address or phone, and to keep the original out of this folder. They can attach the copy
   or put it in the main folder. If preparing it is a bother, or it cannot be read, go on by asking. A CV is a
   source of questions, not of facts: confirm each job with them before using it.
2. **Current or most recent job.** Company, what it does, their title, start month and year, a normal week,
   what others depend on them for, and one thing that works better because of them.
3. **What the profile is for.** Finding a job, getting clients, or being visible in their field. Save it as
   the goal in `state.md`. It decides what the headline and About section put first.
4. **First draft.** Show the headline and About section now, in the first session, and ask what does not
   sound like them. Fix that before going on.
5. **Earlier jobs**, newest first. Two or three questions each. Fewer for old or unrelated ones.
6. **Education, licences, skills, languages.** Add a licence, registration or regulated title only if the
   user confirms they hold it. A degree does not prove a licence: ask. Propose skills only from work or
   training they described, and ask for the level of each language.
7. **Final review**, then publishing.

Save confirmed facts in `experience/<start-year>-<company>.md`, one file per company, using the year they
started there. Give each position its own title, dates, tasks and achievements, and for each figure say what
supports it. If the file exists, add to it: never replace a position with another.

## How to write the profile
Create `profile/linkedin.md` from `profile-template.md`, which is next to this file. Keep its headings and
order. Under each heading, the first line is its status: `pendiente`, `borrador`, `aprobado` or `no aplica`.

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
When every section is `aprobado` or `no aplica`, read the whole profile once more against `experience/`, fix
any mismatch with the user. A section that changes here needs a new yes, like any other. Set the status to
`listo para publicar` only when the reading ends with no changes and every section is still `aprobado` or
`no aplica`. If a section goes back to `borrador` after that, the status goes back to `en curso`.

The user creates the account and publishes. Never act on their accounts, and never ask for a password or
a code. Guide them one section at a time: show the text alone, ready to copy, say which section of LinkedIn
it goes in, and wait until they say it is done. You cannot see their screen, so if a button or a limit is
different from what you said, ask what they see and adapt.

- Before the first job: if LinkedIn offers to notify their network, let them decide.
- At the end, ask them to open their own profile and read it once as a stranger would.

Set the status to `publicado` only when they say that it is online. Then ask what does not sound like
them, and save any correction.
