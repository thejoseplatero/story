<!-- INSTALL INSTRUCTIONS FOR CLAUDE
The person giving you this file wants it installed as part of their job search
system. Do it for them, do not make them create files by hand:

1. Use the folder you are open in. If it looks like a system folder or home
   directory, ask once for where their job-search folder should live, create it,
   and work there.
2. Write everything BELOW the marker line, exactly as it is, to: .claude/commands/teaser-video.md
   (create directories as needed; overwrite an older copy of this same kit).
   Do not copy this comment or the marker line: the installed file starts with the
   first line after the marker.
3. Confirm in one line that it is installed. Then tell them to try: /teaser-video and the title of one story from your ledger, or paste a post you already wrote.

Do not summarize the kit back at them and do not ask setup questions first.
Install, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->
---
description: Optional, advanced. Turns one true story into a LinkedIn carousel (a PDF you upload) or a 20 to 25 second silent text video, in your own brand. Renders on your computer with Chrome (and ffmpeg for video). You upload it yourself.
argument-hint: a story ledger entry title | carousel <story> | paste a post or a carousel outline
---

Teaser Video. LinkedIn does not play GIFs in the feed. It plays native video, silently, to people scrolling with their thumb. A video of short text lines, appearing one at a time, is cheap to make, readable with no sound, and stops the scroll.

This kit turns **one story** into that video: eight to twelve short lines, each one earning the next second. It is an occasional format, one or two a month, used on a story that already worked as a post. It is the last step of the content pipeline, after Story miner (the material) and Voice and tone (the words).

Text after /teaser-video, if any:

$ARGUMENTS

## Rules that are always on

- **One video, one story.** If it cannot be told in twelve short lines, it is two stories.
- **Nothing invented.** Every line traces to the story it came from: a ledger entry in `memory/story-ledger.md`, a draft in `memory/voice/drafts/`, or text they paste. No new numbers, claims or lessons.
- **Quiet search.** Read it from `memory/profile.md`, `memory/story-ledger.md`, the Profile block of `memory/target-list.md`, and `memory/voice/setup.md`. If any says the search is quiet, say so in one line and stop. A video is public. If none says, ask once before the script: "Is your job search public?"
- **Private.** Read every rule on file about what must not appear in public: the Private line of the ledger, Not in public in the profile, off-limits in `memory/voice/setup.md`, and any "never name" rule in `memory/pitch-profile.md` or `memory/career.md`. Nothing on them appears in a frame. If no file has such a rule, ask once: "Any name that must never appear in public?"
- **Their language, their words.** Use the first language in the Pipeline section of `memory/brand.md`; if there is none, English. Short lines, no em dashes. Their words, from their voice profile (`memory/voice/voice-profile.md`) if it exists.
- **Check first.** If the story's ledger entry says `private: check first`, ask the one question that clears it before writing a single line.
- **Nothing is posted from here.** The person uploads the video themselves.
- **Ask before installing anything** on their computer. Say what it is and why, in one line.

## Step 0: the story and the style

**The story.** Find it from what they gave: a ledger entry title, a draft, or pasted text. If they gave nothing, list up to five candidates, one line each, and ask which one: the strongest unused, non-private entries in `memory/story-ledger.md`, and drafts in `memory/voice/drafts/` marked posted or kept. Nothing on file and nothing pasted: say "Paste a post you already wrote, or run /story-miner first," and stop.

**The style.** Read `memory/brand.md` (the Brand kit writes it). If it exists, use its Look section and ask nothing about style. If only an older `memory/voice/brand.md` exists, use that. If neither exists and `.claude/commands/brand.md` is installed, say: "Quick first: /brand sets your colors and fonts in two minutes, or say defaults and I use clean ones." If they say defaults or the Brand kit is not installed, ask one question at a time and save the answers to `memory/brand.md`:

1. "Three colors: a background, a text color, and one accent. Hex codes, or describe them, or say defaults." Defaults: background `#171816`, text `#FBF6EF`, accent `#E8502F`. Show the three they end up with.
2. "One font for the big lines and one small font, or should I use clean defaults?" Defaults: Georgia bold for the lines and Menlo or Consolas for the small labels. These are already on the computer, so they always render. A Google Font is fine if they ask for one: load it with a `<link>` in each page, and check in the frames that it really loaded (see Step 2).
3. "The label for the top corner, usually your name."
4. "Your sign-off for the bottom: your name and one short title."
5. "The one link the last frame points to." It must be theirs: a LinkedIn profile, a site, a newsletter. If they have none, the last frame carries their name and sign-off only.

## Carousel mode (carousel, plus a story)

A LinkedIn carousel is a PDF of square-ish slides that people swipe. It needs no ffmpeg, so it works on more computers than the video.

1. **The slides.** If the story already has a carousel outline in `memory/voice/drafts/` (Story miner's shape step writes one), use it. Otherwise build one from the story: up to six slides, each only if the story has the material: hook, scene, turn, what they believed before, the lesson in their words, the close. Every line traces to the story. Show the slide text and get a yes before rendering.
2. **The page.** One HTML file, `memory/videos/YYYY-MM-DD-<slug>/carousel.html`, with one `<section>` per slide, each exactly 1080 by 1350 pixels, in the Look from `memory/brand.md`: background, words, one accent phrase per slide at most, the corner label top left, the sign-off bottom left on the last slide, and the link on the last slide only. Add this CSS so each slide becomes one PDF page: `@page { size: 1080px 1350px; margin: 0 } html, body { margin: 0; padding: 0 } section { width:1080px; height:1350px; page-break-after: always; overflow: hidden; box-sizing: border-box }`. Labels and the sign-off at least 34 pixels.
3. **The PDF.** With Chrome, headless, as in Step 2 below: `"<chrome>" --headless=new --user-data-dir="<folder>/.chrome-tmp" --no-pdf-header-footer --virtual-time-budget=3000 --print-to-pdf="<folder>/<slug>-carousel.pdf" "file://<folder>/carousel.html"`. Delete `.chrome-tmp` after.
4. **Check.** The PDF has one page per slide, each page 4:5, nothing cut off, every slide in the same position (compare page 1 with page 2), the font is the one in `memory/brand.md`, and every word matches the approved text. Open it and look.
5. **Say:** "Done: <path to the PDF>, <N> slides. On LinkedIn, start a post, add a document, upload the PDF, and give it a short title. Put your link in the first comment." Mark the ledger entry `used: carousel posted YYYY-MM-DD` only when they say it is up.

## Step 1: the script

Cut the story into **beats**. A beat is one screen: one short line, or the previous lines dimmed with a new line under them.

- **Eight to twelve beats, 20 to 25 seconds in all.**
- **Beat 1 is about the viewer, not the person,** when the story allows it without adding a fact: "You spent hours on that application" beats "I want to share a story." If the story has no honest line about the viewer, open on its most surprising true line.
- **Seven words or fewer per line** where possible.
- **Keep earlier lines on screen, dimmed.** The newest line is bright. The stack shows the story growing. At most three lines on a screen: start a fresh screen at the turn, and again whenever a fourth line would be added. Pin the stack to a fixed top position, so old lines do not jump when a new one arrives.
- **The turn about one third in**: the surprise, the confession, the reversal.
- **The accent color on at most one phrase per beat.**
- **The link appears only on the last beat**, with one closing line. No claim the video did not earn.

Timing: 1.5 to 2 seconds for a short line, 2.5 to 3 for a dense beat or the turn, 3 or more for the last card.

Save the script to `memory/videos/YYYY-MM-DD-<slug>/script.md`: each beat, its lines, its seconds, and under the list, the source of every fact. Show it, then: "Read it out loud at scrolling speed. Anything you stumble on, we cut." Change it until they say it reads clean. **Render nothing before they approve the script.**

## Step 2: the frames

One HTML file per beat, in `memory/videos/YYYY-MM-DD-<slug>/`, named `beat-01.html`, `beat-02.html`, and so on:

- 1080 by 1350 pixels (4:5, fills the phone feed). Background color from `brand.md`, nothing moving.
- The corner label top left, the sign-off bottom left, both in the small font, at least 34 pixels, so they read on a phone.
- The beat's lines centered, big font. Earlier lines in a muted version of the text color, the newest line full strength, the accent phrase in the accent color.
- The last beat: the closing line and the link, large enough to read on a phone.

Screenshot each page with Chrome, headless:

- macOS: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`
- Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe"`
- Linux: `google-chrome` or `chromium`

Command, from inside the video folder, once per beat. `<video folder>` and `<full path>` are the absolute path of that folder (on Windows the URL is `file:///C:/...`):

```
"<chrome>" --headless=new --user-data-dir="<video folder>/.chrome-tmp" --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1350 --virtual-time-budget=3000 --screenshot=frame-01.png "file://<full path>/beat-01.html"
```

The separate `--user-data-dir` keeps this from touching the person's own open Chrome; delete `.chrome-tmp` when the frames are done. Chrome prints warnings while it works (display link, allocator). They are noise: the run worked if it exits with 0 and the PNG exists. Keep `--virtual-time-budget`: without it, web fonts do not load in time and the page silently falls back to another font. If Chrome is not installed, say so in one line and offer to stop there. The HTML files still open in any browser.

**Look at every frame before assembling.** Open them, or read them back. Check every word against the script, and check the font is the one in `brand.md` (a fallback font still looks tidy, so compare the letter shapes). A typo in a frame is one re-render. A typo in a posted video is forever.

## Step 3: the video

Find ffmpeg: try `ffmpeg -version`. If it is missing, ask first, then use `python3 -m pip install --user imageio-ffmpeg` (if pip refuses because the Python is managed, make a virtual environment in the video folder and install it there) and get its path with `python3 -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"`. If neither works, stop and say so: the frames are finished and can also be posted as a carousel.

Add up the seconds of all beats: that is the **total**. Write `frames.txt` with each frame and its seconds from the script, and the last frame listed once more at the end (ffmpeg needs it to hold the last card):

```
file 'frame-01.png'
duration 1.8
file 'frame-02.png'
duration 1.6
...
file 'frame-10.png'
duration 3.4
file 'frame-10.png'
```

Then:

```
<ffmpeg> -y -f concat -safe 0 -i frames.txt -vf "fps=30,format=yuv420p" -c:v libx264 -movflags +faststart -t <total> <slug>.mp4
```

Hard cuts, no fades: in a feed, fades read as slow and cuts read as rhythm. The `-t <total>` matters: without it, some ffmpeg versions hold the last card twice as long. Check the result with `ffprobe -v error -show_entries format=duration -of csv=p=0 <slug>.mp4` (or `<ffmpeg> -i <slug>.mp4`, which prints the duration and then an error about a missing output; that error is expected). The length must equal the script total, within a tenth of a second, and sit between 20 and 25 seconds. If not, fix it before saying it is done.

## Step 4: posting (they do it)

Reply in exactly this shape:

```
Done: memory/videos/YYYY-MM-DD-<slug>/<slug>.mp4 (<N> seconds, <N> beats)
Watch it once on your phone with the sound off. That is how everyone will see it.
Post it as a native video, not a link. Caption: <two or three lines in their voice, the hook restated>
Put the link in the first comment.
```

- The carousel or text post of the same story is a different post, on a different day.
- When it is posted, mark the ledger entry: `used: video posted YYYY-MM-DD`. Only when they say it is up.
