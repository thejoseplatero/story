// Builds build/kits/files/job-os.md: every kit in one file, so a student installs
// the whole system with one download. Run: node scripts/build-bundle.mjs
// QA (scripts/qa.mjs) fails if the bundle is out of date with the single kits.
import fs from 'node:fs';

const DIR = 'build/kits/files';
const MARK = 'KIT CONTENT BELOW THIS LINE -->';
// Run order, the same as the start page.
const KITS = ['setup', 'aim', 'scout', 'audit', 'rewrite', 'tailor', 'pitch', 'resume-formats',
  'launch', 'today', 'story-miner', 'brand', 'voice-and-tone', 'teaser-video', 'circle', 'prep', 'offer', 'guide'];

function entries() {
  const out = [];
  for (const k of KITS) {
    const raw = fs.readFileSync(`${DIR}/${k}.md`, 'utf8');
    if (k === 'resume-formats') {
      // Multi-file kit: lift its inner files out as separate entries.
      const re = /<<<FILE \d+: (\S+)>>>\n([\s\S]*?)\n<<<END FILE \d+>>>/g;
      let m, n = 0;
      while ((m = re.exec(raw))) { out.push([m[1], m[2] + '\n']); n++; }
      if (n !== 3) throw new Error(`resume-formats: expected 3 inner files, found ${n}`);
      continue;
    }
    const head = raw.split(MARK)[0];
    const path = (head.match(/to: (\.claude\/\S+\.md)/) || [])[1];
    if (!path) throw new Error(`${k}: no install path in header`);
    let body = raw.split(MARK)[1];
    body = body.replace(/^\n/, '');
    out.push([path, body.endsWith('\n') ? body : body + '\n']);
  }
  return out;
}

export function buildBundle() {
  const list = entries();
  const paths = list.map(([p]) => `   ${p}`).join('\n');
  const head = `<!-- INSTALL INSTRUCTIONS FOR CLAUDE
The person giving you this file wants the whole job-search system installed:
all seventeen Build with Jose kits at once, plus /guide, the help command. Do it
for them, do not make them create files by hand.

Read only this comment, up to the KIT CONTENT line. Do not read the rest of this
file: it is long, and reading it uses up the person's plan for nothing. The
shell command below copies it without you reading it.

1. Use the folder you are open in. If it looks like a system folder or home
   directory, ask once for where their job-search folder should live, create it,
   and work there.
2. This file holds ${list.length} files, each between a line
   <<<JOBOS FILE: path>>> and a line <<<JOBOS END>>>. Do NOT retype them: they
   are long and must be copied exactly. Copy them with one shell command. Run
   this from the job-search folder, with THIS file's path in place of BUNDLE
   (usually job-os.md in this same folder; quote it if the path has spaces).
   If you were given the contents but not a path, look for job-os.md in this
   folder, then in Downloads. If you cannot find it, ask them to move the
   downloaded job-os.md into this folder, and wait.

   awk '/^<<<JOBOS FILE: /{f=substr($0,16); sub(/>>>$/,"",f); d=f; sub(/\\/[^\\/]*$/,"",d); system("mkdir -p \\"" d "\\""); printf "" > f; next} /^<<<JOBOS END>>>$/{close(f); f=""; next} f!=""{print >> f}' "BUNDLE"

   If awk is not available (for example Windows without Git Bash), do the same
   with python3, node, or PowerShell: for each block,
   write the lines strictly between the two marker lines to the path, creating
   directories. Overwrite older copies of the same files. Never write anything
   outside the folder.
3. Check: these ${list.length} files exist and none is empty:
${paths}
   If any is missing or empty, fix it before you confirm.
4. Confirm in one line: "Installed: all seventeen kits, plus /guide." Then say,
   exactly: "Type /guide any time you are lost. Start with /setup and give it your
   resume file." If the new commands
   do not show when they type /, tell them to type /reload-skills, or close this
   session and start a new one in the same folder. They can delete job-os.md
   now; the kits are installed.

Do not summarize the kits back at them and do not ask setup questions first.
Install, check, confirm, and give them the one thing to try.
KIT CONTENT BELOW THIS LINE -->
`;
  const blocks = list.map(([p, body]) => `<<<JOBOS FILE: ${p}>>>\n${body}<<<JOBOS END>>>\n`).join('\n');
  return { text: head + '\n' + blocks, list };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const { text, list } = buildBundle();
  fs.writeFileSync(`${DIR}/job-os.md`, text);
  console.log(`wrote ${DIR}/job-os.md: ${list.length} files, ${text.length} bytes`);
}
