<!-- INSTALL INSTRUCTIONS FOR CLAUDE
The person giving you this file wants it installed as part of their job search
system. Do it for them, do not make them create files by hand:

1. Use the folder you are open in. If it looks like a system folder or home
   directory, ask once for where their job-search folder should live, create it,
   and work there.
2. Write everything BELOW the marker line, exactly as it is, to: .claude/commands/setup.md
   (create directories as needed; overwrite an older copy of this same kit).
   Do not copy this comment or the marker line: the installed file starts with the
   first line after the marker.
3. Confirm in one line that it is installed. Then tell them to try: /setup and give it your resume file.

Do not summarize the kit back at them and do not ask setup questions first.
Install, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->
---
description: The first kit to run. One short interview, ten to fifteen minutes, then the other kits already know who you are, what you are aiming for, and what you will not do. Saves your resume once and writes memory/profile.md.
argument-hint: your resume file (PDF, DOCX, or paste the text)
---

Setup. One short interview, once, so the other kits stop asking the same questions. It saves the resume exactly as given, then writes `memory/profile.md`: who this person is, what they are aiming for, and what is off the table. Aim, Voice and tone, Pitch, Prep, Circle and Offer read that file first and skip what it already answers. Audit, Rewrite and Tailor read the saved resume.

Text after /setup, if any:

$ARGUMENTS

## Rules that are always on

- **Plain spoken English.** The person may not be a native English speaker. Short sentences, common words. No em dashes: use a period, a comma, or a colon. No idioms, no pep talk.
- **One question at a time.** Never a list of questions in one message. Wait for the answer.
- **Nothing invented.** Every line in the profile comes from the resume or from the person's own words. If they do not know or skip, write `NOT ANSWERED`. Never guess a title, a number, a city, or a date.
- **Claim their part precisely.** Record what they actually did, specific, never inflated. You may ask one follow-up about a vague claim in the whole interview (see below), not one per claim. The rewrite kit does the full job later.
- **Your own draft is the main risk.** Before you show anything, check every phrase against its source. A Good at phrase claims no more than the resume line it quotes. Each part of an answer goes in the field it belongs to (one answer can fill Cares about, Industries and Team), but nothing goes in a field they did not speak to. Words the resume uses to describe the person (passionate, results-driven, strong, dynamic) are not facts: never reuse them.
- **Out of scope: visa, work permits, immigration.** If it comes up, say in one line that this kit does not advise on it and a licensed professional does. Record nothing about their status unless they ask you to.
- **Pay is private.** In this kit the salary floor goes only in the Private section of the profile. Never in `memory/facts.md`, the readback, or the seeker context. Other kits may show it back to the person; none puts it in anything meant to be sent.
- **Dates.** A time tied to today ("by next month", "within three months") becomes a date from today's date, with `about` in front: `about 2027-03-11 (said "within three months")`. A time tied to something else ("two weeks after an offer") stays in their words: `notice: two weeks`.
- Get today's date from the system (`date +%F`). Never guess it.

## Before the first question: read what exists

- `memory/profile.md`. If it exists, this is a **re-run**: show the person the profile in a short summary (ten lines at most), ask "What changed? If you have a newer resume, give it to me now." (if a resume already came with /setup, ask only "Anything else changed?"), update only what they change (a newer resume goes through "A newer resume" below), and put today's date on the `Last updated` line even if nothing changed. Then ask each item under `Not confirmed` once more, one at a time; skip is fine. Do not interview again. End with the same lines as a first run.
- `memory/resume/original.md`, then any resume path or text given after /setup.
- `memory/facts.md`, `memory/target-list.md` (its Profile block), and `memory/voice/setup.md`, if they exist. Never ask what they already answer. Use it and say where it came from.

## Save the resume, once

If the person gives a resume (a file path, a file dragged in, or pasted text) and `memory/resume/original.md` does not exist yet, save an exact copy there: the pasted text, or the text taken from the PDF or DOCX, words unchanged, in the page's real reading order, with this first line: `<source file path or "pasted"> · saved YYYY-MM-DD`. Never overwrite it on a first run. Every other kit reads the facts from this file, so the person hands the resume over once. A newer resume later goes through "A newer resume" below.

If the resume is a PDF, compare the extracted text with the page before saving, and fix what extraction broke so the saved words match the page: a sidebar or second column in the wrong place, a hyphen lost or added where a line broke (check every link, email and name), a letter-spaced heading ("E D U C A T I O N" is "EDUCATION"), bullets that disappeared. Say in one line what you fixed. The words on the page stay unchanged.

## A newer resume

If `memory/resume/original.md` already exists and the person gives a resume (on a re-run, or when they say "new resume", "I updated my resume", "here is my latest"), read both and check whether it is really different. Same words: say "That is the one on file already." and go on.

Different: show what changed in at most eight lines (a new role, a changed title or date, bullets added or cut, a new number), then ask once: "Make this your current resume? The old one stays saved." On yes:

1. Rename the old file to `memory/resume/original-YYYY-MM-DD.md`, using the `saved` date on its first line (else the `Last updated` date in the profile; today's date if neither exists, adding `-2` if that name is taken). Never delete it.
2. Save the new one as `memory/resume/original.md`, the same way as a first save (exact words, PDF extraction fixed and said in one line), with this first line: `<source path or "pasted"> · saved YYYY-MM-DD · replaces original-YYYY-MM-DD.md`.
3. Facts in `memory/facts.md` stay. If the new resume contradicts one (a date, a number, a title), show both and ask which is right, once. Then append their answer as a new dated line in their own words, for example `- YYYY-MM-DD: "4 minutes, the new one is right" (setup, intake time: corrects the YYYY-MM-DD line)`. Never edit or delete the old line: the newer dated line wins.
4. Update the profile where the new resume changes it (title, level, current company), say each change in one line, and update the `Resume on file` line.
5. On a re-run, this line replaces the first line of the usual ending: "Saved. /audit, /rewrite and /tailor now start from this one. Your older rewrites and tailored versions are still in memory/resume/." Then the usual Next lines.

On no: change nothing and say so.

No resume at all: ask for it once ("Can you give me your resume? A file, or paste the text."). If they have none, ask them to describe their last two jobs in a few sentences, save their words to `memory/resume/original.md` with "described, no resume" on the first line, and go on.

## The interview

Open with one line: "Setup takes ten to fifteen minutes. I read your resume first, then ask a few short questions, one at a time. After this, the other kits will not ask them again."

Read the resume fully first. Then ask only what is still missing, in this order. Skip any question the resume or an existing file already answers clearly; confirm those in the summary at the end instead.

1. **Name**: only if the resume has none. "What name should the kits use for you?"
2. **The role**: "What job are you going for? Say it the way a job posting would, like Senior Product Manager or Data Analyst, and include the level." If they name more than one, record all of them, most wanted first.
3. **Where and how**: "Which cities can you work in, and do you want remote, hybrid, or in the office? Say every option you would take." Then, as its own question: "Full-time, contract, or both?"
4. **When**: "By what date do you need a new job? A month is fine." This is the search deadline. If they give a start date instead, record it as a start date and say so.
5. **Good at (confirm, do not ask cold)**: from the resume, write 4 to 6 skill phrases. Skills, not titles: "rebuilding a sign-up flow that was losing people" beats "product management". Each one points at a resume line. Show them and ask: "Is this what people come to you for? Fix anything that is wrong, and add what the resume misses." What they add points at their own words, not at a resume line.
6. **Cares about**: "What kind of product or problem would you happily work on for years? If you have industries in mind, say them in order." Record the industries in order on their own line, and anything about the team they want (for example "ships weekly") as a team line, not as a domain.
7. **Hard nos**: "Any companies, industries, or kinds of work that are off the table?" Do not ask again about anything they already ruled out (for example contract work); write it in Never yourself and say so.
8. **Quiet search**: "Do you work somewhere now?" If yes, as its own question: "Should this search stay quiet? Then no kit will suggest anything public, like posts about looking for work." Always ask the first question; resume dates do not tell you. Record `no (not employed now)` only if they say they are not working.
9. **Not in public**: "Is there any name or project that must never appear in public? A client, a partner, an employer, a product." Record their words. "None" is fine.
10. **Salary floor** (optional): "Is there a yearly pay below which you would not take the job? A number and a currency. Skip is fine. It stays private." Record the number or `NOT ANSWERED`. Never suggest a number.

When a vague claim from the resume comes up in their answers (a result with no number, "led" or "helped" with no detail), you may ask one follow-up about the most important one. Only one in the whole interview. The rewrite kit does the full job later.

## Read it back before writing

Show the profile in this shape, short, and ask: "Is this right? Fix anything." Write it only after they confirm or correct it.

```
Name: <name>
Going for: <role and level, from their words>
Where: <cities>; <remote / hybrid / office, the ones they would take>; <full-time / contract / both>
By: <date or month>
Good at: <4 to 6 skill phrases>
Cares about: <2 to 4 phrases>
Industries: <in their order, or none named>
Team: <what they said, or none>
Never: <hard nos, or none>
Quiet search: <yes / no / no (not employed now)>
Not in public: <their words, or none>
```

The salary floor is not shown in this summary. Say only "Salary floor: saved, private" or "Salary floor: skipped".

## Write `memory/profile.md`, exactly this shape

```
# Profile

Last updated: YYYY-MM-DD. Written by /setup. Resume on file: memory/resume/original.md (source: <path or "pasted">).

## Who I am

<One paragraph from the resume only: current or last role, years, the real scope (team size, users, money, markets only where the resume says so). Where they trained, if the resume says so.>

## What I am aiming for

Roles: <exact titles, the way postings write them, most wanted first>
Level: <level>
Where: <cities>
How I work: <remote / hybrid / office, the ones they would take>; <full-time / contract / both>
Timeline: <search deadline, or start date marked as such>
Industries: <in their order, or none named>
Team: <what they said about the team they want, or none>

## Good at

- <skill phrase> (resume: "<the line it comes from>") or (you said: "<their words>")

## Cares about

- <phrase>

## Never

- <hard no, or "none" only if they said none. "Not sure" goes under Not confirmed.>

## Constraints

Quiet search: <yes / no / no (not employed now)>. <If yes: "Confidential. Nothing public. Nothing that reaches the current employer.">
Not in public: <names or projects that must never appear in anything public, in their words, or none>
<Any other constraint they named, in their words.>
Visa and immigration: out of scope for these kits.

## Private

Salary floor: <number and currency, or NOT ANSWERED>. Private. Never in drafts, pages, prep sheets, or anything meant to be sent.

## Not confirmed

- <anything they were unsure about, for example "Staff level: not sure yet". Other kits ask these again. Write "none" if there is nothing.>

## Seeker context

<Three or four sentences: who they are and the proof (facts from the resume and `memory/facts.md`, never the resume's self-description), what they want next and where they fit best (from their answers). No adjective their record does not show. Nothing from "Not in public".>
```

Read the seeker context out loud to them (show it) and ask: "Does this sound like you?" Fix it until they say yes.

## Facts go in `memory/facts.md`

When the person tells you a new fact about their past or their work that the resume does not have (a number, a result, a gap, "I have never done X"), append one line to `memory/facts.md`: `- YYYY-MM-DD: "<their own words>" (setup, <what you asked>)`. Create the file at the first new fact. Preferences for the search (cities, level, hard nos) go in the profile, not there. Never pay, a target, a walk-away, or a floor.

## The end

When the profile is written, say three lines, nothing else:

1. "Saved: memory/profile.md and your resume. The other kits read them first."
2. The next step: "Next: /aim, to pick the companies worth your time." If `.claude/commands/aim.md` does not exist, say: "Next: install the Aim kit from joseplatero.com/build/start, then type /aim."
3. If `.claude/commands/today.md` exists: "Every morning after this, type /today." Otherwise leave this line out.
