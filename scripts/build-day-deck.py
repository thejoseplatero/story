#!/usr/bin/env python3
"""Builds build/day/index.html: the full-day deck for the Build with Jose course.
It reuses the look of build/workshop/index.html (same CSS, same assets).
Run: python3 scripts/build-day-deck.py"""
import os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ws = open(os.path.join(ROOT, 'build/workshop/index.html'), encoding='utf-8').read()
css = ws[ws.index('<style>') + 7: ws.index('</style>')]
A = '../workshop/assets/'

EXTRA_CSS = '''
  /* ---- full-day additions ---- */
  .blk { position:absolute; top:3.2vh; left:6vw; z-index:7; font-family:"JetBrains Mono",monospace; font-weight:700;
         font-size:clamp(11px,.95vw,14px); letter-spacing:.16em; color:var(--dim); }
  .ink .blk { color:#8A8B85; } .hot .blk { color:var(--ink); }
  .blk b { color:var(--orange); } .hot .blk b { color:var(--paper); }
  .steps3 { display:flex; flex-direction:column; gap:2.2vh; max-width:62vw; }
  .steps3 > div { display:grid; grid-template-columns:5vw 1fr; align-items:baseline; gap:1vw; }
  .steps3 .n { font-family:"Literata",serif; font-weight:900; font-size:clamp(28px,3.2vw,56px); color:transparent; -webkit-text-stroke:1.5px var(--orange); }
  .steps3 .t { font-size:clamp(18px,1.9vw,32px); line-height:1.35; font-weight:600; }
  .steps3 .t small { display:block; font-weight:400; font-size:clamp(13px,1.15vw,19px); color:var(--dim); margin-top:.6vh; }
  .ink .steps3 .t small { color:#9C9D97; }
  .cmdl { font-family:"JetBrains Mono",monospace; font-weight:700; background:var(--ink); color:var(--paper); padding:.2vh .6vw; }
  .ink .cmdl { background:var(--paper); color:var(--ink); }
  .hot .cmdl { background:var(--ink); color:var(--paper); }
  .cards3 { display:grid; grid-template-columns:repeat(3,1fr); gap:1.8vw; }
  .cards4 { display:grid; grid-template-columns:repeat(4,1fr); gap:1.4vw; }
  .cards5 { display:grid; grid-template-columns:repeat(5,1fr); gap:1.1vw; }
  .ink .card { color:var(--ink); }
  .card .q { font-family:"Literata",serif; font-weight:700; font-size:clamp(15px,1.45vw,24px); line-height:1.3; margin-top:1vh; color:var(--ink); }
  .clock { font-family:"Literata",serif; font-weight:900; font-size:clamp(70px,13vw,240px); line-height:.9; color:transparent; -webkit-text-stroke:2px var(--ink); }
  .hot .clock { -webkit-text-stroke:2px var(--ink); }
  .ink .clock { -webkit-text-stroke:2px var(--orange); }
  .vs { display:grid; grid-template-columns:1fr 1fr; gap:2.4vw; max-width:84vw; }
  .vs > div { padding:3vh 2vw; border:3px solid var(--ink); }
  .vs .no { background:var(--paper); color:var(--dim); text-decoration:line-through; text-decoration-color:rgba(232,80,47,.8); }
  .vs .yes { background:#fff; box-shadow:10px 10px 0 var(--orange); }
  .vs .lbl { font-family:"JetBrains Mono",monospace; font-weight:700; font-size:clamp(11px,.95vw,14px); letter-spacing:.16em; color:var(--orange); text-decoration:none; display:block; margin-bottom:1.2vh; }
  .vs p { font-family:"Literata",serif; font-weight:700; font-size:clamp(20px,2.3vw,40px); line-height:1.2; }
  .folder { color:var(--ink); font-family:"JetBrains Mono",monospace; font-size:clamp(14px,1.45vw,23px); line-height:1.75; background:#fff; border:3px solid var(--ink);
            box-shadow:10px 10px 0 var(--ink); padding:2.4vh 2vw; white-space:pre; }
  .folder .c { color:var(--dim); } .folder .o { color:var(--orange); font-weight:700; }
  .sprint { background:#fff; border:3px solid var(--ink); box-shadow:8px 8px 0 var(--ink); padding:2.4vh 1.4vw; }
  .sprint .tm { font-family:"JetBrains Mono",monospace; font-weight:700; color:var(--orange); font-size:clamp(12px,1vw,15px); letter-spacing:.12em; }
  .sprint h3 { font-family:"Literata",serif; font-weight:900; font-size:clamp(20px,2vw,34px); margin:1vh 0; }
  .sprint p { font-size:clamp(13px,1.15vw,18px); line-height:1.5; color:#3A3B37; }
  .board { font-family:"JetBrains Mono",monospace; font-size:clamp(14px,1.35vw,21px); line-height:1.7; background:var(--term); color:var(--termtx);
           border:3px solid #000; border-radius:12px; box-shadow:12px 12px 0 rgba(0,0,0,.6); padding:2.6vh 2vw; max-width:72vw; }
  .board .o { color:var(--orange); }
  .slide.on .pop { animation:popin .5s cubic-bezier(.2,.7,.2,1) both; }
  .slide.on .pop:nth-child(2) { animation-delay:.12s } .slide.on .pop:nth-child(3) { animation-delay:.24s }
  .slide.on .pop:nth-child(4) { animation-delay:.36s } .slide.on .pop:nth-child(5) { animation-delay:.48s }
  .slide.on .pop:nth-child(6) { animation-delay:.60s }
  @keyframes popin { from { opacity:0; transform:translateY(2vh) rotate(0deg);} to { opacity:1; } }
  @media (prefers-reduced-motion: reduce) { .slide.on .pop { animation:none; } }
  #venn circle { transition:opacity .4s ease; }
  .hot .sysmap span { border-color:rgba(23,24,22,.35); color:rgba(23,24,22,.62); }
  .hot .sysmap span.here { background:var(--ink); border-color:var(--ink); color:#fff; }
  .paper .sysmap span { border-color:rgba(23,24,22,.25); color:rgba(23,24,22,.5); }
  .paper .sysmap span.here { background:var(--orange); border-color:var(--orange); color:#fff; }
  .tight b { font-size:clamp(16px,1.85vw,31px) !important; } .tight .num { font-size:clamp(22px,2.7vw,46px) !important; } .tight small { margin-top:.2vh !important; }
  /* speaker notes: press N */
  #notes { position:fixed; left:0; right:0; bottom:0; z-index:55; display:none; background:rgba(23,24,22,.96); color:#E9EAE5;
           font-size:clamp(13px,1.1vw,17px); line-height:1.55; padding:2vh 3vw 3vh; border-top:4px solid var(--orange); max-height:42vh; overflow:auto; }
  #notes.on { display:block; }
  #notes b { color:var(--orange); }
  #notes .h { font-family:"JetBrains Mono",monospace; font-size:12px; letter-spacing:.16em; color:#8A8B85; margin-bottom:.8vh; }
  #help { transition:opacity .4s ease; position:fixed; bottom:3vh; left:3vw; z-index:40; font-family:"JetBrains Mono",monospace; font-size:11px; letter-spacing:.12em; color:#8a8b85; mix-blend-mode:difference; }
  @media (max-width:860px) {
    .blk { position:static !important; display:block; margin-bottom:12px; }
    .steps3 > div { grid-template-columns:1fr !important; }
    .cards3, .cards4, .cards5, .vs { grid-template-columns:1fr !important; gap:16px !important; }
    .clock { font-size:72px !important; }
    .folder, .board { white-space:pre-wrap; font-size:12.5px !important; max-width:100% !important; }
    #help, #notes { display:none !important; }
  }
'''

S = []  # slides


def slide(kind, body, notes='', extra=''):
    S.append((kind, body, notes, extra))


def blk(t, name):
    return f'<div class="blk"><b>{t}</b> &nbsp;·&nbsp; {name}</div>'


SYS = ['AIM', 'GET FOUND', 'GET ANSWERED', 'CONNECT', 'INTERVIEWS', 'LAUNCH']


def sysmap(here):
    return '<div class="sysmap">' + ''.join(f'<span class="{"here" if s == here else ""}">{s}</span>' for s in SYS) + '</div>'


def term(key, w='76vw'):
    return (f'<div class="term-w" style="width:{w}"><div class="term-bar"><b style="background:#FF5F57"></b>'
            f'<b style="background:#FEBC2E"></b><b style="background:#28C840"></b></div>'
            f'<div class="term-body" data-type="{key}"></div></div>')


def divider(time, name, line, sub, here, notes):
    slide('hot', f'''
  <div class="ghost" style="right:-3vw; bottom:-12vh">{time.split(':')[0]}</div>
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center">
    <div class="kick">{time} · {name}</div>
    <h1 class="h-big" style="margin-top:2vh; max-width:82vw">{line}</h1>
    <p class="sub" style="margin-top:3.5vh; margin-bottom:9vh; font-size:clamp(17px,1.8vw,29px); max-width:60vw">{sub}</p>
  </div>
  {sysmap(here)}''', notes)


# ------------------------------------------------------------------ DOORS
slide('ink', f'''{blk('10:00', 'Doors and install')}
  <div class="pad" style="display:grid; grid-template-columns:1.3fr 1fr; gap:4vw; align-items:center">
    <div>
      <div class="kick">10:00 to 10:15 · get set up</div>
      <h1 class="h-mid" style="margin:1.5vh 0 4vh">One folder. <span class="o">One download.</span></h1>
      <div class="steps3">
        <div class="pop"><span class="n">1</span><div class="t">Open Claude Code in a folder called <span class="cmdl">my-job-search</span><small>Desktop app: Code tab, then Open folder. Terminal: the steps are on the page.</small></div></div>
        <div class="pop"><span class="n">2</span><div class="t">Download <span class="cmdl">job-os.md</span> and move it into that folder<small>Your resume goes in the same folder.</small></div></div>
        <div class="pop"><span class="n">3</span><div class="t">Type <span class="cmdl">install job-os.md</span><small>Allow the one command. Then type / and you should see setup, aim, today.</small></div></div>
      </div>
    </div>
    <div>
      <a class="meta" href="https://joseplatero.com/build/start/" target="_blank" rel="noopener" style="display:block; color:var(--orange); font-weight:700; font-size:clamp(20px,2.4vw,40px); text-decoration:none; line-height:1.2">joseplatero.com<br>/build/start</a>
      <div class="card" style="margin-top:4vh; transform:rotate(1.2deg)">
        <div class="n">WIFI</div>
        <h3 style="font-size:clamp(18px,1.7vw,28px)">Name and password on the board</h3>
        <p>Claude Code needs the internet. So do Aim, Scout, Pitch and Prep.</p>
      </div>
    </div>
  </div>
  <div class="stick" style="right:6vw; top:6vh; transform:rotate(2deg)">STUCK? HAND UP. WE COME TO YOU.</div>
  <a href="https://joseplatero.com/build/day/paper/" target="_blank" rel="noopener" class="stick paperbg" style="right:6vw; bottom:5vh; transform:rotate(-1.5deg); text-decoration:none">SETUP NOT WORKING YET? JOSEPLATERO.COM/BUILD/DAY/PAPER</a>''',
      'Leave this up while people arrive. Two signs at the door: <b>Claude Code working</b> left, <b>not sure / broken</b> right. Helper takes the right side through Step 1. <b>Everyone installs job-os.md by 10:15.</b> Still broken at 10:12: paper and pair table. At 10:13 stop helping and get ready for the welcome at 10:15.')

# ------------------------------------------------------------------ WELCOME
slide('paper', f'''
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center">
    <div class="kick">Build with Jose · the full day · Toronto</div>
    <h1 class="h-big" style="margin-top:2.4vh">Your experience is not<br>worth less here.<br><span class="o">It is just untranslated.</span></h1>
    <p class="sub" style="margin-top:3.5vh; font-size:clamp(18px,1.9vw,30px)">Today we build the translation layer. You leave with it running.</p>
  </div>
  <div class="stick" style="right:7vw; top:9vh; transform:rotate(2deg)">DEC 12 · 10:00 TO 4:00</div>''',
      'Start at 10:15 even if a few are still installing. This is the thesis of the whole day. Say it, then pause.')

slide('ink', f'''{blk('10:15', 'Welcome')}
  <div class="ghost" style="right:-4vw; top:-8vh">?</div>
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center">
    <div class="kick">Show of hands</div>
    <h1 class="h-big" style="margin-top:2vh; max-width:70vw">How many applications <span class="o">since January?</span></h1>
    <div class="meta" style="margin-top:5vh; font-size:clamp(18px,2.4vw,40px); letter-spacing:.06em; font-weight:700">
      TEN &nbsp;→&nbsp; FIFTY &nbsp;→&nbsp; A HUNDRED &nbsp;→&nbsp; <span style="color:var(--orange)">STOPPED COUNTING</span>
    </div>
    <p class="sub dimtx" style="margin-top:3vh">Keep your hand up if you heard back from fewer than one in ten.</p>
  </div>''',
      'Hands are optional: say so. Name the pain plainly, as what you see in the people you meet, not as everyone\'s story. Then: <b>nothing is wrong with you.</b>')

slide('paper', f'''{blk('10:15', 'Welcome')}
  <div class="pad" style="display:grid; grid-template-columns:1.1fr 1fr; gap:3vw; align-items:center">
    <div>
      <div class="kick">Who is talking</div>
      <h1 class="h-mid" style="margin:1.5vh 0 3vh">I'm the person who <span class="o">never wrote back.</span></h1>
      <div class="facts" style="max-width:none">
        <div><span>SEAT</span><div style="font-size:clamp(18px,1.8vw,28px)"><b>The hiring side. I have hired hundreds.</b></div></div>
        <div><span>TEACH</span><div style="font-size:clamp(18px,1.8vw,28px)"><b>AI, at BrainStation and on stages.</b></div></div>
        <div><span>BUILD</span><div style="font-size:clamp(18px,1.8vw,28px)"><b>Every kit you use today, I use first.</b></div></div>
      </div>
    </div>
    <div style="position:relative; height:74vh">
      <div class="shotw" style="position:absolute; top:0; right:0; width:88%; height:46%; transform:rotate(1.5deg)"><img src="{A}workshop-whiteboard.jpg" alt="Running a working session"></div>
      <div class="shotw" style="position:absolute; bottom:0; left:0; width:82%; height:44%; transform:rotate(-2deg)"><img src="{A}panel-mic.jpg" alt="Speaking on a panel"></div>
      <div class="stick" style="top:42%; left:4%; transform:rotate(-3deg)">THE DAY JOB IS HIRING</div>
    </div>
  </div>''', 'Thirty seconds. The credibility is the hiring side, not the title.')

slide('paper', f'''{blk('10:15', 'Welcome')}
  <div class="pad">
    <div class="kick">The shape of the day</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">Five builds. <span class="o">Every time: teach, build, share.</span></h1>
    <div class="cards5">
      <div class="card pop" style="transform:rotate(-1deg)"><div class="n">10:23</div><h3>Aim</h3><p>Who to go after, and why you.</p></div>
      <div class="card pop" style="transform:rotate(.8deg)"><div class="n">11:00</div><h3>Get Found</h3><p>A voice and a profile that sound like you.</p></div>
      <div class="card pop" style="transform:rotate(-.6deg)"><div class="n">1:00</div><h3>Get Answered</h3><p>Your resume, translated. Never inflated.</p></div>
      <div class="card pop" style="transform:rotate(1deg)"><div class="n">2:00</div><h3>Connect</h3><p>People who know you before you need them.</p></div>
      <div class="card pop" style="transform:rotate(-.8deg)"><div class="n">2:50</div><h3>Interviews</h3><p>Read the room before the room.</p></div>
    </div>
    <p class="sub" style="margin-top:5vh; font-size:clamp(18px,1.9vw,30px)"><b>3:40 Launch.</b> It never moves. You leave with it running.</p>
  </div>''',
      'Name the five out loud, in order, one line each. Then the shape: <b>teach, build, share. Every single time.</b> Lunch at 12:15.')

slide('ink', f'''{blk('10:15', 'Welcome')}
  <div class="pad">
    <div class="kick">The rules of the room</div>
    <h1 class="h-mid" style="margin:1.5vh 0 3vh">Five things, <span class="o">said once.</span></h1>
    <div class="bigl">
      <div class="pop"><span class="num">01</span><div><b>Stuck for five minutes? Hand up.</b><small>Being stuck quietly is the only way to waste today.</small></div></div>
      <div class="pop"><span class="num">02</span><div><b>Done today means started.</b><small>Every kit picks up where you left off. Nobody is behind.</small></div></div>
      <div class="pop"><span class="num">03</span><div><b>Today builds the system. The job comes from running it.</b><small>I will always be honest about that.</small></div></div>
      <div class="pop"><span class="num">04</span><div><b>Visas and immigration are not my area.</b><small>Ask a licensed professional. I will not pretend.</small></div></div>
      <div class="pop"><span class="num">05</span><div><b>Sonnet, and <span class="mono">/clear</span> every block.</b><small>Type <span class="mono">/model sonnet</span> now: it makes your plan last. Your work is saved in your folder, not the chat. Lost? <span class="mono">/guide</span>. Hit a limit? Pair up.</small></div></div>
    </div>
  </div>''', 'Read them, do not explain them. The honesty line early means nobody feels sold to. Have everyone type /model sonnet right now (desktop: model picker by the prompt box); on the $20 plan the default is Opus, which burns the limit faster. /clear at each block keeps Claude fast and saves their usage; /guide answers what do I type; the kits read everything from the folder. Answers can be short, dictated, or in their first language.')

slide('paper', f'''{blk('10:15', 'Welcome')}
  <div class="pad">
    <div class="kick">What today is, honestly</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">Finished today. Started today. <span class="o">Yours to run after.</span></h1>
    <div class="cards3">
      <div class="card pop" style="box-shadow:10px 10px 0 var(--orange)"><div class="n">FINISHED TODAY</div><p class="q">Your profile. Your target list. Your resume, audited. A headline. Your first prep sheet. Your week on real dates.</p></div>
      <div class="card pop"><div class="n">STARTED TODAY</div><p class="q">Your resume rewrite. Your story ledger. Your warm circle. The kits pick up where you stop.</p></div>
      <div class="card pop"><div class="n">AFTER TODAY</div><p class="q">Tailoring for each posting. The pitch page. Your voice profile and posts. The offer. All installed, all yours.</p></div>
    </div>
    <p class="sub" style="margin-top:4.5vh">Your files stay on <b>your</b> laptop, in plain text. Your pay numbers stay private. Nothing is ever sent for you. <b>I ask before any photo.</b></p>
  </div>''', 'This is the slide that keeps the promise honest. Say what is finished, what is started, and what is homework. Then the data line, and ask the room about photos; respect any no. Showing hands and typing a salary floor are both optional: say so.')

slide('ink', f'''{blk('10:15', 'Welcome')}
  <div class="pad" style="display:grid; grid-template-columns:1fr 1.1fr; gap:4vw; align-items:center">
    <div>
      <div class="kick">What you installed at the door</div>
      <h1 class="h-mid" style="margin:1.5vh 0 3vh">One folder is your <span class="o">second brain.</span></h1>
      <p class="sub" style="max-width:40ch">Seventeen kits live in it. Everything they learn about you goes in <span class="cmdl">memory/</span>, so you never answer the same question twice.</p>
      <p class="sub dimtx" style="margin-top:2.4vh; max-width:40ch">Open a different folder and the kits know nothing about you. Always the same folder.</p>
    </div>
    <div class="folder">my-job-search/
<span class="c">├─</span> <span class="o">.claude/</span>        <span class="c">the 17 kits</span>
<span class="c">├─</span> resume.pdf
<span class="c">└─</span> <span class="o">memory/</span>
   <span class="c">├─</span> profile.md     <span class="c">who you are</span>
   <span class="c">├─</span> target-list.md <span class="c">who to go after</span>
   <span class="c">├─</span> resume/        <span class="c">every version</span>
   <span class="c">├─</span> story-ledger.md <span class="c">your true stories</span>
   <span class="c">├─</span> facts.md       <span class="c">things you told it</span>
   <span class="c">├─</span> warm-circle.md <span class="c">people</span>
   <span class="c">├─</span> voice/         <span class="c">how you write</span>
   <span class="c">└─</span> prep/          <span class="c">interviews</span></div>
  </div>''', 'Nobody installs a second brain. This folder is it. The kits fill it.')

# ------------------------------------------------------------------ AIM
divider('10:23', 'Aim', 'Aim is about <span class="o">fit,</span><br>never eligibility.',
        'Eligibility: are you allowed to take the job. Fit: are the job and you right for each other. Only fit is in this room.',
        'AIM', 'Five minutes of teaching, three slides. One idea. The next slide has the circles.')

slide('paper', f'''{blk('10:24', 'Aim · teach')}
  <div class="pad" style="display:grid; grid-template-columns:1fr 1.05fr; gap:3vw; align-items:center">
    <div>
      <div class="kick">The target list</div>
      <h1 class="h-mid" style="margin:1.5vh 0 3vh">Where three things <span class="o">cross.</span></h1>
      <p class="sub" style="max-width:40ch">A list of "any PM role in Canada" is not a target list. It is a wish.</p>
      <p class="sub" style="max-width:40ch; margin-top:2vh"><b>Most people aim at job titles. Aim at companies with a problem you have already solved.</b></p>
    </div>
    <svg id="venn" viewBox="-60 -20 640 520" style="width:100%; max-height:76vh" aria-label="Expertise, interests and market overlap">
      <circle cx="190" cy="180" r="140" fill="rgba(232,80,47,.14)" stroke="#E8502F" stroke-width="3"/>
      <circle cx="330" cy="180" r="140" fill="rgba(23,24,22,.08)" stroke="#171816" stroke-width="3"/>
      <circle cx="260" cy="300" r="140" fill="rgba(232,80,47,.10)" stroke="#E8502F" stroke-width="3" stroke-dasharray="8 6"/>
      <text x="90" y="8" font-family="JetBrains Mono" font-weight="700" font-size="19" text-anchor="middle">EXPERTISE</text>
      <text x="90" y="30" font-family="Hanken Grotesk" font-size="15" text-anchor="middle" fill="#55564F">what you have done</text>
      <text x="430" y="8" font-family="JetBrains Mono" font-weight="700" font-size="19" text-anchor="middle">INTERESTS</text>
      <text x="430" y="30" font-family="Hanken Grotesk" font-size="15" text-anchor="middle" fill="#55564F">month nine, still care</text>
      <text x="260" y="462" font-family="JetBrains Mono" font-weight="700" font-size="19" text-anchor="middle">MARKET</text>
      <text x="260" y="482" font-family="Hanken Grotesk" font-size="15" text-anchor="middle" fill="#55564F">who is hiring, here, now</text>
      <circle cx="260" cy="222" r="34" fill="#E8502F"/>
      <text x="260" y="218" font-family="JetBrains Mono" font-weight="700" font-size="12" fill="#fff" text-anchor="middle">YOUR</text>
      <text x="260" y="234" font-family="JetBrains Mono" font-weight="700" font-size="12" fill="#fff" text-anchor="middle">LIST</text>
    </svg>
  </div>
  {sysmap('AIM')}''', '<b>Expertise:</b> what you have actually done, not your title. <b>Interests:</b> what you will still care about in month nine of a hard job. <b>Market:</b> who is actually hiring for this, here, now.')

slide('ink', f'''{blk('10:27', 'Aim · proof')}
  <div class="pad">
    <div class="kick">Nobody starts from a blank screen</div>
    <h1 class="h-mid" style="margin-top:1.5vh; max-width:58vw">Where a target list <span class="o">ends up.</span></h1>
  </div>
  <a href="https://joseplatero.com/affirm/" target="_blank" rel="noopener" class="shotw" style="position:absolute; left:5vw; bottom:10vh; width:31vw; height:44vh; transform:rotate(-2.5deg); z-index:2; display:block"><img src="{A}pitch-affirm.png" alt="Affirm pitch page"></a>
  <a href="https://joseplatero.com/thomsonreuters/" target="_blank" rel="noopener" class="shotw" style="position:absolute; left:35vw; bottom:14vh; width:31vw; height:44vh; transform:rotate(.8deg); z-index:3; display:block"><img src="{A}pitch-thomsonreuters.png" alt="Thomson Reuters pitch page"></a>
  <a href="https://joseplatero.com/pointclickcare/" target="_blank" rel="noopener" class="shotw" style="position:absolute; right:4vw; bottom:9vh; width:31vw; height:44vh; transform:rotate(2.4deg); z-index:4; display:block"><img src="{A}pitch-pointclickcare.png" alt="PointClickCare pitch page"></a>
  <p style="position:absolute; right:5vw; top:12vh; max-width:26vw; font-family:Literata,serif; font-weight:700; font-size:clamp(17px,1.8vw,30px); line-height:1.25; text-align:right">One company. One role.<br>One page. Afternoon overflow.</p>
  {sysmap('AIM')}''', 'One minute. The point is not the pages. It is that the kit already exists. Click one if the wifi is good.')

slide('ink', f'''{blk('10:28', 'Aim · build · 32 min')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center; align-items:center">
    {term('setup')}
    <p class="sub" style="margin-top:3vh; font-size:clamp(18px,1.9vw,30px)"><span class="mono hl">/setup resume.pdf</span> &nbsp;then&nbsp; <span class="mono hl">/aim</span> &nbsp;then <b>cut the list</b></p>
  </div>
  <div class="stick" style="right:5vw; top:6vh; transform:rotate(2.5deg)">BUILD · YOUR TARGET LIST</div>
  {sysmap('AIM')}''',
      '"The kit already knows the format. You bring the truth about yourself." Setup asks once, then Aim researches who is hiring with links. <b>10:38:</b> "Everyone in /setup or past it? Hands up if not." <b>10:50:</b> "Aim researching? Good. When it shows the list, cut, do not add." By the kits\' own numbers this takes about 30 minutes: setup ten to fifteen, aim about twenty. Anyone not done at 11:00 lets Aim finish while you teach; the share is the first three minutes of the next block.')

slide('paper', f'''{blk('11:00', 'Aim · share · 3 min')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center">
    <div class="kick">Read one company and one line</div>
    <h1 class="h-mid" style="margin:1.5vh 0 5vh">The line is <span class="o">the whole lesson.</span></h1>
    <div class="vs">
      <div class="no"><span class="lbl">NOT THIS</span><p>"They are a great company."</p></div>
      <div class="yes"><span class="lbl">THIS</span><p>"They are rebuilding onboarding, and I have rebuilt onboarding twice."</p></div>
    </div>
    <p class="sub" style="margin-top:5vh"><b>Done:</b> 5 to 10 companies in <span class="cmdl">memory/target-list.md</span>, each with one line of why. &nbsp;<b>Tonight:</b> say <span class="cmdl">scout</span> tomorrow morning.</p>
  </div>
  {sysmap('AIM')}''', 'Three minutes at 11:00, at tables: one company, one line. One volunteer to the room. React to the one-line reason, not the company name. Never cut a share to make room for a kit: the room is why they came.')

# ------------------------------------------------------------------ GET FOUND
divider('11:03', 'Get Found', 'Write about the work.<br><span class="o">Not about yourself.</span>',
        'A practitioner\'s notebook: what you tried, what you decided, what you learned. It is easier than claiming to be an expert, and it works better.',
        'GET FOUND', 'Seven minutes of teaching. Say it as a practitioner writing about the work, not a beginner on a journey: many in the room have ten years behind them.')

slide('ink', f'''{blk('11:04', 'Get Found · the pipeline')}
  <div class="pad">
    <div class="kick">You do not think up posts. You notice what already happened.</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">The content pipeline. <span class="o">Four steps, every week.</span></h1>
    <div class="cards4">
      <div class="card pop" style="transform:rotate(-1deg); background:var(--orange); color:#fff"><div class="n" style="color:#fff">01 · CAPTURE</div><h3 class="mono" style="font-size:clamp(18px,1.7vw,28px)">/story-miner</h3><p style="color:#fff">Your record, mined into a ledger of true stories. Each one traced to where it came from.</p></div>
      <div class="card pop" style="transform:rotate(.8deg)"><div class="n">02 · DRAFT</div><h3 class="mono" style="font-size:clamp(18px,1.7vw,28px)">/voice-and-tone</h3><p>One story, one post, in how you actually write. Then the honesty gate.</p></div>
      <div class="card pop" style="transform:rotate(-.6deg)"><div class="n">03 · POST</div><h3>You</h3><p>From your own account, by your own hand. Nothing posts for you.</p></div>
      <div class="card pop" style="transform:rotate(1deg)"><div class="n">04 · FOLLOW UP</div><h3 class="mono" style="font-size:clamp(18px,1.7vw,28px)">/circle add</h3><p>Whoever replied worth knowing goes in your circle. That is where the job comes from.</p></div>
    </div>
    <p class="sub" style="margin-top:4.5vh">I made 124 posts this way from my own record. <b>One or two a week is a strong pace.</b></p>
  </div>
  {sysmap('GET FOUND')}''', 'This is the spine of the block. Capture, draft, post, follow up. Say: the best content you will ever post already happened to you; you just never wrote it down.')

slide('paper', f'''{blk('11:06', 'Get Found · teach')}
  <div class="pad">
    <div class="kick">Three choices</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">One audience. One lane. <span class="o">Comments first.</span></h1>
    <div class="cards3">
      <div class="card pop" style="transform:rotate(-1deg)"><div class="n">01 · AUDIENCE</div><h3>Your target list</h3><p>"Product design leaders at Series B Canadian startups" is an audience. "People in tech" is not.</p></div>
      <div class="card pop" style="transform:rotate(.8deg)"><div class="n">02 · LANE</div><h3>Their problems</h3><p>Post about the problems of the role you want. Not everything you find interesting.</p></div>
      <div class="card pop" style="transform:rotate(-.6deg); background:var(--orange); color:#fff"><div class="n" style="color:#fff">03 · COMMENT FIRST</div><h3>Go where they read</h3><p style="color:#fff">Your post starts with nobody. A comment puts your name under a post the right people already read. Fifteen words or more, something real, early.</p></div>
    </div>
    <p class="sub dimtx" style="margin-top:4.5vh">Blog posts quote multipliers for comments. LinkedIn does not publish them. The behaviour works on the humans reading.</p>
  </div>
  {sysmap('GET FOUND')}''', 'Say the honest caveat once and refuse to quote a multiplier. Write comments yourself, by hand: an AI-written comment is easy to spot. The kit can check one, not write it for you. Then: <b>save everything</b>, every mention and screenshot of your work.')

slide('paper', f'''{blk('11:10', 'Get Found · build · 30 min')}
  <div class="pad">
    <div class="kick">Two sprints · I call the time</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">Capture your stories. <span class="o">Then the headline.</span></h1>
    <div class="cards3">
      <div class="sprint pop" style="box-shadow:8px 8px 0 var(--orange)"><div class="tm">11:10 · 18 MIN</div><h3>Your stories</h3><p>Type <span class="cmdl">/story-miner</span>. Answer its questions, then tell it about the hardest project you ever ran. Type the way you talk. Five minutes of it is enough today.</p></div>
      <div class="sprint pop"><div class="tm">11:28 · 12 MIN</div><h3>Your headline</h3><p>Role + specialty + top win + a number you can defend. The prompt is on the next slide. You edit it by hand. If it does not sound like you, it is wrong.</p></div>
      <div class="sprint pop" style="border-style:dashed; box-shadow:none"><div class="tm">TONIGHT</div><h3>Your voice</h3><p><span class="cmdl">/voice-and-tone</span> needs five things you wrote yourself, about 1,000 words. Then <span class="cmdl">/brand</span> makes your posts look like you. Both at home.</p></div>
    </div>
  </div>
  {sysmap('GET FOUND')}''', 'Call the time at <b>11:28</b>: "Stories saved? Move to the headline even if the ledger is short." Voice and tone is a two-minute demo here, not a build: its first run needs their own writing samples and that does not fit the room. Nobody has timed story-miner with a real student: if it runs long, let it, and the headline becomes homework.')

slide('ink', f'''{blk('11:28', 'Get Found · the headline prompt')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center">
    <div class="kick">There is no headline kit. Type this.</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">Role, specialty, win, <span class="o">a number you can defend.</span></h1>
    <div class="board">Read <span class="o">memory/target-list.md</span>, my resume, <span class="o">memory/facts.md</span>
and my story ledger. Write three LinkedIn headlines using:
target role + specialization + top win + a number I can defend.
Use only facts from those files. No number I did not give you.
Save the one I pick to <span class="o">memory/voice/headline.md</span>.</div>
  </div>
  {sysmap('GET FOUND')}''', 'Leave this up for the whole sprint. Then share: read the headline out loud, the table says "clear" or "still fuzzy". Two room volunteers; edit one live. That 90 seconds is the best of the block.')

slide('ink', f'''{blk('11:45', 'Get Found · overflow')}
  <div class="pad" style="display:grid; grid-template-columns:1.15fr 1fr; gap:4vw; align-items:center">
    <div>
      <div class="kick">Your first post, from your own ledger</div>
      <h1 class="h-mid" style="margin:1.5vh 0 3.5vh">One story. <span class="o">One post. Then the gate.</span></h1>
      <div class="steps3" style="max-width:none">
        <div class="pop"><span class="n">1</span><div class="t">Start <span class="cmdl">/voice-and-tone</span> if you brought writing<small>Then: post about one ledger entry, in your voice.</small></div></div>
        <div class="pop"><span class="n">2</span><div class="t"><span class="cmdl">/story-miner gate</span> on the draft<small>Every fact traced. Every line defensible. Nobody named who did not say yes.</small></div></div>
        <div class="pop"><span class="n">3</span><div class="t">Make it yours: <span class="cmdl">/brand</span><small>Your colors, fonts, name and link, and which days you post. Five minutes, with a live preview.</small></div></div>
      </div>
    </div>
    <div style="text-align:center">
      <video src="assets/never-wrote-back-teaser.mp4" autoplay muted loop playsinline style="width:min(26vw,44vh*0.8); border:3px solid var(--paper); box-shadow:12px 12px 0 rgba(0,0,0,.6)"></video>
      <p class="meta" style="margin-top:2vh; color:var(--orange); font-weight:700">ADVANCED · <span class="mono">/teaser-video</span></p>
      <p class="meta dimtx" style="margin-top:.6vh">One story as a video, or a carousel PDF, in your brand.</p>
    </div>
  </div>
  {sysmap('GET FOUND')}''', 'Whatever is unfinished at 12:15 becomes homework, said as such. The video is a demo, not a build: it needs Chrome and ffmpeg on their laptop and one or two a month is enough. Show it, say it came from one ledger entry, move on. Last two minutes before lunch: logistics, and look at one target-list person on LinkedIn.')

slide('hot', f'''{blk('12:15', 'Lunch')}
  <div class="pad" style="display:grid; grid-template-columns:1fr 1.2fr; gap:4vw; align-items:center">
    <div class="clock">12:15</div>
    <div>
      <div class="kick">Lunch, together · 45 minutes</div>
      <h1 class="h-mid" style="margin:1.5vh 0 3vh">One thing over lunch.</h1>
      <p class="sub" style="font-size:clamp(18px,2vw,32px)">Look at the LinkedIn profile of <b>one person from your target list.</b></p>
      <p class="sub" style="margin-top:3vh"><b>Back at 1:00 sharp.</b> We start on time, standing or sitting.</p>
    </div>
  </div>''', 'Eat for 15 minutes. Helper runs the fix-it table. Walk two tables at 12:45 to hear what is landing.')

# ------------------------------------------------------------------ GET ANSWERED
divider('1:00', 'Get Answered', 'Your resume is not weak.<br><span class="o">It is untranslated.</span>',
        'A translated resume gets you read. It does not get you hired. This block removes the reason you were being skipped.',
        'GET ANSWERED', 'Ten minutes of teaching. Ask a table at lunch for a volunteer bullet, so nobody is put on the spot.')

slide('paper', f'''{blk('1:02', 'Get Answered · teach')}
  <div class="pad">
    <div class="kick">What hiring teams here read for</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">Not duties. <span class="o">What changed because you were there.</span></h1>
    <div class="cards3">
      <div class="card pop"><div class="n">SITUATION</div><h3>What was the problem?</h3><p>Scale it: how many people, how much money, which market.</p></div>
      <div class="card pop" style="box-shadow:10px 10px 0 var(--orange)"><div class="n">DECISION</div><h3>What did you decide?</h3><p>The thing someone else would have decided differently.</p></div>
      <div class="card pop"><div class="n">CHANGE</div><h3>What moved?</h3><p>Numbers only where they are real. A vague true line beats a precise invented one.</p></div>
    </div>
    <p class="sub" style="margin-top:4.5vh"><b>Titles do not travel.</b> Describe the work, then name the closest local title.</p>
  </div>
  {sysmap('GET ANSWERED')}''', 'Then press <b>T</b> for the ten-second timer: that is how long a resume gets. Then rewrite the volunteer\'s ONE bullet live. Just one.')

slide('ink', f'''{blk('1:06', 'Get Answered · the ten seconds')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center">
    <div class="kick">Press T</div>
    <h1 class="h-big" style="margin-top:2vh">Ten seconds.<br><span class="o">That is the first read.</span></h1>
    <p class="sub dimtx" style="margin-top:4vh">Name, title, the first lines. Then a decision.</p>
  </div>
  {sysmap('GET ANSWERED')}''', 'Press T. Let the ten seconds run in silence. SKIP stamps at the end. Escape closes it.')

slide('ink', f'''{blk('1:10', 'Get Answered · build · 20 min')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center; align-items:center">
    {term('audit')}
    <div style="display:flex; gap:1.4vw; align-items:center; margin-top:2.6vh">
      <div style="background:var(--paper); color:var(--ink); border:3px solid var(--paper); padding:1.4vh 1.4vw; transform:rotate(-.8deg)">
        <div class="mono" style="font-weight:700; font-size:clamp(14px,1.4vw,22px)">/audit</div>
        <div style="font-size:clamp(12px,1.05vw,16px); color:#55564F">1:10 · about 5 minutes · the honest read</div>
      </div>
      <span class="mono" style="color:var(--orange); font-weight:700; font-size:clamp(22px,2.4vw,40px)">&rarr;</span>
      <div style="background:var(--orange); color:#fff; border:3px solid var(--orange); padding:1.4vh 1.4vw; transform:rotate(.8deg)">
        <div class="mono" style="font-weight:700; font-size:clamp(14px,1.4vw,22px)">/rewrite</div>
        <div style="font-size:clamp(12px,1.05vw,16px); color:#FFE1D7">1:16 · 20 to 40 minutes · keeps going after the share</div>
      </div>
    </div>
  </div>
  <div class="stick" style="right:5vw; top:6vh; transform:rotate(-2deg)">FIX THE LINES THAT GET READ FIRST</div>
  {sysmap('GET ANSWERED')}''', '"We are fixing the lines that get read first, not the whole page." /audit saves your resume exactly once; when it offers to "dig the way an interviewer would", say no today. /rewrite interviews you one question at a time and saves every answer as you go; it will not finish in the core and that is expected. <b>1:22:</b> "Type write it now. It writes from what you have answered, and you can keep answering after." That puts real lines on screen for the share. <b>1:26:</b> "Every rewritten line should say what changed. A line that only says a duty is not done."')

slide('hot', f'''{blk('1:20', 'Get Answered · the rule')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center">
    <div class="kick">Said twice, because it matters</div>
    <h1 class="h-big" style="margin-top:2vh">Delete any line<br>you cannot defend<br><span class="o">in an interview.</span></h1>
    <p class="sub" style="margin-top:4vh; font-size:clamp(18px,2vw,32px)">The kit is fast. Honesty is your job.</p>
  </div>
  {sysmap('GET ANSWERED')}''', 'Never cut this instruction. Sending an inflated resume into an interview is worse than sending nothing. Share: read your best line, the table asks "so what changed?"')

slide('paper', f'''{blk('1:36', 'Get Answered · overflow')}
  <div class="pad">
    <div class="kick">Done with the rewrite? Aim it at one real job.</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">One posting. <span class="o">One version. One page.</span></h1>
    <div class="cards3">
      <div class="card pop"><div class="n">FIRST</div><h3>Finish /rewrite</h3><p>It makes the PDF itself at the end.</p></div>
      <div class="card pop" style="box-shadow:10px 10px 0 var(--orange)"><div class="n">THEN</div><h3><span class="mono" style="font-size:.8em">/tailor</span> + a link</h3><p>The single job you most want from this morning's list. Shaped for it. No new facts.</p></div>
      <div class="card pop"><div class="n">IF THERE IS TIME</div><h3><span class="mono" style="font-size:.8em">/pitch</span></h3><p>The page for that company. It stays on your laptop until you choose to share it. Best in a direct note to one person. You are starting it, not finishing it.</p></div>
    </div>
  </div>
  {sysmap('GET ANSWERED')}''', 'This is the slowest hour of the day: stand people up for 90 seconds at 1:30, before the share. A pitch page suits a direct note to a person at a tech company; at a bank or in the public sector, the tailored resume alone is the safer move.')

# ------------------------------------------------------------------ CONNECT
divider('2:00', 'Connect', 'Most people reach out only when they need something. <span class="o">That is why it fails.</span>',
        'This is not networking and not a sales pipeline. It is remembering people properly.',
        'CONNECT', 'Shortest slot of the day, and post-lunch. Seven minutes of teaching, no long demo.')

slide('ink', f'''{blk('2:07', 'Connect · build · 17 min')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center; align-items:center">
    {term('circle')}
    <p class="sub" style="margin-top:3vh; font-size:clamp(18px,1.9vw,30px)"><b class="mono" style="color:var(--orange)">THE RULE · </b>no strangers. One true sentence about each person, or they wait.</p>
  </div>
  <div class="stick" style="right:5vw; top:6vh; transform:rotate(2deg)">3 REAL PEOPLE · THEN ONE MESSAGE</div>
  {sysmap('CONNECT')}''', '<b>2:07 to 2:15:</b> /circle add, three people (each add takes two to three minutes): what they care about, what they are working on, when you last spoke. <b>2:15:</b> "Move to the message even with two people." /circle draft plus a name. If there is nothing real to send, the kit says wait, and that is a correct answer. Nobody sends anything today.')

slide('hot', f'''{blk('2:24', 'Connect · the test')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center">
    <div class="kick">Read your draft. Then ask:</div>
    <h1 class="h-mega" style="margin-top:2vh">Would I be happy<br><span class="o">to receive this?</span></h1>
    <p class="sub" style="margin-top:4vh; font-size:clamp(18px,2vw,32px)">If not, it is not sendable. Offer something. Do not ask for something.</p>
  </div>
  {sysmap('CONNECT')}''', 'Table share: read your draft, the table answers only "would you reply to this?" yes or no and one reason. Room share: one volunteer. Point out asking versus offering.')

slide('paper', f'''{blk('2:30', 'Connect · overflow · rooms')}
  <div class="pad">
    <div class="kick">Where the next names come from</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">Going to events is not networking. <span class="o">It is how you meet people.</span></h1>
    <div class="cards4">
      <div class="card pop"><div class="n">PRACTITIONER MEETUPS</div><p class="q">Peers doing your job. The honest answer to "what is it like there".</p></div>
      <div class="card pop"><div class="n">INDUSTRY NIGHTS</div><p class="q">Hiring managers turn up. Higher value, lower warmth.</p></div>
      <div class="card pop"><div class="n">WORKSHOPS</div><p class="q">You are seen working. Worth more than being seen networking.</p></div>
      <div class="card pop"><div class="n">COMMUNITY GROUPS</div><p class="q">Warm, high trust, and the most overlooked.</p></div>
    </div>
    <p class="sub" style="margin-top:4vh">Follow 3 to 5 organisers, not 30 events. Watch who speaks. Log each room: <span class="cmdl">/circle room</span></p>
  </div>
  {sysmap('CONNECT')}''', 'Six minutes, teach only. Then: get from 6 people to 10, a second message, set check-in months. Snack and a break before Interviews if the room needs it.')

# ------------------------------------------------------------------ INTERVIEWS
divider('2:50', 'Interviews', 'The interviewer<br><span class="o">is your user.</span>',
        'A loop is four or five conversations with different people. Each round wants something different.',
        'INTERVIEWS', 'Eight minutes of teaching. Half of it is the money beat.')

slide('paper', f'''{blk('2:52', 'Interviews · the loop')}
  <div class="pad">
    <div class="kick">One line each · move fast</div>
    <h1 class="h-mid" style="margin:1.5vh 0 4vh">Five rooms. <span class="o">Five different questions.</span></h1>
    <div class="cards5">
      <div class="card pop"><div class="n">HR SCREEN</div><p class="q">Are you real? Can you work here? Can we afford you?</p></div>
      <div class="card pop" style="box-shadow:10px 10px 0 var(--orange)"><div class="n">HIRING MANAGER</div><p class="q">Can you solve my problem?</p></div>
      <div class="card pop"><div class="n">TEAM ROUND</div><p class="q">Do we want to work with you?</p></div>
      <div class="card pop"><div class="n">PANEL OR CASE</div><p class="q">How do you think under pressure?</p></div>
      <div class="card pop"><div class="n">LEADERSHIP</div><p class="q">Do you see the bigger picture?</p></div>
    </div>
    <p class="sub" style="margin-top:4.5vh">Hiring manager: learn their pain first, then show you solved it. Case: structure out loud, decide, say why.</p>
  </div>
  {sysmap('INTERVIEWS')}''', 'Four minutes here, four on money. On "can you work here": have your one true sentence ready before the call. I give no advice on status; a licensed professional does.')

slide('ink', f'''{blk('2:54', 'Interviews · the money')}
  <div class="pad" style="display:grid; grid-template-columns:1.1fr 1fr; gap:4vw; align-items:center">
    <div>
      <div class="kick">Where people quietly lose the most</div>
      <h1 class="h-mid" style="margin:1.5vh 0 3vh">The HR screen is not where you anchor. <span class="o">It is where you get their range.</span></h1>
      <div class="facts" style="max-width:none">
        <div><span>01</span><div>Read the posted range first, if there is one. Place yourself in it.</div></div>
        <div><span>02</span><div>No posted range? Ask for theirs first. If pressed, a researched <b>range</b>, never one number.</div></div>
        <div><span>03</span><div>Your real target near the bottom of the range you say.</div></div>
        <div><span>04</span><div><b>Never say your true minimum.</b> It becomes your ceiling.</div></div>
      </div>
    </div>
    <div class="card" style="transform:rotate(1.4deg)">
      <div class="n">WHEN NO RANGE IS POSTED</div>
      <p class="q" style="font-size:clamp(18px,1.9vw,32px)">"I want to give you a number that reflects the full scope of the role. Could you share the budgeted range first?"</p>
    </div>
  </div>
  {sysmap('INTERVIEWS')}''', 'To anchor means to say the first number. Both failures are real: too high and you are screened out, too low and you negotiated against yourself. Say where this comes from: you have set these ranges and watched people leave money on the table. Many Ontario postings now show a pay range; I could not confirm the exact rule tonight, so check it before you quote the law.')

slide('ink', f'''{blk('2:58', 'Interviews · build · 16 min')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center; align-items:center">
    {term('prep')}
    <p class="sub" style="margin-top:3vh; font-size:clamp(18px,1.9vw,30px)"><b class="mono" style="color:var(--orange)">3:00 · </b>while it works: pair up. Say your range answer <b>out loud</b>.</p>
  </div>
  <div class="stick" style="right:5vw; top:6vh; transform:rotate(-2deg)">NO INTERVIEW YET? COMPANY AND ROUND IS ENOUGH</div>
  {sysmap('INTERVIEWS')}''', '<b>2:58:</b> everyone types /prep Company, hiring manager. No interview booked is fine: it asks one question, then builds a practice sheet. About fourteen minutes, so answer the question and leave it. <b>3:00:</b> "Answered its question? Leave it running. Pair up now." Pairs use the salary line from the previous slide, four minutes each. <b>3:08:</b> back to the laptop to read the sheet. The first time you say a number out loud should not be on a real call.')

# ------------------------------------------------------------------ LAUNCH
slide('paper', f'''{blk('3:40', 'Launch · never cut')}
  <div class="pad">
    <div class="kick">Wire the week · one at a time, together</div>
    <h1 class="h-mid" style="margin:1.5vh 0 2.6vh; max-width:52vw">Everyone leaves with it <span class="o">running.</span></h1>
    <div class="shotw" style="position:absolute; right:5vw; top:16vh; width:33vw; height:60vh; transform:rotate(1.6deg); z-index:3"><img src="assets/sample-my-job-os.png" alt="A sample My Job OS page for a fictional student"></div>
    <div class="stick" style="right:7vw; top:12.5vh; transform:rotate(-2deg); z-index:5">A SAMPLE. YOURS OPENS IN A MINUTE.</div>
    <div class="bigl tight" style="max-width:52vw; gap:1.5vh">
      <div class="pop"><span class="num">01</span><div><b>One folder. Say its name out loud.</b><small>On the desktop with no name? Fix it now.</small></div></div>
      <div class="pop"><span class="num">02</span><div><b>Type <span class="mono">/</span> and read the list.</b><small>Anything missing: type install job-os.md again.</small></div></div>
      <div class="pop"><span class="num">03</span><div><b>Type <span class="mono">/launch</span>.</b><small>It asks two things: the one company you go after first, and your morning time.</small></div></div>
      <div class="pop"><span class="num">04</span><div><b>Your page opens: <span class="mono">my-job-os.html</span></b><small>Everything you built today, and a week on real dates. Take a photo of it if you like.</small></div></div>
      <div class="pop"><span class="num">05</span><div><b>Set a reminder for that time, every morning: <span class="mono">/today</span></b><small>One company. Not five.</small></div></div>
    </div>
  </div>
  {sysmap('LAUNCH')}''', 'Read one item, wait for the room to do it, then the next. /launch reads what each person built and makes their own page: only what really exists is on it, and anything not started shows the command to start it. Walk the room while the pages open. Launch starts at 3:40 no matter what.')

slide('ink', f'''{blk('3:46', 'Launch · tomorrow morning')}
  <div class="pad" style="display:flex; flex-direction:column; justify-content:center; align-items:center">
    {term('today')}
    <p class="sub" style="margin-top:3vh; font-size:clamp(18px,1.9vw,30px)"><b class="mono" style="color:var(--orange)">EVERY MORNING · </b>one command: <span class="mono hl">/today</span></p>
  </div>
  <div class="stick" style="right:5vw; top:6vh; transform:rotate(2deg)">SEVENTEEN KITS. ONE HABIT.</div>
  {sysmap('LAUNCH')}''', 'Run /today on the projector first, then everyone runs it. It reads what they built today and names tomorrow\'s first move. It never changes a file. "Nothing urgent today" is a real answer.')

slide('paper', f'''{blk('3:50', 'Launch · the bonus and the limits')}
  <div class="pad" style="display:grid; grid-template-columns:1fr 1fr; gap:4vw; align-items:center">
    <div>
      <div class="kick">Weeks from now</div>
      <h1 class="h-mid" style="margin:1.5vh 0 3vh">When the offer lands: <span class="mono o" style="font-size:.85em">/offer</span></h1>
      <p class="sub" style="max-width:40ch">It reads the whole package, helps you set your own numbers, suggests an anchor and a counter, drafts the reply, and rehearses the call with you.</p>
      <p class="sub" style="margin-top:2vh"><b>The first number is rarely the last.</b></p>
    </div>
    <div class="card" style="transform:rotate(-1.2deg); background:var(--ink); color:var(--paper)">
      <div class="n">THE HONEST LIMITS</div>
      <p class="q" style="color:var(--paper)">Nobody here got a job today. You got a system and the skill to run it.</p>
      <p class="q" style="color:var(--orange); margin-top:2vh">The job comes from running it.</p>
      <p style="color:#B9BAB3; margin-top:2vh">The kits stay yours, including future versions.</p>
    </div>
  </div>
  {sysmap('LAUNCH')}''', 'Say the limits plainly, no softening.')

slide('ink', f'''{blk('3:56', 'Close')}
  <img id="pixeljose" src="{A}pixel-jose.png" alt="">
  <div class="pad" style="display:grid; grid-template-columns:1.25fr 1fr; gap:5vw; align-items:center; padding-bottom:12vh">
    <div>
      <div class="kick">At your table</div>
      <h1 class="h-mid" style="margin-top:1.5vh">The one thing you will do <span class="o">before Monday.</span></h1>
      <p class="sub" style="margin-top:4vh; font-size:clamp(18px,2vw,32px)">Your experience is not worth less here. It was untranslated.<br><b>Today you built the translation layer. Now go run it.</b></p>
    </div>
    <div class="fqgrid" style="display:grid; grid-template-columns:1fr 1fr; gap:3.2vh 1.6vw; align-items:start">
      <div class="qr" style="text-align:left"><img class="qimg" src="{A}qr-substack.png" alt="QR: Loops and Letters" style="width:clamp(150px,13vw,215px)"><p><b>The newsletter</b><span>loopsandletters<br>.substack.com</span></p></div>
      <div class="qr" style="text-align:left"><img class="qimg" src="{A}qr-linkedin.png" alt="QR: LinkedIn" style="width:clamp(150px,13vw,215px)"><p><b>Say you were here</b><span>linkedin.com/in/joseplatero</span></p></div>
      <div class="qr" style="text-align:left"><img class="qimg" src="{A}qr-rednote.png?v=2" alt="QR: RedNote" style="width:clamp(150px,13vw,215px)"><p><b>RedNote</b><span>buildwithjose</span></p></div>
      <div class="qr" style="text-align:left"><img class="qimg" src="{A}qr-instagram.png" alt="QR: Instagram" style="width:clamp(150px,13vw,215px)"><p><b>Instagram</b><span>jose.build</span></p></div>
    </div>
  </div>''', 'Tables, one sentence each. Your close is the thesis. End at 4:00. Stay for questions until the room closes.', 'id="close-slide"')

# ------------------------------------------------------------------ assemble
TERMS = '''
    setup: [
      ['p','> '],['','/setup resume.pdf\\n\\n'],
      ['o','Setup: '],['','I read your resume. A few short questions, one at a time.\\n'],
      ['o','Setup: '],['','What job are you going for? Say it the way a posting would.\\n'],
      ['p','> '],['','Senior Product Designer\\n\\n'],
      ['g','saved memory/profile.md and memory/resume/original.md\\n\\n'],
      ['p','> '],['','/aim\\n'],
      ['o','Aim: '],['','Your profile answers most of my questions. Researching who is hiring now...\\n'],
      ['g','8 companies, each with why you fit and a live posting. Now cut it.\\n']
    ],
    audit: [
      ['p','> '],['','/audit\\n\\n'],
      ['o','The ten second read. '],['','Name, a template sidebar, "passionate problem solver", then your real title. My call: skip. Here is why, and the fix.\\n\\n'],
      ['o','Fix 1. '],['','Your headline says adjectives. Say what you are: role, years, scope.\\n'],
      ['o','Fix 2. '],['','"Helped with the redesign" hides you. What did you actually do?\\n'],
      ['o','Fix 3. '],['','Your strongest work is on the last line. Move it up.\\n']
    ],
    circle: [
      ['p','> '],['','/circle add Priya, met at the design meetup, she runs research at a fintech\\n\\n'],
      ['g','added Priya Raman · last touch today · next: about 6 weeks\\n\\n'],
      ['p','> '],['','/circle draft Priya\\n\\n'],
      ['o','Circle: '],['','There is something real: she asked about your onboarding study. Draft below.\\n'],
      ['','You rewrite it. You send it. Nothing sends from here.\\n']
    ],
    prep: [
      ['p','> '],['','/prep Acme, hiring manager, Dana Lee\\n\\n'],
      ['o','Prep: '],['','This round wants one thing: can you solve her problem.\\n'],
      ['o','Lead with: '],['','the checkout fix, then the research ops story.\\n'],
      ['o','The gap, in your words: '],['','no B2B yet. Say it before she does.\\n'],
      ['g','saved memory/prep/ · morning card on top\\n']
    ],
    today: [
      ['p','> '],['','/today\\n\\n'],
      ['o','Today'],['','\\n\\nDo this first: /tailor <the Acme posting link>\\n'],
      ['p','Scout flagged it NEW yesterday. No application yet (memory/applications.md).\\n\\n'],
      ['','Also today:\\n- /circle draft Priya: you owe her the study\\n- Comment on two posts from your list\\n']
    ]'''

JS = '''
  const slides = Array.from(document.querySelectorAll('.slide'));
  let i = 0;
  const scripts = {''' + TERMS + '''
  };
  function typeInto(el, script) {
    el.innerHTML = '';
    const cur = document.createElement('span'); cur.className = 'cursor';
    el.appendChild(cur);
    let si = 0, ci = 0;
    function tick() {
      if (si >= script.length || !el.isConnected) { return; }
      const [cls, text] = script[si];
      if (ci === 0 && cls) { el.insertBefore(Object.assign(document.createElement('span'),{className:cls}), cur); }
      const target = cls ? cur.previousSibling : el;
      if (ci < text.length) {
        if (cls) { target.textContent += text[ci]; }
        else { el.insertBefore(document.createTextNode(text[ci]), cur); }
        ci++;
        setTimeout(tick, text[ci-1] === '\\n' ? 130 : 16);
      } else { si++; ci = 0; setTimeout(tick, 55); }
    }
    tick();
  }
  function show(n) {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach((s, k) => s.classList.toggle('on', k === i));
    document.getElementById('bar').style.width = ((i + 1) / slides.length * 100) + '%';
    document.getElementById('count').textContent = (i + 1) + ' / ' + slides.length;
    document.getElementById('mcount').textContent = (i + 1) + ' / ' + slides.length;
    document.getElementById('mprev').disabled = (i === 0);
    document.getElementById('mnext').disabled = (i === slides.length - 1);
    slides[i].scrollTop = 0;
    history.replaceState(null, '', '#' + (i + 1));
    const t = slides[i].querySelector('.term-body');
    if (t) typeInto(t, scripts[t.dataset.type]);
    const nt = slides[i].dataset.notes || '';
    document.getElementById('ntext').innerHTML = nt || 'No notes for this slide.';
    document.getElementById('nh').textContent = 'NOTES · SLIDE ' + (i + 1) + ' OF ' + slides.length + ' · N TO HIDE';
    document.getElementById('help').style.opacity = (i === 0 ? 1 : 0);
  }
  let tTick = null;
  function timer(open) {
    const el = document.getElementById('timer');
    clearInterval(tTick); el.classList.remove('done');
    if (!open) { el.classList.remove('on'); return; }
    el.classList.add('on');
    let n = 10;
    const num = el.querySelector('.n'); num.textContent = n;
    tTick = setInterval(() => { n--; if (n <= 0) { clearInterval(tTick); el.classList.add('done'); } else num.textContent = n; }, 1000);
  }
  addEventListener('keydown', (e) => {
    if (e.key === 't' || e.key === 'T') { timer(!document.getElementById('timer').classList.contains('on')); return; }
    if (e.key === 'n' || e.key === 'N') { document.getElementById('notes').classList.toggle('on'); return; }
    if (e.key === 'Escape') { timer(false); return; }
    if (e.key === 'Home') { show(0); return; }
    if (e.key === 'End') { show(slides.length - 1); return; }
    if (['ArrowRight',' ','PageDown'].includes(e.key)) { e.preventDefault(); show(i + 1); }
    if (['ArrowLeft','PageUp'].includes(e.key)) { e.preventDefault(); show(i - 1); }
  });
  const phone = () => matchMedia('(max-width:860px)').matches;
  addEventListener('click', (e) => {
    const tm = document.getElementById('timer');
    if (tm.classList.contains('on')) { timer(false); return; }
    if (e.target.closest('a') || e.target.closest('#mnav') || e.target.closest('#notes')) return;
    if (phone()) return;
    show(e.clientX > innerWidth / 3 ? i + 1 : i - 1);
  });
  document.getElementById('mprev').addEventListener('click', () => show(i - 1));
  document.getElementById('mnext').addEventListener('click', () => show(i + 1));
  let sx = 0, sy = 0, st = 0;
  addEventListener('touchstart', (e) => { if (e.touches.length !== 1) { st = 0; return; } sx = e.touches[0].clientX; sy = e.touches[0].clientY; st = Date.now(); }, { passive: true });
  addEventListener('touchend', (e) => {
    if (!st) return;
    const t = e.changedTouches[0]; const dx = t.clientX - sx, dy = t.clientY - sy, dt = Date.now() - st; st = 0;
    if (dt > 800 || Math.abs(dx) < 55 || Math.abs(dx) < Math.abs(dy) * 1.4) return;
    show(dx < 0 ? i + 1 : i - 1);
  }, { passive: true });
  show(parseInt(location.hash.slice(1), 10) - 1 || 0);
  (function () {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const slide = document.getElementById('close-slide');
    const guy = document.getElementById('pixeljose');
    if (!slide || !guy) return;
    let stop = true, idx = 0;
    async function walk () {
      while (!stop) {
        const qrs = [...slide.querySelectorAll('.fqgrid .qimg')];
        const t = qrs[idx % qrs.length];
        const r = t.getBoundingClientRect(), sr = slide.getBoundingClientRect();
        const x = r.left - sr.left + r.width / 2 - guy.offsetWidth / 2;
        const cur = parseFloat(guy.style.left || '-160');
        const dur = Math.max(0.5, Math.abs(x - cur) / 420);
        guy.style.transition = 'left ' + dur + 's linear';
        guy.style.transform = x >= cur ? 'scaleX(1)' : 'scaleX(-1)';
        guy.style.left = x + 'px';
        await new Promise(res => setTimeout(res, dur * 1000 + 80));
        if (stop) break;
        t.classList.add('qr-grow'); await new Promise(res => setTimeout(res, 1500)); t.classList.remove('qr-grow');
        await new Promise(res => setTimeout(res, 350)); idx++;
      }
    }
    setInterval(() => {
      const active = slide.classList.contains('on');
      if (active && stop) { stop = false; walk(); }
      if (!active && !stop) { stop = true; guy.style.left = ''; guy.style.transform = ''; guy.style.transition = ''; }
    }, 400);
  })();
'''


def attr(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


body = ''
for n, (kind, html_, notes, extra) in enumerate(S, 1):
    # notes go in data-notes as escaped HTML; innerHTML restores the tags
    body += f'\n<!-- {n} -->\n<section class="slide {kind}" {extra} data-notes="{attr(notes)}">\n  {html_}\n</section>\n'

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>The Full Day · Build with Jose</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,700;7..72,900&family=Hanken+Grotesk:wght@400;600;700&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>{css}{EXTRA_CSS}</style>
</head>
<body>
<div id="bar"></div>
<div id="timer"><div class="n">10</div><div class="l">THIS IS HOW LONG YOUR RESUME GETS</div><div class="skip">SKIP.</div></div>
<div id="count" class="mono"></div>
<div id="help">&larr; &rarr; MOVE · N NOTES · T TIMER</div>
<div id="notes"><div class="h" id="nh"></div><div id="ntext"></div></div>
<nav id="mnav">
  <button id="mprev" type="button" aria-label="Previous slide">&lsaquo;</button>
  <span id="mcount" class="mono" aria-live="polite"></span>
  <button id="mnext" type="button" aria-label="Next slide">&rsaquo;</button>
</nav>
{body}
<script>{JS}</script>
</body>
</html>
'''
out = os.path.join(ROOT, 'build/day/index.html')
open(out, 'w', encoding='utf-8').write(page)
print('wrote build/day/index.html:', len(S), 'slides')
