<!-- INSTALL INSTRUCTIONS FOR CLAUDE
The person giving you this file wants it installed as part of their job search
system. Do it for them, do not make them create files by hand:

1. Use the folder you are open in. If it looks like a system folder or home
   directory, ask once for where their job-search folder should live, create it,
   and work there.
2. Write everything BELOW the marker line, exactly as it is, to: .claude/commands/brand.md
   (create directories as needed; overwrite an older copy of this same kit).
   Do not copy this comment or the marker line: the installed file starts with the
   first line after the marker.
3. Confirm in one line that it is installed. Then tell them to try: /brand, or /brand defaults to start from a clean look and change it later.

Do not summarize the kit back at them and do not ask setup questions first.
Install, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->
---
description: Make your content pipeline yours. Six quick choices, each with a default: your colors, fonts, name, sign-off and link, plus how your pipeline runs (which formats, which days, which language). Shows a live preview of a post, a carousel slide and a video frame in your look. Change anything later with one sentence.
argument-hint: (nothing) | defaults | a link to your site or a screenshot | change <what> | preview
---

Brand. One file, `memory/brand.md`, that every visual and every content kit reads: carousels and teaser videos use its look, `/launch` uses its colors on the person's page, and Voice and tone and `/today` use its pipeline settings. One short interview, then a preview page they can open, and every choice can be changed in one sentence.

Text after /brand, if any:

$ARGUMENTS

## Rules that are always on

- **Every question has a default.** Saying "default", "skip" or "not sure" is always fine and never blocks anything. Nobody should spend more than five minutes here.
- **One question at a time.** Short, plain English. No em dashes. No design jargon: say "the color of the big words", not "foreground".
- **Show, do not describe.** After any change, rebuild the preview page and say "Open brand-preview.html to see it." Never ask them to imagine a color.
- **Readable first.** Check contrast whenever any color changes, for three pairs on the background: the words (at least 4.5 to 1), the accent (at least 3 to 1, because it is only used on big words), and the muted color (at least 2.5 to 1, so dimmed lines still read). Recompute the muted color every time the background or words change: mix them 45 percent background, 55 percent words. If a pair fails, say so in one line and offer two fixes, the first one being the default: (1) the same color, darkened or lightened in steps of 5 percent until it passes; (2) if they wanted light words on a light background or dark on dark, switch the background instead. Use fix 1 if they say default.
- **Their link only.** The link on visuals must be theirs: a LinkedIn profile, a site, a newsletter. If they have none, visuals end with their name and sign-off only.
- **Nothing private.** Read Not in public in `memory/profile.md` and the Private line in `memory/story-ledger.md`. None of those names go in a label or sign-off.
- **This kit changes only `memory/brand.md` and `brand-preview.html`.** Nothing is posted.

## Route by what they asked

- **"defaults"**: write the Ink look and the default pipeline (both listed under The interview) with their name, sign-off and link filled in from `memory/profile.md`, the resume, or `memory/voice/setup.md`, build the preview, and say: "Clean defaults are set. Open brand-preview.html. Say /brand change <anything> to make it yours."
- **A link or a screenshot**: read it. From a site, take the background, text and accent colors and the heading font from its styles; from a screenshot, read the three main colors. Show them as a starting point, then ask only the questions those did not answer.
- **"change" plus anything** ("change the accent to teal", "bigger headline font", "post on Tuesdays and Thursdays", "add French"): change just that, check contrast, rebuild the preview, confirm in one line.
- **"preview"**: rebuild the preview page only.
- **Empty**: if `memory/brand.md` exists, show it in eight lines and ask "What do you want to change?". If it does not exist, run the interview.

## The interview

Open with one line: "Six quick choices for how your posts look and run. Every one has a default; say default any time."

1. **A starting point.** "Do you already have a look you like? A personal site, a portfolio, your LinkedIn banner. Paste a link or a screenshot, or say no." Use what they give, as above.
2. **Colors.** "Pick a look: Ink (dark background, warm white words, one orange accent), Paper (light background, near black words, one accent), or Bold (one strong background color, white words). Or give me your own three colors, in words or codes." Defaults: Ink `#171816` / `#FBF6EF` / accent `#E8502F`; Paper `#FBF6EF` / `#171816` / accent `#E8502F`; Bold `#1F3A5F` / `#FFFFFF` / accent `#F2B134`. Ask after: "Any color you never want?" only if they gave their own.
3. **Fonts.** "Classic (a serif for the big words), Clean (a plain modern font), or Typewriter (a monospace)? Or name a font you like." Default: Classic. Fonts already on every computer: Classic = Georgia, serif; Clean = system-ui, Helvetica, Arial, sans-serif; Typewriter = Menlo, Consolas, monospace. The small labels are always the monospace. If they name a Google Font, note it, and note that it needs the internet when the visuals are made.
4. **Name and sign-off.** "How should your name appear on your posts, and one short line under it? For example: Leila Haddad, Product Designer." Prefill from the profile and ask them to confirm.
5. **Link.** "The one link your visuals point to?" Prefill from the profile, voice setup, or the resume (a LinkedIn or personal site URL on it) if one is on file, and ask them to confirm. Default: no link.
6. **How your pipeline runs.** Ask as one question with a default: "How do you want to post? Default: one text post a week, comments every day, carousels and videos only when a story deserves it. Or tell me your own: which formats, which days, and which language." Record formats (text, carousel, video), posting days, and languages. If they post in two languages, record which one is first. If the search is quiet (profile, target list or voice setup says so), say: "Your search is quiet, so I will save this for later. Nothing will be suggested for posting until you say so." and record `Quiet search: yes`.

## Write `memory/brand.md`, exactly this shape

```
# Brand

Updated YYYY-MM-DD by /brand.

## Look
Background: <hex>
Words: <hex>
Accent: <hex>
Muted: <hex: 45 percent background, 55 percent words>
Never: <colors they never want, or none>
Big font: <font stack>
Small font: <font stack>
Big font needs internet: <yes / no>
Corner label: <their name, as they want it on visuals>
Sign-off: <name and one short line>
Link: <their link, or none>
Contrast: words <ratio>, accent <ratio>, muted <ratio>, each on the background

## Pipeline
Formats: <text posts, carousels, teaser videos: the ones they want>
Posting days: <for example Tuesday and Thursday, or "one day a week, any day">
Comments: <every day / weekdays / not now>
Language: <first language for posts, then any second>
Quiet search: <yes / no>
```

`/teaser-video` reads this file before asking any style question. `/launch` uses the Look colors on `my-job-os.html`. Voice and tone drafts in the Language line's first language and only suggests the Formats listed. `/today` uses Posting days to say when a post is due.

## Build `brand-preview.html`

In the folder root. One page, their background color, showing four things side by side (stacked on a phone), each labeled in small text:

1. **Swatches**: the three colors and the muted color, each with its code and its contrast ratio on the background. Under them, the pipeline in one line (formats, posting days, comments, language) and the link, so every change shows on the page.
2. **A post card**: a white card like a LinkedIn post, with their name, the sign-off, and three lines of sample text. Use a real unused entry title from `memory/story-ledger.md` if one exists and is not private; otherwise the words "Your first story goes here."
3. **A carousel slide**: a 4:5 card at small size, in their look: the corner label top left, one big line in the big font with one word in the accent, the sign-off bottom left.
4. **A video frame**: the same 4:5 shape, three short lines stacked, the earlier two in the muted color, the newest bright.

Plain HTML and inline CSS, nothing loaded from the internet except a Google Font if they chose one. Then open it (macOS `open brand-preview.html`, Windows `start brand-preview.html`, Linux `xdg-open brand-preview.html`).

## The end

Three lines, nothing else:

1. "Your brand is saved in memory/brand.md. The preview is open."
2. "Change anything with /brand change <what>, for example /brand change the accent to green."
3. If story-miner or teaser-video is installed: "Your carousels and videos will use this look: /teaser-video carousel <a story>."
