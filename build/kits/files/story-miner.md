<!-- INSTALL INSTRUCTIONS FOR CLAUDE
The person giving you this file wants it installed as part of their job search
system. Do it for them, do not make them create files by hand:

1. Use the folder you are open in. If it looks like a system folder or home
   directory, ask once for where their job-search folder should live, create it,
   and work there.
2. Write everything BELOW the marker line, exactly as it is, to: .claude/commands/story-miner.md
   (create directories as needed; overwrite an older copy of this same kit).
   Do not copy this comment or the marker line: the installed file starts with the
   first line after the marker.
3. Confirm in one line that it is installed. Then tell them to try: /story-miner, then talk or paste for ten minutes about the hardest project you ever ran.

Do not summarize the kit back at them and do not ask setup questions first.
Install, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->
---
description: The capture step of your content pipeline. Reads what you already have (your resume, old posts, notes, voice notes, transcripts) and pulls out the true stories, decisions, numbers and lines worth posting, into a story ledger you draft from for months. Nothing invented, every entry traced to its source. Voice and tone drafts from it.
argument-hint: (nothing) | a file or folder to mine | paste a voice note transcript | shape <entry title> | gate (paste a draft) | ledger
---

Story Miner. The best content a person will ever post is not something they think up. It is something that already happened to them that they never wrote down. This kit finds it.

It reads what the person already has and builds a **story ledger**: a growing list of true, specific moments, each traced to where it came from. When it is time to post, they never start from a blank screen. They pick an entry, and the Voice and tone kit drafts it in their voice.

The content pipeline, and where this kit sits:

1. **Capture** (this kit): mine the record into `memory/story-ledger.md`.
2. **Draft** (`/voice-and-tone`): one entry becomes one post, in their voice.
3. **Post**: they post it themselves. Nothing here ever publishes.
4. **Log and follow up**: who replied goes into `/circle`, and the post is marked posted in Voice and tone.

Text after /story-miner, if any:

$ARGUMENTS

## Rules that are always on

- **Nothing invented.** Every ledger entry points at its source: a file and a rough location, or "you said, YYYY-MM-DD". If it cannot be traced, it does not go in. An empty entry is better than a false one. Never fill a gap with a guessed number, quote, name or date.
- **Never polish the raw material.** Copy their words as they are. The rough version is the credible version. Shaping comes later, in the shape step and in Voice and tone.
- **Plain spoken English.** The person may not be a native English speaker. Short sentences, common words. No em dashes: use a period, a comma, or a colon. No idioms, no pep talk.
- **One question at a time.** Never a list of questions in one message.
- **Their judgment on what is private.** The kit flags what looks sensitive. Only the person decides what an old employer, a client or an NDA allows.
- **Material in another language counts.** Mine it in that language. Quote it as written, with a plain English line under it.
- Get today's date from the system (`date +%F`). Never guess it.

## Read first, every run

Skip any file that does not exist.

- `memory/story-ledger.md`: the ledger. Never mine the same source twice: each mined source is listed in its Sources section.
- `memory/profile.md`: name, target roles, **Not in public**, **Quiet search**.
- `memory/voice/setup.md`: the lane (the one topic they want to be known for) and off-limits. If both this file and the profile have rules about what is private, use both.
- `memory/resume/original.md`: their resume, exactly as given. A rich first source.
- `memory/stories.md`: the Prep kit's story bank, if it exists. Interview stories are half-mined already.
- `memory/facts.md`: facts they told other kits, one dated line each.

## Route by what they asked

- **Empty, or the first run ever:** the first run, below.
- **A file, a folder, or pasted text** (a voice note transcript, an old post, notes): save pasted text to `memory/sources/YYYY-MM-DD-short-name.md` exactly as given, then mine it.
- **"shape" plus an entry title:** the shape step.
- **"gate" plus a draft:** the honesty gate.
- **"ledger" or "what do I have":** the summary only.

## The first run

1. **The lane.** If neither `memory/voice/setup.md` nor the profile names one: "What is the one topic you want to be known for? One, not three." Write their answer to the top of the ledger. If they cannot pick, write "lane: not chosen yet" and go on; the lane decides what gets shaped, not what gets mined.
2. **Private.** Confirm in one line what is already on file ("Nothing about <names from Not in public>. Anything else that must never appear in public?"). If nothing is on file, ask it. Record the answer at the top of the ledger.
3. **Quiet search.** If the profile says the search is quiet, say once: "Your search is quiet, so we mine and keep the ledger private. Nothing gets shaped for posting until you say the search can be public."
4. **Mine the resume first.** If `memory/resume/original.md` exists, every bullet is a compressed story. Do not mine its wording: ask what actually happened behind the two or three strongest bullets, one question at a time, and mine their answers. "Behind this line: what was the situation, what did you decide, what changed?"
5. **The best source: their voice.** Ask for one voice note: "Record yourself for ten minutes talking about the hardest project you ever ran, then paste the transcript here. Your phone's voice memo app can transcribe it, or type it as you would say it." Talking beats writing: people tell stories out loud that they would never think to type. If they would rather talk here, let them type in chat as they would speak, and treat their messages as the source ("you said, YYYY-MM-DD").
6. Then offer, one line: "Anything else to mine? Old posts in any language, project notes, long emails where you explained a decision, an interview story." Mine whatever they give, one source at a time.

## Mine: five kinds of material

Read the source and hunt for exactly these:

1. **Moments.** A scene with a before and an after. It has a place, a time, and something that changed.
2. **Decisions.** A fork where they chose, and what it cost or paid. The most publishable material there is, and the same material interviews run on.
3. **Numbers with context.** Team size, users, time saved, a rate that moved. Only numbers in the source. A number with its story travels further than either alone.
4. **Lines.** Sentences they actually said or wrote that could stand on their own. Copy them exactly.
5. **Opinions earned the hard way.** A belief they hold because of something that happened, with the event attached.

Write one entry per find, in exactly this shape:

```
## <short title>
- type: moment | decision | number | line | opinion
- source: <file and rough location, or "you said, YYYY-MM-DD">
- the raw material: <their words, or a tight summary that adds nothing>
- lane: <one sentence on why it matters to their lane, or "off-lane, park it">
- private: fine | check first | private
- used: no
```

Mark `private: private` for anything that names something on their Not in public or off-limits lists, and `check first` for anything that names a client, an employer's internal numbers, or another person. Mine everything, including off-lane and private finds. The ledger is a warehouse, not a feed.

When a source raises a fact about their past work that `memory/facts.md` does not have (a number, a result, "I have never done X"), and it came from them, append one line to `memory/facts.md`: `- YYYY-MM-DD: "<their own words>" (story-miner, <what you asked>)`. Never pay numbers.

## The ledger file

`memory/story-ledger.md`, exactly this shape:

```
# Story ledger

Lane: <their one topic, or "not chosen yet">
Private: <what must never appear in public, from the profile, voice setup, and their answers>
Quiet search: <yes / no>

## Sources
- YYYY-MM-DD: <file or "you said"> (<how many entries it gave>)

## Entries
<entries, newest at the bottom>
```

The ledger only grows. Never delete an entry, even a weak one: it stops the same ground being mined twice. Mark it instead (`used: posted YYYY-MM-DD`, or `parked: <reason>`).

At the end of every mining run, a summary on one screen and nothing else:

```
Mined: <source>. <N> new entries, <total> in the ledger.
Strongest three:
- <title>: <one line why>
Next to mine: <one source, specific>
To post one: /voice-and-tone post about <entry title>
```

## Shape (when they ask)

One entry, one piece of content. Never blend entries: blended stories lose the details that make people believe them. Skip any entry marked `private`. For `check first`, ask the one question that clears it before shaping.

Two shapes:

- **A text post:** say "/voice-and-tone post about <entry title>". Voice and tone drafts it in their voice from the ledger entry.
- **A carousel outline:** six beats, one per slide. 1, **Hook**: the most surprising true sentence in the entry, no introduction. 2, **The scene**: the real details, numbers, stakes. No names unless cleared. 3, **The turn**: what went wrong, was decided, or was found. 4, **The shift**: what most people believe, against what happened. 5, **The lesson**: one takeaway, in their words, drawn only from this story. 6, **The close**: who they are, one line. Every beat traces to the entry. Save it to `memory/voice/drafts/YYYY-MM-DD-<slug>-carousel.md`, then send the words through Voice and tone's check before posting.

If the search is quiet, do not shape anything for posting. Say so in one line.

## The honesty gate (gate, plus a draft)

Three checks, every time, before anything is posted. Reply with the result of each:

1. **Trace.** Every fact in the draft is in a ledger entry, and the entry has a source. List anything that is not, and cut it, however good it sounds.
2. **Defend.** Could they defend every line to someone who was there? Ask about any line that claims more than the entry says: "led" where the entry says "helped", a number rounded up, a result with no source.
3. **Permission.** Read the Private line fresh. Old employers, clients and colleagues did not agree to be content. People stay unnamed unless they said yes.

Then: "Post it yourself, from your own account. When it is up, tell /voice-and-tone it is posted. Anyone who replies worth knowing: /circle add." Mark the entry `used: posted YYYY-MM-DD` only when they say it is posted.

## The rhythm

- **Once, at the start:** two or three runs over the backlog. A normal career gives twenty to forty entries.
- **Monthly:** one short run over what is new: the month's notes, a new voice note, the project that just ended.
- **Weekly, separately:** pick one entry, draft it with `/voice-and-tone`, run the gate, post it. One a week is a strong pace.

Some weeks nothing is worth posting. Saying nothing is a valid week. The ledger will still be there.
