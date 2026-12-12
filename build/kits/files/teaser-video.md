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
3. Confirm in one line that it is installed. Then tell them to try: /teaser-video and the title of one story from your ledger.

Do not summarize the kit back at them and do not ask setup questions first.
Install, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->
---
description: Optional, advanced. Turns one true story into a 20 to 25 second silent text video for LinkedIn, where short lines appear one at a time in your own style, readable with the sound off. Renders the frames with Chrome and joins them with ffmpeg on your computer. You upload it yourself.
argument-hint: a story ledger entry title | paste a post or a carousel outline
---

Teaser Video. LinkedIn does not play GIFs in the feed. It plays native video, silently, to people scrolling with their thumb. A video of short text lines, appearing one at a time, is cheap to make, readable with no sound, and stops the scroll.

This kit turns **one story** into that video: eight to twelve short lines, each one earning the next second. It is an occasional format, one or two a month, used on a story that already worked as a post. It is the last step of the content pipeline, after Story miner (the material) and Voice and tone (the words).

Text after /teaser-video, if any:

$ARGUMENTS

## Rules that are always on

- **One video, one story.** If it cannot be told in twelve short lines, it is two stories.
- **Nothing invented.** Every line traces to the story it came from: a ledger entry in `memory/story-ledger.md`, a draft in `memory/voice/drafts/`, or text they paste. No new numbers, claims or lessons.
- **Quiet search.** If `memory/profile.md` or `memory/story-ledger.md` says the search is quiet, say so in one line and stop. A video is public.
- **Private.** Read the Private line of the ledger and Not in public in the profile. Nothing on them appears in a frame.
- **Plain spoken English**, short lines, no em dashes. Their words, from their voice profile (`memory/voice/voice-profile.md`) if it exists.
- **Nothing is posted from here.** The person uploads the video themselves.
- **Ask before installing anything** on their computer. Say what it is and why, in one line.

## Step 0: the story and the style

**The story.** Find it from what they gave: a ledger entry title, a draft, or pasted text. If they gave nothing, list the five strongest unused, non-private entries from `memory/story-ledger.md`, one line each, and ask which one. No ledger and nothing pasted: say "Run /story-miner first, or paste a post you already wrote," and stop.

**The style**, once. Read `memory/voice/brand.md`. If it does not exist, ask one question at a time and save the answers there:

1. "Three colors: a background, a text color, and one accent. Hex codes, or describe them and I will pick close ones." Show the three they end up with.
2. "One font for the big lines and one small font, or should I use clean defaults?" Defaults: a bold serif for the lines and a monospace for the small labels, from Google Fonts.
3. "The label for the top corner, usually your name."
4. "Your sign-off for the bottom: your name and one short title."
5. "The one link the last frame points to." It must be theirs: a LinkedIn profile, a site, a newsletter.

## Step 1: the script

Cut the story into **beats**. A beat is one screen: one short line, or the previous lines dimmed with a new line under them.

- **Eight to twelve beats, 20 to 25 seconds in all.**
- **Beat 1 is about the viewer, not the person.** "You spent hours on that application" beats "I want to share a story."
- **Seven words or fewer per line** where possible.
- **Keep earlier lines on screen, dimmed.** The newest line is bright. The stack shows the story growing.
- **The turn about one third in**: the surprise, the confession, the reversal.
- **The accent color on at most one phrase per beat.**
- **The link appears only on the last beat**, with one closing line. No claim the video did not earn.

Timing: 1.5 to 2 seconds for a short line, 2.5 to 3 for a dense beat or the turn, 3 or more for the last card.

Save the script to `memory/videos/YYYY-MM-DD-<slug>/script.md`: each beat, its lines, its seconds, and under the list, the source of every fact. Show it, then: "Read it out loud at scrolling speed. Anything you stumble on, we cut." Change it until they say it reads clean. **Render nothing before they approve the script.**

## Step 2: the frames

One HTML file per beat, in `memory/videos/YYYY-MM-DD-<slug>/`, named `beat-01.html`, `beat-02.html`, and so on:

- 1080 by 1350 pixels (4:5, fills the phone feed). Background color from `brand.md`, nothing moving.
- The corner label top left, the sign-off bottom left, both in the small font.
- The beat's lines centered, big font. Earlier lines in a muted version of the text color, the newest line full strength, the accent phrase in the accent color.
- The last beat: the closing line and the link, large enough to read on a phone.

Screenshot each page with Chrome, headless:

- macOS: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`
- Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe"`
- Linux: `google-chrome` or `chromium`

Command, from inside the video folder, once per beat:

```
"<chrome>" --headless=new --user-data-dir="<video folder>/.chrome-tmp" --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1350 --virtual-time-budget=3000 --screenshot=frame-01.png "file://<full path>/beat-01.html"
```

The separate `--user-data-dir` keeps this from touching the person's own open Chrome; delete `.chrome-tmp` when the frames are done. If Chrome is not installed, say so in one line and offer to stop there. The HTML files still open in any browser.

**Look at every frame before assembling.** Open them, or read them back. Check every word against the script. A typo in a frame is one re-render. A typo in a posted video is forever.

## Step 3: the video

Find ffmpeg: try `ffmpeg -version`. If it is missing, ask first, then use `python3 -m pip install --user imageio-ffmpeg` and get its path with `python3 -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"`. If neither works, stop and say so: the frames are finished and can also be posted as a carousel.

Write `frames.txt` with each frame and its seconds from the script, and the last frame listed once more at the end (ffmpeg needs it to hold the last card):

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
<ffmpeg> -y -f concat -safe 0 -i frames.txt -vf "fps=30,format=yuv420p" -c:v libx264 -movflags +faststart <slug>.mp4
```

Hard cuts, no fades: in a feed, fades read as slow and cuts read as rhythm. Check the length with `<ffmpeg> -i <slug>.mp4` and say it in seconds.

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
