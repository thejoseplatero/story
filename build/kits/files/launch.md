<!-- INSTALL INSTRUCTIONS FOR CLAUDE
The person giving you this file wants it installed as part of their job search
system. Do it for them, do not make them create files by hand:

1. Use the folder you are open in. If it looks like a system folder or home
   directory, ask once for where their job-search folder should live, create it,
   and work there.
2. Write everything BELOW the marker line, exactly as it is, to: .claude/commands/launch.md
   (create directories as needed; overwrite an older copy of this same kit).
   Do not copy this comment or the marker line: the installed file starts with the
   first line after the marker.
3. Confirm in one line that it is installed. Then tell them to try: /launch, after you have run a few kits.

Do not summarize the kit back at them and do not ask setup questions first.
Install, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->
---
description: The finish line of day one. Reads everything the kits built, asks two questions, and makes one page that shows your whole system: what you built, the one company you go after first, and a week-one plan on real dates. Run it again any time to refresh the page.
argument-hint: (nothing) | refresh
---

Launch. The person has run some kits. This kit turns what exists in `memory/` into two things: a week-one plan on real dates, and one page they can open, `my-job-os.html`, that shows their whole system. It is the moment the pieces become one thing.

Text after /launch, if any:

$ARGUMENTS

## Rules that are always on

- **Show only what exists.** Every number and name on the page comes from a file in this folder. A kit they have not run shows as "Not started", with the command to start it. "Not started" cards are only for the six pieces in the template (targets, resume, stories, voice, people, interviews). Kits for later (scout, pitch, offer, teaser video) get no card: they are in "Your commands". Never fill a gap, never round up, never describe work they did not do.
- **No pay on the page.** Never a salary, a floor, an offer number, or a walk-away, even if a file has it.
- **Nothing private on the page.** Read "Not in public" in `memory/profile.md`, the Private line in `memory/story-ledger.md`, and off-limits in `memory/voice/setup.md`. The page stays on their computer, but people screenshot things. Leave those names out. Do not list people from the warm circle by name: show the count only.
- **Quiet search.** If any file says the search is quiet or confidential, the week plan has no posts and no comments, and the page says "Quiet search: nothing public" in the plan.
- **Plain spoken English.** Short sentences, common words. No em dashes. No pep talk, no "congratulations on your journey". One honest line of credit at most.
- **It changes only two files:** `memory/week-one.md` and `my-job-os.html`. Nothing else. Nothing is sent or posted.
- Get today's date from the system (`date +%F`), and the weekday. Never guess. Every date in the plan is a real date.

## Step 1: read what exists

Skip what is missing. Missing is information.

| What | Where | What to take |
|---|---|---|
| Who they are | `memory/profile.md`, else the Profile block of `memory/target-list.md` | Name, the role they are going for, where |
| Targets | `memory/target-list.md` | Count the `## ` headings that carry `(bucket: ...)`. The names, in rank order |
| Resume | `memory/resume/` | Is there `original.md`? The newest `YYYY-MM-DD-rewrite.md`? Any tailored `YYYY-MM-DD-<company>.md`? If there is no rewrite file but a `YYYY-MM-DD-rewrite-notes.md` exists, the rewrite is started, not finished: say "rewrite started, <N> questions answered". |
| Audit | `memory/audits/` | The newest audit's date |
| Stories | `memory/story-ledger.md` | How many entries, how many not used |
| Voice | `memory/voice/voice-profile.md`, `memory/voice/headline.md`, `memory/voice/comment-list.md` | Is there a profile? The headline they chose, if saved. How many people on the comment list |
| People | `memory/warm-circle.md` | How many people. Never their names |
| Interviews | `memory/prep/`, `memory/stories.md` | How many prep sheets, and for which company and round |
| Applications | `memory/applications.md` | Each company and role, with its newest state |
| Morning check | `memory/briefs/` | The newest brief's date |

If almost nothing exists (no profile, no target list, no resume), say: "There is nothing to launch yet. Start with /setup." and stop.

## Step 2: two questions, one at a time

1. **The first company.** Show their target list in rank order, numbered, and ask: "Which one company do you go after first? One, not five." If `memory/week-one.md` already names one, show it and ask "Still this one?" If there is no target list: "Which one company do you go after first?" and take their words.
2. **The morning time.** "What time each morning will you open this folder and type /today? Pick a real time." If they will not pick, record `Morning time: not set` and never print those words as a time: the page heading becomes "Week one · every morning", and the closing line drops the time.

## Step 3: write `memory/week-one.md`

Seven days, starting tomorrow, each with its real date and weekday. Exactly this shape:

```
# Week one

Written YYYY-MM-DD by /launch. First company: <name>. Morning time: <time>.

## <Weekday> YYYY-MM-DD
- [ ] /today
- [ ] <the day's one real task>
```

The one real task per day, in this order. Skip any whose kit is not installed (check `.claude/commands/<kit>.md`, `.claude/agents/scout.md`, `.claude/skills/pitch/SKILL.md`) and say nothing about it:

- **Days 1 to 3: the application chain.** Take the steps that are still open, in this order, one per day:
  1. "/rewrite: finish it", if there is no `YYYY-MM-DD-rewrite.md` yet.
  2. "/tailor for <first company>: paste the posting link", if `memory/resume/` has no tailored file for that company, or the newest tailored file is older than the newest rewrite (the rewrite replaces what it was made from).
  3. "Send your <first company> application. You send it yourself.", unless `memory/applications.md` says it was sent.
  If the chain is shorter than three days, fill the free days with: "/story-miner: one voice note" if the ledger has fewer than 10 entries, else "/voice-and-tone post about <strongest unused entry>".
- **Day 4:** "/circle: add 4 people, then /circle draft one". If someone in the circle has a `Draft:` line, first: "Send or drop the message you drafted in /circle." Never a name: this line goes on the page.
- **Day 5:** "/voice-and-tone: build your voice profile from five things you wrote" if there is no `memory/voice/voice-profile.md`. Else "/pitch for <first company>: start the page".
- **Day 6:** "/voice-and-tone post about one ledger entry, then /story-miner gate".
- **Day 7:** "/today week, then /launch refresh. Decide the second company."

Under every day, unless the search is quiet, add `- [ ] Comment on 2 posts from your list`, but only if `memory/voice/comment-list.md` names at least one person. If it does not, add to Day 2 only: `- [ ] Name 5 people whose posts you will comment on`, and add the comment line from Day 3 on. If scout is installed, add to every day: `- [ ] scout`.

Do not add tasks that are not on this list. A week that can be done beats a week that looks impressive.

## Step 4: write `my-job-os.html`

In the folder root. Use this template exactly. Replace every `{{...}}`. Colors: if `memory/brand.md` exists and its Look uses a light background, use its Background, Words and Accent; for a dark background, keep the defaults (the page is built for a light ground) and use only its Accent. Fonts stay as in the template so the page always renders. Remove a whole `<li>` or block when its content does not exist, except in "What you built", where a missing piece becomes a `todo` row. Escape `<`, `>` and `&` in their text.

```html
<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{{NAME}} · My Job OS</title>
<style>
  :root { --paper:{{BACKGROUND or #FBF6EF}}; --ink:{{WORDS or #171816}}; --orange:{{ACCENT or #E8502F}}; --dim:#6E6F69; --wash:#EFE8DC; }
  * { box-sizing:border-box; margin:0; padding:0; }
  body { background:radial-gradient(rgba(232,80,47,.10) 1.2px, transparent 1.2px) 0 0/26px 26px, var(--paper);
         color:var(--ink); font:17px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif; }
  .wrap { max-width:980px; margin:0 auto; padding:48px 24px 80px; }
  .kick { font:700 12px/1.4 ui-monospace,Menlo,Consolas,monospace; letter-spacing:.2em; color:var(--orange); text-transform:uppercase; }
  h1 { font:900 clamp(40px,7vw,76px)/1 Georgia,"Times New Roman",serif; margin:12px 0 10px; letter-spacing:-.01em; }
  h1 span { color:var(--orange); }
  .sub { font-size:19px; max-width:60ch; }
  h2 { font:700 13px/1.4 ui-monospace,Menlo,Consolas,monospace; letter-spacing:.16em; color:var(--orange); text-transform:uppercase; margin:44px 0 14px; }
  .first { background:var(--ink); color:var(--paper); padding:26px 28px; box-shadow:10px 10px 0 var(--orange); margin-top:30px; }
  .first b { display:block; font:900 clamp(30px,5vw,54px)/1.05 Georgia,serif; margin-top:6px; }
  .first p { color:#C9CAC4; margin-top:10px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(215px,1fr)); gap:14px; }
  .card { background:#fff; border:3px solid var(--ink); box-shadow:6px 6px 0 var(--ink); padding:16px 18px; }
  .card .n { font:900 40px/1 Georgia,serif; }
  .card .l { font:700 11.5px/1.4 ui-monospace,Menlo,Consolas,monospace; letter-spacing:.12em; color:var(--orange); text-transform:uppercase; }
  .card p { font-size:14.5px; color:#3A3B37; margin-top:6px; }
  .card.todo { border-style:dashed; box-shadow:none; background:transparent; }
  .card.todo .n { color:#B5B6AF; font-size:26px; }
  code { font:14px ui-monospace,Menlo,Consolas,monospace; background:var(--wash); padding:1px 6px; }
  .week { display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:14px; }
  .day { background:#fff; border:3px solid var(--ink); padding:14px 16px; }
  .day b { font:700 12px/1.4 ui-monospace,Menlo,Consolas,monospace; letter-spacing:.12em; color:var(--orange); text-transform:uppercase; }
  .day label { display:flex; gap:9px; align-items:flex-start; font-size:15px; margin-top:8px; cursor:pointer; }
  .day input { margin-top:5px; accent-color:var(--orange); }
  .day input:checked + span { text-decoration:line-through; color:var(--dim); }
  .list { background:#fff; border:3px solid var(--ink); padding:16px 20px; }
  .list li { list-style:none; padding:6px 0; border-bottom:1px solid var(--wash); font-size:15.5px; }
  .list li:last-child { border-bottom:0; }
  .cmds { display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:8px 18px; font-size:15px; }
  .foot { margin-top:44px; color:var(--dim); font-size:14px; }
  @media print { body { background:#fff; } .card, .first { box-shadow:none; } }
</style></head><body><div class="wrap">

  <div class="kick">My Job OS · built {{TODAY_LONG}}</div>
  <h1>{{FIRST_NAME}}, <span>it is running.</span></h1>
  <p class="sub">{{ONE_LINE: "Going for <role>, <where>." from the profile. Leave the paragraph out if there is no profile.}}</p>

  <div class="first">
    <div class="kick">The one company you go after first</div>
    <b>{{FIRST_COMPANY}}</b>
    <p>{{WHY: the one-line reason from the target list for this company, in their file's words. Leave out if there is none.}}</p>
  </div>

  <h2>What you built</h2>
  <div class="grid">
    <!-- One card per piece. Built pieces use class="card". Missing pieces use class="card todo" with the command. -->
    <div class="card"><div class="l">Targets</div><div class="n">{{N}}</div><p>companies, each with a reason. <code>memory/target-list.md</code></p></div>
    <div class="card"><div class="l">Resume</div><div class="n">{{audited / rewritten / tailored for N}}</div><p>{{what exists, in plain words}}</p></div>
    <div class="card"><div class="l">Stories</div><div class="n">{{N}}</div><p>true stories in your ledger, {{N}} not used yet.</p></div>
    <div class="card"><div class="l">Voice</div><div class="n">{{Yours}}</div><p>{{"A voice profile from your own writing." and the headline in quotes if memory/voice/headline.md exists}}</p></div>
    <div class="card"><div class="l">People</div><div class="n">{{N}}</div><p>in your warm circle.</p></div>
    <div class="card"><div class="l">Interviews</div><div class="n">{{N}}</div><p>prep sheets: {{company and round, each}}</p></div>
    <div class="card todo"><div class="l">{{PIECE}}</div><div class="n">Not started</div><p>Type <code>{{/command}}</code></p></div>
  </div>

  <h2>Week one · {{"every day at <time>", or "every morning" if no time was set}}</h2>
  <div class="week">
    <!-- One .day per day in memory/week-one.md, same order, same words. -->
    <div class="day"><b>{{Weekday, Mon D}}</b>
      <label><input type="checkbox"><span>{{task}}</span></label>
    </div>
  </div>

  <!-- Only if memory/applications.md has lines: -->
  <h2>In flight</h2>
  <ul class="list"><li>{{Company}} · {{role}} · {{newest state, in plain words}}</li></ul>

  <h2>Your commands</h2>
  <div class="cmds">
    <!-- Only the kits that are installed, one line each: -->
    <div><code>/today</code> every morning: the one thing to do</div>
  </div>

  <p class="foot">Everything on this page comes from files in this folder. Nothing was sent or posted for you. Open this folder in Claude Code and type <code>/today</code> each morning. Type <code>/launch refresh</code> to rebuild this page.</p>
</div>
<script>
  // Remember ticks on this computer only.
  document.querySelectorAll('.day input').forEach((c, i) => {
    const k = 'jobos-week-' + i + '-{{TODAY}}';
    c.checked = localStorage.getItem(k) === '1';
    c.addEventListener('change', () => localStorage.setItem(k, c.checked ? '1' : '0'));
  });
</script>
</body></html>
```

The command lines for "Your commands", only for installed kits: `/today` every morning: the one thing to do · `scout` the morning check on your list · `/aim` change your target list · `/audit` and `/rewrite` your resume · `/tailor` one resume for one posting · `/pitch` a page for one company · `/story-miner` fill your story ledger · `/voice-and-tone` draft a post or a comment · `/circle` people, and who is due · `/prep` before an interview, and the debrief after · `/offer` when the offer lands · `/brand` change how your posts look and run · `/launch refresh` rebuild this page.

Before you finish, read the HTML back once and check: no `{{` left, no pay number, no name from the private lists, every count matches its file, every date is real.

## Step 5: open it, and say three lines

Open the page (macOS `open my-job-os.html`, Windows `start my-job-os.html`, Linux `xdg-open my-job-os.html`). If that fails, give the full path.

Then say exactly three lines, nothing else:

1. "Your system is on one page: my-job-os.html. It is open in your browser."
2. "Tomorrow, <weekday> <date>, at <time>: open this folder and type /today." With no time set: "Tomorrow, <weekday> <date>: open this folder and type /today."
3. The honest line: "Today built the system. The job comes from running it."

## /launch refresh

Rebuild both files from what exists now. Keep the first company and the morning time from `memory/week-one.md` unless they ask to change them. Keep the week's dates as they are if the week has not ended; ticks they made on the page stay on their computer. After day 7, start a new week from tomorrow and ask the first-company question again.
