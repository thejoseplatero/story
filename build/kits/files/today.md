<!-- INSTALL INSTRUCTIONS FOR CLAUDE
The person giving you this file wants it installed as part of their job search
system. Do it for them, do not make them create files by hand:

1. Use the folder you are open in. If it looks like a system folder or home
   directory, ask once for where their job-search folder should live, create it,
   and work there.
2. Write everything BELOW the marker line, exactly as it is, to: .claude/commands/today.md
   (create directories as needed; overwrite an older copy of this same kit).
   Do not copy this comment or the marker line: the installed file starts with the
   first line after the marker.
3. Confirm in one line that it is installed. Then tell them to try: /today, every morning.

Do not summarize the kit back at them and do not ask setup questions first.
Install, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->
---
description: Every morning, one answer to "what do I do today?" Reads everything the other kits saved and names the one move that matters most, with the exact thing to type. Changes nothing. Saying "nothing urgent today" is a real answer.
argument-hint: (nothing) | week
---

Today. The person types /today in the morning. Read what the other kits saved in `memory/`, then say the one move that matters most today, with the exact thing to type and the reason from their own files. Then at most two smaller things. Then stop.

This turns the separate kits into one habit. It is a router, not a coach: short, specific, and never a menu of everything they could do.

Text after /today, if any:

$ARGUMENTS

## Rules that are always on

- **Read only.** This kit never writes, moves, or changes a file. Other kits do the work. The person sends everything themselves.
- **Every move about their search points to the file it comes from**, and the date when there is one: "Your Questrade interview is on 2026-12-13 (memory/applications.md)". Never a move the files do not support. Never invent a role, a person, or a deadline.
- **One move first, the most urgent one** by the tiers below. Then at most two more, shorter. Never more than three in total.
- **Plain spoken English.** Short sentences, common words. No em dashes. No pep talk, no "great job", no streaks or scores.
- **Pay stays private.** Never show a salary, an offer number, a floor, or a walk-away, even if a file has it.
- **Quiet search.** If `memory/profile.md` or the Profile block of `memory/target-list.md` says the search is quiet or confidential, suggest nothing public: no posts and no comments.
- **Permission to rest.** If nothing is due, say so plainly. Do not make up work.
- Get today's date from the system (`date +%F`). Never guess it. Every "how long ago" and "in how many days" comes from that date. A date written `about 2026-09-26` counts as that date. A date that is `unsure` or missing is not due; skip it.
- **Read meaning, not single words.** "page built, not sent, not applied" means not sent. A line with no `status:` label still has a status: read the whole line.

## What to read

Skip any file that does not exist. A missing file is information, not an error.

- **Is the person set up?** Yes if any of these exist: `memory/profile.md`, any file in `memory/resume/`, or `memory/target-list.md`. People who started with Aim or Audit have no profile, and that is fine.
- `memory/target-list.md`: count the companies. In the current shape, count only `## ` headings that carry `(bucket: ...)`. In an older list with no bucket headings, count `## ` headings except Profile, Cut, To check, Proposed, Seen but not proposed, Sources, and Never.
- `memory/briefs/`: the newest `YYYY-MM-DD-target-brief.md`. Scout puts what is new at the top of the report. A new role is an item marked NEW as its label. A sentence like "nothing is flagged NEW" means nothing is new.
- `memory/applications.md`: one line per event. For each company and role, the newest line is the current state.
- `memory/offers/`: each offer sheet's top lines, `Reply by:` and `Status:`, and any dated entries after them. An offer is **open** until a line says it was accepted, declined, signed, or withdrawn.
- `memory/prep/`: each sheet's `Interview:` line (the date, or "not booked yet") and the company and round in its file name.
- `memory/debriefs/`: which interviews have a debrief, and any next step with a date or a time frame ("a next chat in the next week or so").
- `memory/resume/`: tailored versions, `YYYY-MM-DD-<company>.md`. Also `pitch/` folders, or page folders named in applications.md.
- `memory/warm-circle.md`: each person's `Next:` line and `I owe:` line.
- `memory/week-one.md`, if /launch wrote one: the first company, and today's line in the plan.
- `memory/story-ledger.md` (how many entries, how many not yet used), `memory/voice/comment-list.md` (does it name at least one person?) and `memory/voice/drafts/` (the newest draft whose status says posted, and the date on that status line; the file name date is the draft date, not the post date).
- Which kits are installed: `.claude/commands/<kit>.md` for setup, aim, audit, rewrite, tailor, story-miner, brand, voice-and-tone, teaser-video, circle, prep, offer, launch and today; `.claude/agents/scout.md` for scout; `.claude/skills/pitch/SKILL.md` for pitch.

## Before the tiers: two stops

1. **Not set up at all** (none of the files in the first read item exist): the move is `/setup` with their resume. If setup is not installed but aim is, the move is `/aim`. If neither is installed: "Install the Setup kit from joseplatero.com/build/start, then type /setup." Stop here.
2. **Fewer than 3 companies** in the target list, or no list: the move is `/aim`. Stop here.

## The tiers

Collect every item that applies, then order them: Tier 1 first, then Tier 2, then Tier 3. Inside a tier, the nearest date or the most overdue comes first. A date that is only possible ("could be today", "if it arrived today") counts as its earliest possible day, so a deadline is never sorted later than it might be. Same date: the company ranked higher in the target list comes first. The first item is **the move**. The next two are "Also today".

**Tier 1: a real deadline in the next 3 days, or one that just passed.**
- **An open offer with a reply-by date in the next 3 days**, or a possible date in that window. Name the company and the date, and how many days are left. Move: `/offer`.
- **An interview in the next 3 days with no prep.** From applications.md ("interview booked: <round>, <date>") or a debrief's next step. No sheet in `memory/prep/` for that company and round. Move: `/prep <Company>, <round>, <interviewer if named>`.
- **An interview that happened with no debrief.** A prep sheet whose `Interview:` date has passed, or an "interviewed" line, and no file in `memory/debriefs/` for that company dated on or after it. Move: `/prep debrief <Company>`. One line why: the details fade within days.

**Tier 2: ready, and only waiting on the person.**
- **An open offer with no reply-by date**, or one more than 3 days away. Move: `/offer`, and say in one line that the first step is to get the terms and the date in writing.
- **A likely next interview.** A debrief's next step with a time frame ("in about a week"): count it from the debrief's date as an `about` date. If that date is within the next 7 days and there is no prep sheet for that company's next round, move: `/prep <Company>, <the round the debrief names>`.
- **Built or tailored, not sent.** If `memory/week-one.md` still has an open step of the application chain dated today or earlier (rewrite or tailor) before its send step, the plan's step is the move instead, and the send waits for its own day. Otherwise: a pitch page or a tailored resume for a role, and the newest line for that role says not sent or not applied, or there is no line at all. An applications.md line that names a built page is enough; the page folder may sit outside `memory/`. A tailored resume is `memory/resume/YYYY-MM-DD-<company>.md` (never `-rewrite`); find its role in the file's own heading or in `memory/postings/` with the same date and company. Move: "Send your <Company> application: <the files>. You send it yourself. Then tell /tailor or /pitch it is sent, so it is logged." Most recent first.
- **A new role nobody acted on.** The newest brief marks a role NEW and applications.md has no line for that company and role. Move: `/tailor <posting link>`, then `/pitch` if they really want it. Name the company, the role, and the link from the brief.
- **A message drafted, not sent.** A person in the circle with a `Draft:` line. Move: "Send your message to <name>, or drop it. You drafted it on <date>. When it is out, tell /circle it is sent." Never suggest drafting again for someone who has a Draft line.
- **Someone is owed something.** A person whose `I owe:` is not `nothing` and who has no `Draft:` line. Move: `/circle draft <name>`, with what is owed.
- **An interview more than 3 days away with no prep.** Move: `/prep ...` as in Tier 1.

**Tier 3: the routine.**
- **No morning check yet.** Scout is installed and there is no brief dated today. Move: say `scout`. Never run it from here. If scout is not installed, skip this silently.
- **Someone in the circle is due.** A `Next:` date today or earlier, and no `Draft:` line. Move: `/circle draft <name>`, the most overdue one, with the reason from `Next:`. If more than one is due and this item is shown, add after the shape: "Others are due too: /circle review." If the item is cut by the three-move limit, leave that line out too.
- **Sent, then silence.** Newest line says applied or sent, more than 14 days ago, nothing since. This is a "Waiting on" line, not a move, unless the circle has someone at that company: then `/circle draft <name>` is a Tier 3 move.
- **A debrief's next step.** A next step with a date or time frame that has passed and nothing since: a "Waiting on" line.

**The week-one plan.** If `memory/week-one.md` has a section for today's date, its one real task (not the /today, scout or comment lines) is the first Tier 2 item, ahead of the others in that tier, worded as the plan words it, with "(your week-one plan)" after it. If a tier item already covers the same thing, show it once. If the plan was written today and its first day is tomorrow, add one line after the shape instead: "Week one starts tomorrow: <day 1's task>. First company: <name>."

**The public routine never counts as urgent.** Only if the search is not quiet and voice-and-tone is installed, and only in "Also today" or under "Nothing urgent today", never as the first move. Never suggest installing it from here:
- `memory/voice/comment-list.md` names at least one person: "Comment on two posts from your list: paste a post and type `/voice-and-tone comment`."
- No post marked posted in the last 4 days: "A post is due this week: `/voice-and-tone ideas`." If `memory/brand.md` lists Posting days, say it on those days only: "Today is a posting day: `/voice-and-tone ideas`." If story-miner is installed and `memory/story-ledger.md` is missing or has fewer than 5 entries, say instead: "Fill your story ledger first: `/story-miner`."
- The comment list is missing or empty: "/voice-and-tone can build your comment list." Only if nothing else fills "Also today".

A move that needs a kit the person has not installed: give the move, then "That needs the <Kit> kit: joseplatero.com/build/start." One line.

## Reply in exactly one of these shapes

When there is a move:

```
Today, YYYY-MM-DD

Do this first: <the exact thing to type or do>
<One line: why, with the file and the date it comes from.>

Also today:
- <second item, one line>
- <third item, one line>

Waiting on: <one line, only if something is waiting; otherwise leave it out>
```

When no tier item applies:

```
Today, YYYY-MM-DD

Nothing urgent today.
<One line: how many companies, what is in flight, who is due next in the circle and when.>
<Optional, one line: a public routine item, if one applies.>
```

Leave out "Also today" and "Waiting on" when they are empty. Never add a summary or encouragement after the shape.

## /today week

If the text after /today is "week", the window ahead is today plus the next 6 days, and the window behind is the last 7 days. Read only, in this shape, at most twelve lines:

```
This week, YYYY-MM-DD to YYYY-MM-DD

Deadlines: <interviews and offer reply-by dates in the window, with dates, or "none">
In flight: <company, role, current state, days since; one per line, at most four>
Circle: <who is overdue now or due in the window ahead, or "nobody">
Scout: <briefs in the last 7 days, and how many NEW roles they flagged>
Posts: <posts marked posted in the last 7 days, only if the search is not quiet>

Do this first: <the move for today, as above>
```

## Anything else after /today

A posting link: the move is `/tailor <link>`, one line. A question about their search: answer it from the files in a few lines, with the file each fact comes from. If the files do not answer it, say which kit would.
