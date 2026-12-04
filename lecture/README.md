# Lecture: AI in Pharmacovigilance

A lecture for the School of Medicine (2026), 60 minutes: 45 minutes of talk,
12 minutes for questions, 3 minutes spare. The audience is medical students and
clinicians.

## Files

- The deck: `lecture/index.html`. One standalone HTML file. It has no external
  libraries, loads nothing from the network, and works offline. Live at
  https://dspachos.github.io/ai-in-pharmacovigilance/lecture/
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
as [12:00], so you can check the pace against the plan on slide 2. Press O for
the overview grid, F for full screen, P to print one slide per page.

The agent in part 3 is a demonstration prototype, version 0. Each of the
five "Next version" slides names one improvement. The slides and the notes say
what the next version adds; they do not call the output a failure.

## Structure

| Part | Slides | Minutes |
|---|---|---|
| 1. What a language model is, and why it invents things | 3 to 7 | 7 |
| 2. AI in pharmacovigilance today | 8 to 12 | 8 |
| 3. One prototype, one thread, 18 posts | 13 to 24 | 16 |
| 4. Regulation, bias and privacy | 25 to 30 | 9 |
| Close | 31 | 1 |
| Repository and questions | 32 | 12 |

The deck follows the `lecture-deck` skill in `.agents/skills/lecture-deck/`.
All diagrams are drawn as SVG by the script in the file. The deck has no raster
images, so there is no AI-generated image to mark. The writers of the patient
thread appear as Poster 1 to Poster 18. Their names and handles are not in the
deck. Slide 32 shows the repository URL with a QR code, drawn as inline SVG. It
was generated offline with `segno` (error level Q) and decodes from the
printed page.

## Change the deck

Edit `lecture/index.html`. Each slide is one `<section>` with an `id` in visual
order, a `data-section`, a `.src` line and a `.notes` block. Keep the chart
functions before the comment `/* ---------- engine ---------- */` and the chart
calls before it. Do not change the engine. After a change, run the checks from
the skill:

```sh
DECK=lecture/index.html; N=32
python3 -c "import re,sys;s=open(sys.argv[1]).read();open('/tmp/deck.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])" "$DECK"
node --check /tmp/deck.js
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --disable-gpu --virtual-time-budget=3000 --enable-logging=stderr --v=1 --dump-dom "file://$PWD/$DECK#/1" > /tmp/dom.html 2>/tmp/chrome.log
grep -ci CONSOLE /tmp/chrome.log                 # must be 0
grep -o 'class="thumb' /tmp/dom.html | wc -l      # must be N
grep -c -E '\{\{|[{]%' "$DECK"                  # must be 0: GitHub Pages runs Jekyll on this repository
"$CH" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=/tmp/deck.pdf --virtual-time-budget=8000 "file://$PWD/$DECK"
pdfinfo /tmp/deck.pdf | grep Pages                # must be N
```

Every DOI, URL and repository file on a slide is a real link (`<a href>`
with `target="_blank"`), also in the source line.

Every slide that shows an abbreviation carries an `.abbr` line with its
expansion, also when an earlier slide already defined it. The line sits after
the content and before the source line. Add it to each new slide.

Then look at the printed pages. A slide that spills onto a second page has too
much content. Add the new number or claim to `lecture/SOURCES.md` with the date
of the check.
