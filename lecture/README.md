# Lecture: AI in Pharmacovigilance

A lecture for the School of Medicine (2026), 60 minutes: 43 minutes of talk,
14 minutes for questions, 3 minutes spare. The audience is medical students and
clinicians.

## Files

- The deck: `lecture/index.html`. One standalone HTML file. It has no external
  libraries, loads nothing from the network, and works offline. Live at
  https://dspachos.github.io/ai-in-pharmacovigilance/lecture/
- The preparation script: `lecture/SCRIPT.md`. The full talk track of each
  slide, one section per slide, and the answers to the questions to expect.
  Read it before the lecture. During the lecture, read only the notes panel.
- The source ledger: `lecture/SOURCES.md`. One row per number and per claim,
  with the DOI or URL, the check date and the slide number. It also lists the
  claims that were dropped because no source was found.
- The raw material: `agent/main.py`, `agent/fetcher.py`, `agent/cache.py`,
  `agent/pyproject.toml`, `agent/example-ouput.md` and the cached patient
  thread in `agent/.cache/` (not tracked in git).

## Present

Open the deck in a browser. Press the right arrow or space to move on, or
click the two arrow buttons in the bottom bar. A click on a slide does nothing,
and so does the wheel, so a link or a selection on a slide is safe. Links open
in a new tab. Press S
to see the speaker notes with a timer. Each note starts with a minute mark such
as [12:00], so you can check the pace against the plan on slide 2. Each note
has 30 words at most: the time, the duration, one sentence to say and one thing
to point at. Press O for
the overview grid, F for full screen, P to print one slide per page.

Slides 33 to 36 are backup slides, after the questions slide. They are not in
the talk. Open one for a question: the full output table, the full table of
age and gender, all the dates of the AI Act, and the definitions with the
computation of the reporting odds ratio.

The agent in part 3 is a demonstration prototype, version 0. Each of the
five "Next version" slides names one improvement. The slides and the notes say
what the next version adds; they do not call the output a failure.

## Structure

| Part | Slides | Minutes |
|---|---|---|
| 1. What a language model is, and why it invents things | 3 to 6 | 5 |
| 2. AI in pharmacovigilance today | 7 to 11 | 8 |
| 3. One prototype, one thread, 18 posts | 12 to 23 | 16 |
| 4. Regulation, bias and privacy | 24 to 30 | 10 |
| Close | 31 | 1 |
| Repository and questions | 32 | 14 |
| Backup, not in the talk | 33 to 36 | 0 |

The deck follows the `lecture-deck` skill in `.agents/skills/lecture-deck/`.
All diagrams are drawn as SVG by the script in the file. The deck has no raster
images, so there is no AI-generated image to mark. The writers of the patient
thread appear as Poster 1 to Poster 18. Their names and handles are not in the
deck. Slide 32 shows the repository URL with a QR code, drawn as inline SVG. It
was generated offline with `segno` (error level Q) and decodes from the
printed page.

## Limits of a slide

Each slide in the talk stays inside these limits, so that the audience reads
one claim and one visual, and the speaker reads two lines. The check below
reports each slide that breaks one.

| Element | Limit |
|---|---|
| Headline | One sentence, 12 words at most |
| Visible text | 80 words at most, without the source line, the abbreviation line and verbatim quotes |
| Speaker note | 30 words at most |
| Abbreviation line | 2 items at most, 8 words each |
| Source line | One link per source, 14 words at most |
| Table or timeline in the talk | 4 rows at most; the full table goes to a backup slide |

## Change the deck

Edit `lecture/index.html`. Each slide is one `<section>` with an `id` in visual
order, a `data-section`, a `.src` line and a `.notes` block. Keep the chart
functions before the comment `/* ---------- engine ---------- */` and the chart
calls before it. Do not change the engine. After a change, run the checks from
the skill:

```sh
DECK=lecture/index.html; N=36
python3 -c "import re,sys;s=open(sys.argv[1]).read();open('/tmp/deck.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])" "$DECK"
node --check /tmp/deck.js
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --disable-gpu --virtual-time-budget=3000 --enable-logging=stderr --v=1 --dump-dom "file://$PWD/$DECK#/1" > /tmp/dom.html 2>/tmp/chrome.log
grep -ci CONSOLE /tmp/chrome.log                 # must be 0
grep -o 'class="thumb' /tmp/dom.html | wc -l      # must be N
grep -c -E '\{\{|[{]%' "$DECK"                  # must be 0: GitHub Pages runs Jekyll on this repository
"$CH" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=/tmp/deck.pdf --virtual-time-budget=8000 "file://$PWD/$DECK"
pdfinfo /tmp/deck.pdf | grep Pages                # must be N

# limits: must print nothing
python3 - "$DECK" <<'PY'
import re,sys
T=lambda h:' '.join(w for w in re.sub(r'<[^>]+>',' ',h).split() if re.search(r'[A-Za-z0-9]',w))
src=open(sys.argv[1]).read()
for sec in re.findall(r'<section class="slide[^"]*" id="s\d+" data-section="([^"]*)">(.*?)</section>',src,re.S):
    ds,b=sec
    n=re.search(r'<div class="notes">(.*?)</div>',b,re.S); nw=len(re.sub(r'^\[[^\]]*\]\s*','',T(n.group(1))).split()) if n else 0
    h=re.search(r'<h[12][^>]*>(.*?)</h[12]>',b,re.S); hw=len(T(h.group(1)).split()) if h else 0
    v=re.sub(r'<div class="notes">.*?</div>|<p class="(src|abbr)"[^>]*>.*?</p>|class="quote"[^>]*>.*?</p>|<svg.*?</svg>','',b,flags=re.S); vw=len(T(v).split())
    a=re.search(r'<p class="abbr"[^>]*>(.*?)</p>',b,re.S); ai=len(re.findall(r'<b>',a.group(1))) if a else 0; aw=len(T(a.group(1)).split()) if a else 0
    s=re.search(r'<p class="src"[^>]*>(.*?)</p>',b,re.S); sw=len(T(s.group(1)).split()) if s else 0
    if ds!='Backup' and (nw>30 or vw>80 or hw>12 or ai>2 or aw>16 or sw>14): print('OVER',ds,'note',nw,'visible',vw,'headline',hw,'abbr',ai,aw,'src',sw)
PY
```

Every DOI, URL and repository file on a slide is a real link (`<a href>`
with `target="_blank"`), also in the source line.

An abbreviation is defined on the slide where it appears first in a part, with
an `.abbr` line after the content and before the source line. On a later slide
of the same part the short form is enough. When a slide needs no `.abbr` line,
write the full name inside the visual. A new slide gets a note of 30 words at
most, and its full talk track goes to `lecture/SCRIPT.md`.

Then look at the printed pages. A slide that spills onto a second page has too
much content. Add the new number or claim to `lecture/SOURCES.md` with the date
of the check.
