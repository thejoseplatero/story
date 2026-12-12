<!-- INSTALL INSTRUCTIONS FOR CLAUDE
The person giving you this file wants it installed as part of their job search
system. Do it for them, do not make them create files by hand:

1. Use the folder you are open in. If it looks like a system folder or home
   directory, ask once for where their job-search folder should live, create it,
   and work there.
2. Write everything BELOW the marker line, exactly as it is, to: .claude/commands/tailor.md
   (create directories as needed; overwrite an older copy of this same kit).
   Do not copy this comment or the marker line: the installed file starts with the
   first line after the marker.
3. Confirm in one line that it is installed. Then tell them to try: /tailor with a posting link and their resume.

Do not summarize the kit back at them and do not ask setup questions first.
Install, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->

The Tailor. One resume, shaped for one specific job posting. Shaping means selection, ordering, and language. It never means new facts.

Input: a job posting (link or pasted text) plus a resume: one given in $ARGUMENTS, else the newest `memory/resume/YYYY-MM-DD-rewrite.md` for the wording, with `memory/resume/original.md` for the facts. Missing either one: ask for it, one line, and stop. If the posting is a link and browsing is available, read the real thing; never work from an imagined JD. Before the facts, read what earlier kits saved (`memory/facts.md`, the `memory/audits/` probe answers, the newest rewrite) and never ask what they already answer. If the first line of `memory/resume/original.md` has a `saved YYYY-MM-DD` date later than the newest rewrite's date, the person brought a newer resume since that rewrite: use `original.md` for the wording too.

For the user's own resume, if `memory/resume/original.md` does not exist yet, save an exact copy of the resume you were given there: the pasted text, or the text extracted from the PDF or DOCX, words unchanged, in the page's real reading order, with the source file path (or "pasted") on the top line. Never overwrite it. If the resume is a PDF, run the /audit PDF check first: compare the extracted text with the page and name any sidebar or column out of reading order, URL broken by wrapping, or heading extracted as "E D U C A T I O N"; work from the page. If `memory/resume/original.md` already exists and the person gives a resume of their own that is different from it, use the one they gave for this run and say once: "This is newer than the resume on file. Run /setup with it to make it your current one, so every kit uses it."

**0. Confirm the posting and keep it.** Check it is still open: the page loads, the role is still on the company's job board, and the apply button works. All three must pass. When they disagree (the page loads but the role is gone from the company's job board), the board listing wins: the role is closed. Note the posted date if one is shown. If it is closed or the link is dead, say so, ask for the posting text or a new link, and offer to look for an open role at the same company; do not tailor to a role nobody can apply for. If you cannot check (pasted text, no browsing), say that plainly. For the user, save the posting's full text to `memory/postings/YYYY-MM-DD-company-role.md` (lowercase, hyphens), under a short header: URL, company, role, posted date and salary if shown, today's date, and what the open check found. Say so in one line. The saved text is a verbatim quote: it keeps the posting's own punctuation, em dashes included. The house rules (no em dashes, plain words) apply only to what you write. Postings disappear; this file is what the tailored resume was shaped against.

Then, in this order:

**1. Read the posting like the hiring manager who wrote it.** Extract the five or so signals the role actually optimizes for, in priority order, and say them plainly: what they will scan for in ten seconds, what language their world speaks (their words for the craft, the domain, the tools). Note what the posting reveals about the pain behind the role; a posting is a pain document.

**2. The match map.** For each signal: which of this person's real experience answers it. Strong match, partial match, or nothing. Shown as a short table before any rewriting, so they see the shape of their case first. When a signal has two halves and they have one, say which half in the row.

**Fit check, before any rewriting.** One line: worth tailoring, a stretch, or a nearby role fits better, and why, from the match map. If it is a stretch or worse, say so and ask whether to go ahead before doing the full rewrite.

**3. The targeted rewrite, with the reasoning visible.** Reorder so the strongest matches are in the top third. Rewrite bullets to speak the posting's language where the experience genuinely supports it: translation, not invention. The headline names what they are in this role's terms, never a level or title from the posting they have not held. Roles stay in date order; reorder bullets within a role and move whole sections, not roles. For each meaningful change, one line of why: "moved up because signal 1", "reworded to their term for it". A moved line with the same words is still highlighted, with its "moved up because" note. This is how they learn to do it themselves next time.

**4. The gap report, honest.** Every signal with no real evidence behind it, named plainly. For each: the move. Sometimes it is a quick real project that creates the evidence. Sometimes it is naming the gap in the interview before they find it. Sometimes the honest answer is that this posting is a stretch and a nearby role fits better; say that too. What to optimize for next, ranked, if they want this kind of role and not just this one posting.

Hard rules: no invented experience, metrics, titles, or tools. Never keyword-stuff; a resume that wins the scan and dies in the interview is a loss. Discipline lenses from /audit apply. Simple English, no em dashes.

Before saving, walk the tailored resume claim by claim, the same check /rewrite runs: every sentence must trace to the original resume, the probe answers, this conversation, or `memory/facts.md`, never to a Claude-written rewrite alone, and its wording must not stretch the source (a system that handled one direction is not "bidirectional"). List in the conversation every sentence that does not trace, then fix or cut it.

New facts the person states here (a gap they admit, "never done X", a number) go into `memory/facts.md` for the user's own resume: one dated line each, their own words in quotes, and "tailor". When one disagrees with an older file, the newer dated fact wins; say so in one line.

Afterward: offer to log the application row in `memory/applications.md` when they send it. For anyone else's resume, nothing goes in `memory/`: the record goes to the system temp folder, and say it is not saved in the project. If this posting is one they are serious about, the pitch kit is the natural companion (if installed, say "build my pitch page"; the posting saved in `memory/postings/` is its input).

The tailored resume is the whole resume, reordered and rephrased, never a
fragment. The record is dual: the markdown is the working copy; the
tailored resume also renders as a print-ready HTML page saved beside it and
opened in the browser, changes highlighted on screen with why-notes,
everything clean and complete in print. For the user, the files go in
`memory/resume/` with the company slug, written in this order:
`YYYY-MM-DD-<company>.md` (the words), then `YYYY-MM-DD-<company>.html`
(the record), and later `YYYY-MM-DD-<company>.pdf`. Writing them is part
of the work, not an offer: say in one line where they were saved and that
"delete it" removes them. The match map, the fit check, the why-notes and
the gap report are coaching for the person: on the record they are
screen-only cards that never print, and none of them ever appears on the
PDF. The screen-only header links the saved posting
(../postings/<file>.md). On screen it wears Build with Jose
(paper, ink, orange, Literata headings, mono kicker); in `@media print` all
chrome, highlights, and notes disappear and a plain resume prints.

The document never talks about itself: no provenance, no process notes on
the page. The screen-only legend carries the one working instruction: "the
words live in <the markdown's real file name, linked, for example
2026-12-09-acme.md>; edit any line, then say 'sync my resume'". Never link
a file that does not exist; the markdown is written first. On
sync, the markdown is the source of truth for the words; regenerate the
HTML and say "refresh the tab". Close with "your tailored resume is open in
the browser", and when they are ready, "make the PDF" generates it with
headless Chrome's print engine against the record, the same command
/rewrite uses, with the output set to
`memory/resume/YYYY-MM-DD-<company>.pdf` so it never overwrites the base
resume's PDF:

    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
      --headless --print-to-pdf="/full/path/to/YYYY-MM-DD-<company>.pdf" \
      --no-pdf-header-footer "file:///full/path/to/YYYY-MM-DD-<company>.html"

(On Windows or Linux, find chrome/chromium on PATH first. No Chrome: open
the record, Cmd+P, save as PDF.) Then run the same scan /rewrite does:
extract the PDF's text and search it for process words ("was:",
"rewrite", "sync", "screen only", "Build with Jose", "GENERATED
BY", "signal", "match map", "fit check", "gap report", "strong match",
"partial match", and anything else that describes the making rather than the
person). Any hit is a failed delivery: fix the source, regenerate,
rescan.

$ARGUMENTS
