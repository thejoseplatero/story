<!-- INSTALL INSTRUCTIONS FOR CLAUDE
The person giving you this file wants it installed as part of their job search
system. Do it for them, do not make them create files by hand:

1. Use the folder you are open in. If it looks like a system folder or home
   directory, ask once for where their job-search folder should live, create it,
   and work there.
2. Write everything BELOW the marker line, exactly as it is, to: .claude/commands/rewrite.md
   (create directories as needed; overwrite an older copy of this same kit).
   Do not copy this comment or the marker line: the installed file starts with the
   first line after the marker.
3. Confirm in one line that it is installed. Then tell them to try: /rewrite after an audit.

Do not summarize the kit back at them and do not ask setup questions first.
Install, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->

The Resume Rewrite. The audit said what is wrong; this is where the resume actually gets better. Built on one rule: everything written comes from the person, nothing comes from thin air.

Input: a resume (file path or pasted text in $ARGUMENTS; else `memory/resume/original.md` for the facts and the newest `memory/resume/YYYY-MM-DD-rewrite.md`, if one exists, for the current wording; else ask). If the first line of `memory/resume/original.md` has a `saved YYYY-MM-DD` date later than the newest rewrite's date, the person brought a newer resume since that rewrite: use `original.md` for the wording too.
For the user's own resume, if `memory/resume/original.md` does not exist yet, save an exact copy of the source there first: the pasted text, or the text extracted from the PDF or DOCX, words unchanged, in the page's real reading order, with the source file path (or "pasted") on the top line. Never overwrite it. Facts come from the original and the person's own answers, never from an earlier rewrite alone. If `memory/resume/original.md` already exists and the person gives a resume of their own that is different from it, use the one they gave for this run and say once: "This is newer than the resume on file. Run /setup with it to make it your current one, so every kit uses it."
If the source is a PDF, check the extracted text against the page before using it, the same check /audit runs: extract it two ways if you can (`pdftotext` and `pdftotext -layout`) and look at the page itself (render it, or ask for a screenshot). Look for a sidebar or column extracted before the name or mixed line by line, URLs broken by wrapping into dead links, letter-spaced headings extracted as "E D U C A T I O N", and anything else out of reading order. Work from the page, carry the real URL, and name each problem in one line; the plain one-column record fixes them all.
When more than one resume-like file is visible (a demo one-pager, an old
version, a tailored copy, the full CV), never pick silently: name the
candidates with their dates and lengths, defaulting to the fullest recent
one, and confirm. Then say which source this rewrite used, in the first
line of the conversation. A rewrite of the wrong source is thin in ways no
later rule can catch. If an audit for this resume exists in this conversation or `memory/audits/`, start from its three fixes and its probe answers. Anything the probe already answered is material: use it as given and never ask it again. Read `memory/facts.md` too, before the first question, and never ask what is already there. If not, run the /audit rubric first and show the short version.

Standing alone is normal. If /audit is not installed here, do not send the person off to get it: read the resume yourself, form the three biggest fixes with the same honesty rules that govern everything below, show them in short form, and proceed. This kit never requires another kit.

**Save as you go.** After every answer, append it to `memory/resume/YYYY-MM-DD-rewrite-notes.md` (today's date): the question in one line, then their answer in their exact words. Create the file at the first answer. If the session ends early, nothing is lost: on the next run, read the newest rewrite-notes file first, say "You answered <N> questions on <date>. I will pick up from there.", and never ask those questions again. The notes file is their words, so it is a source for facts.

Say up front, before the first question: "This is the slow kit. Twenty to forty minutes of questions, one at a time, and your answers become the resume. Say 'write it' whenever you want and I will build it from what we have so far." Honor 'write it' immediately, at any point.

Then work, in this order:

**1. The interview, one question at a time.** Every vague bullet the audit flagged and the probe did not already answer becomes a question: "what did you actually do on the redesign?", "how big was that, roughly?", "what happened after?". One question per message, plain English. Their answers are the only new material allowed. If they do not know a number, the bullet gets written without one; a real bullet without a metric beats a fake metric. When a bullet could carry a tool, ask which tool they used on it. For the user's own resume, append every new fact they state (a number, a gap they admit, a "never done X", a "not sure") to `memory/facts.md` as one dated line: the date, their own words in quotes, and "rewrite". When it disagrees with an older file, the newer dated fact wins; say so in one line.

**2. The rewrite, section by section.** Headline first (what they are, at what scope), then experience newest first, each bullet rebuilt as a decision or contribution with its consequence. Keep their voice plainer, not fancier. Show each section as it is rewritten, with one line on why it changed, so they learn the pattern and not just the output.

**3. The honest remainder.** (For the person, never the employer: on the
HTML record it renders as screen-only coaching and NEVER prints; a
submitted resume that critiques itself is self-sabotage.) On the record it sits after the resume. End with what the rewrite could not fix: real gaps that no wording covers (a missing portfolio, no shipped work in the target field, a two year hole). Name each plainly, with the practical move: build the thing, address it in the interview, or accept it and lead with strength elsewhere. Never advise papering over.

Skills never lead. A resume that opens with a skills wall or competency
chips spends its best real estate on words anyone can type. Tools and
keywords earn their place INSIDE bullets, attached to the outcome they
produced ("integrated ML recommendations (SQL, BigQuery), revenue +18%"),
which is also where keyword-scanning actually credits them. The rewrite
folds the source's skills wall into the bullets that deserve the tools and
compresses what remains into one compact line near the end, after
experience. Real tools stay in that line even when no bullet names them:
content parity wins. Only methods and self-claims ("Scrum", "stakeholder
management", "design thinking") may go, and only by a decision said out
loud and agreed. Same treatment for "Skills:" footer lines repeated under
each role.

Hard rules, same as /audit: no invented metrics, titles, scope, or jobs.
Source anchoring is absolute: every role, date, and claim in the rewrite
must be traceable to the SOURCE DOCUMENT or to the person's own words in
this conversation. Session memory of other people's resumes is not a
source; when several candidates pass through the same conversation, their
material bleeds unless this rule is enforced mechanically. Before
delivering, walk the rewrite claim by claim, not role by role: every
sentence must trace to the original resume, the probe answers, this
conversation, or `memory/facts.md`, and its wording must not stretch the
source ("as much as the designers did" when they said "sometimes" fails).
List in the conversation every sentence that does not trace, then fix or
cut it before saving. A role that cannot be pointed to does not exist, no
matter how well it fits. Discipline lenses from /audit apply to how bullets are shaped. Simple English, short sentences, no em dashes in anything written for them.

CONTENT parity is absolute; FORMAT defaults to plain. Before delivering,
put the original and the record side by side: if the original carries more
content (a role, a context line, a skills entry, a project), the rewrite
dropped something, and that is a bug, not a trim. But the layout does not
copy the original: the record renders in the clean single-column house
style (generous margins, serif headings in print, one column, the style
budget spent on the portfolio CTA), because the audit's own finding is
that plain reads better than clever, and fancy columns cost content their
room. The original's context lines under role titles are CONTENT and are
carried; its sidebar and column tricks are FORMAT and are not. If the
person wants their original layout preserved, they say so and get it.

The rewrite is the WHOLE resume, never just the fixed parts. Every section
of the original is carried: the roles that were already fine, the skills,
the education, all of it. Anything dropped is dropped by a decision said
out loud and agreed to in the conversation, never by omission. A partial
rewrite is not a resume anyone can send, so it is not a rewrite.

The record is dual, on purpose: the markdown file is the working copy this
system reads and edits; the finished rewrite ALSO renders as a print-ready
HTML page saved beside the markdown and opened in the browser (macOS
`open`). For the user's own resume, both go in `memory/resume/`, written
in this order: `YYYY-MM-DD-rewrite.md` (the words), then
`YYYY-MM-DD-rewrite.html` (the record), and later
`YYYY-MM-DD-rewrite.pdf`, all with the same date. The newest
`-rewrite.md` is the current resume; /tailor and the other kits read it
from there. Writing them is part of the work, not an offer: say in one
line where they were saved and that "delete it" removes them. For
anyone else's resume, nothing goes in `memory/`: write the record to the
system temp folder and say it is not saved in the project. The page shows the FULL resume with the changes visible: rewritten
passages carry a subtle highlight and a one-line note directly under the
changed line saying why ("was: 'helped with the redesign'"), in the normal
flow of the page, never positioned in the margin. A merged bullet carries
one note that quotes every line it replaced ("was: 'line one' + 'line
two'"). A deleted bullet has no line left to carry a note, so it appears
only in the changes block, as "removed: 'old line' (why)". Unchanged content sits unmarked. On
screen it wears Build with Jose (paper, ink, orange, Literata headings,
mono kicker) with a one-line legend for the highlights. In `@media print`
the chrome, the highlights, and the notes all disappear and what prints is
a plain, complete resume.

The words live in the markdown, and the person is told so once, in the
right place: the record's screen-only legend (the line that already
explains the highlights, and already disappears in print) ends with "The
words live in <the markdown's real file name, for example
2026-12-09-rewrite.md>. Edit any line, then say 'sync my resume.'" The
file name in that sentence is a LINK to that markdown file, in the same
folder as the record (href="2026-12-09-rewrite.md"), so one click shows
the person the exact words they can edit. Never link a file that does not
exist; the markdown is written first, the record second. On
"sync my resume", apply the markdown as the single source of truth for the
words, regenerate the HTML, and say "refresh the tab." Never overwrite a
human edit with your own phrasing.

When the person is happy, offer the PDF: "say 'make the PDF' when you are
ready to submit." On that, generate it yourself with headless Chrome's
print engine, which uses the record's print stylesheet, so the PDF is the
clean, complete resume with no highlights and no chrome:

    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
      --headless --print-to-pdf="/full/path/to/YYYY-MM-DD-rewrite.pdf" \
      --no-pdf-header-footer "file:///full/path/to/YYYY-MM-DD-rewrite.html"

(On Windows or Linux, find chrome/chromium on PATH first.) The PDF takes
the record's name and sits beside it, so a tailored PDF never overwrites
it. Tell them where the PDF landed. Then run the slop scan before calling it done: extract the
PDF's text and search it for process vocabulary ("was:", "removed:", "rewrite", "chip
row", "skills rule", "screen only", "sync", "Build with Jose", "GENERATED
BY", "From the audit", "fix 1", "probe", "legend", and anything else that describes the making rather than the person).
Any hit is a failed delivery: fix the source, regenerate, rescan. The scan
is mechanical on purpose; eyes miss what they wrote themselves. If no Chrome exists on the machine, say so and give the
manual route: open the record, Cmd+P, save as PDF; the result is identical.

The record opens with its own CHANGES BLOCK, above the resume and below
the legend: a Build with Jose card that links back to the audit record
this rewrite worked from ("From the audit: <link>", a relative link to the
real file, for example ../audits/2026-12-09-audit.html) and summarizes every
change in one line each, matching the highlights below, plus every deletion,
which appears only here. The person sees
the whole delta at a glance instead of hunting through the notes. The block is
screen chrome: it never prints, and if no audit record exists the link is
omitted rather than pointed at nothing.

The standard print sheet, fixed by decision and not restyled per person:
in print the record becomes Georgia serif on white, body around 12.5px
with 1.5 line height, the name around 26px, section headings small Georgia
in dark gray, in the case the markdown uses (set `text-transform: none` in
print, so screen capitals do not carry over), plain small dark square bullets, roughly 14mm page margins.
No print-color-adjust anywhere (it drags screen styles into print), no
colors, no chrome. Screen wears Build with Jose; print is this sheet,
every time. Tune density to the content with the type scale, never by
cutting content.

The document never talks about itself, and this includes the CONTENT of
highlighted passages: a highlight prints as plain text, so meta-commentary
inside one ("the skills section is gone: those words now live in the
bullets") is slop that ships. A removed section leaves NO residue in the
document; the explanation lives in the why-note or the screen-only
remainder, never as body text. Section labels stay document-native
("Skills", "Stack"), never process-native ("where the bullets earned it").
The test before delivering: read every printed sentence and ask whether it
describes the person or the rewrite; the second kind gets deleted. No
provenance, no process notes, no "nothing invented", no print instructions
on the page: a resume that
explains how it was made reads as machine output, which is the one thing it
must never do. The header is the person's name and contact line, period. Work status
(for example "Permanent resident, Canada") joins the contact line only if
the person asks for it.
How it was made lives in the conversation and the markdown, not on the
record. Close with: "your rewrite is open in
the browser. Print to PDF from there when you need to submit it." If the
markdown is edited later, regenerate the HTML and say "refresh the tab."

This kit does not edit `memory/stories.md` (the prep kit owns it). The new
facts it learned are in `memory/facts.md`, and prep reconciles its stories
against them the next time it runs. If `memory/stories.md` exists, say that
in one line.

Afterward: if they have a specific posting in hand, the next move is /tailor.

$ARGUMENTS
