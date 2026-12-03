---
name: lecture-deck
description: Build or edit a lecture deck that is one standalone HTML file with a small custom engine (fixed 1600x900 slides scaled to the window, SVG charts drawn by script, speaker notes, overview grid, print to PDF one slide per page, no external libraries). Use when a task adds or changes slides, charts, definition bands, speaker notes, or sources in such a deck, when a new deck must start from the template, or when a question is about the deck's HTML, CSS or script conventions.
---

# Lecture deck in one HTML file

A lecture deck here is one HTML file. It has no external libraries and it
works offline. A small engine inside the file changes the slides, scales the
stage to the window, shows the speaker notes, builds the overview grid, and
prints one slide per page. The script draws the charts as SVG from data
inside the file.

This skill is general. The project's `AGENTS.md` holds the project part: the
slide list, the terms already defined, the data constants, and the sources.

## Start a new deck

Copy `assets/template.html` from this skill directory into the project. It
has the styles, the engine, the generic chart functions, and four example
slides: title, cards with a definition, a chart, thanks. Rename the file,
then follow the steps below.

## File anatomy

| Part | Where | What |
|---|---|---|
| Head | `<title>`, one `<style>` | title, colors in `:root`, components, print rules |
| Slides | `<div class="stage" id="stage">` | one `<section class="slide">` per slide |
| Engine markup | after the stage | the bottom bar, the notes panel, the overview, the help, the toast |
| Script | the last `<script>` | data, helpers, chart functions, the chart calls, the engine |

Keep the chart functions before the comment `/* ---------- engine ---------- */`.
Keep one call per chart container before the engine. Do not change the engine
for content.

## Slide recipe

```html
<section class="slide" id="s12" data-section="Part 2 · Name of the part">
  <div class="kicker">Part 2 · Name of the part</div>
  <h2>The message of the slide, as a sentence</h2>
  <div class="chart" id="c-name" style="height:400px"></div>
  <div class="def bottom"><p>Definition of the key term.</p></div>
  <p class="src">Source, one line.</p>
  <div class="notes">Speaker notes with the details.</div>
</section>
```

- `data-section` is shown in the bottom bar. Copy it into the kicker.
- The `id` order must match the visual order. The engine counts the sections.
- Add the class `dark` for a navy background: title, part openers, messages,
  thanks.
- `#/12` in the URL opens slide 12.

## Components

| Class | Use | Rules |
|---|---|---|
| `.kicker` | part name above the title | uppercase, teal |
| `h2` | the message, one sentence | 46 px, max 1400 px wide |
| `.lead` | the subtitle on dark slides | |
| `.card.top` | a term with one or two lines | `t-amber`, `t-slate`, `t-red` set the top border only |
| `.card h3`, `.card p` | term, then text | 28 px and 21 px |
| `.card.soft` | a quiet card for a number and a sentence | |
| `.kpi`, `.kpi.sm` | a large number | add `amber`, `slate` or `red` for the text color |
| `.kpi-label` | the words under a number | one line |
| `.grid3`, `.grid2` | three or two columns | gap 28 px |
| `.chip` | a short labeled pill | `.c` teal, `.m` amber, `.e` slate |
| `.design`, `.box`, `.mid` | two boxes joined by an arrow | |
| `.def` | a definition | see below |
| `.src` | the source line, fixed at the bottom | one line when possible |
| `.notes` | speaker notes | hidden, shown with the S key |
| `.chart` | empty container for a chart | the script fills it |
| `.two-by-two` | a 2 × 2 table | cells with `.step` fill in reading order |

## Text on a slide

- Little text. A title that states the message, one chart or a few numbers,
  at most three short lines. All details go to `notes`.
- Short sentences. Plain English. Active voice. No idioms.
- Every slide has a one-line source, except the source slides.
- No text animations. A chart may draw when the slide opens. The counts of a
  table may fill in reading order. That is all.
- Colors carry meaning. Define the mapping in the project's `AGENTS.md` and
  keep it in every chart. The template uses teal for the main series, amber
  for the index case, slate for the control, red for a problem.

## Definitions and abbreviations

Every definition on a slide uses one component. The label "Definition" comes
from CSS, so the markup stays short:

```html
<div class="def"><p>FAERS, the FDA Adverse Event Reporting System, is ...</p></div>
```

| Variant | Use |
|---|---|
| `.def` | in the flow, under the content |
| `.def.bottom` | fixed at the bottom, above the source line. Use it when the lower half of the slide is free |
| `.def.quote` | a quoted definition, italic, with the attribution in `<span class="small muted">` |

Rules:

- One band names one term, or two or three terms of the same slide. Keep each
  sentence under 25 words.
- Define an abbreviation at its first use on a slide. Expand a short form
  inline when it sits inside a sentence, for example "MedDRA, the Medical
  Dictionary for Regulatory Activities".
- Author initials and journal names in a citation need no definition.
- Check the free space before you add a band: print the deck and look. The
  band is about 95 px high for one line and 160 px for three lines. If the
  content reaches the bottom, shrink the chart container or put the band in
  the flow.
- List the terms already defined, with their slides, in the project's
  `AGENTS.md`.

## Chart functions

The template ships with these functions. Each one takes a host element first
and draws SVG with the helpers `el`, `txt`, `svgIn`, `legend`. Sizes are in
viewBox units. Use the object `C` for colors.

| Function | Shape of the data | Makes |
|---|---|---|
| `hbar(host,{W,H,L,R,T,max,items:[{label,sub,value,display,color}],axis})` | rows with a value | horizontal bars |
| `grouped(host,{W,H,yMax,yTicks,yUnit,labelMin,fmt,cats,rotate,series:[{name,color,values}]})` | categories × series | grouped bars |
| `forest(host,{groups:[{title,total,rows:[{label,n,pct,est,lo,hi,color}]}]})` | estimates with intervals | a forest plot on a log scale |
| `lines(host,{yMax,yTicks,yTitle,labels,xEvery,series:[{name,color,values}]})` | series over time | line charts |
| `scatter(host,{panels:[{title,color,x,y,xMax,yMax,yTicks,r,p}]})` | pairs of series | one panel per drug |
| `waffle(host,pct)` | one percentage | 100 dots |
| `timeline(host,events,opts)` | events on a day axis; `opts.days`, `opts.H`, `opts.brackets` | a day-axis diagram |

A new chart function has the same shape: `function name(host,cfg)`, one
`svgIn(host,W,H)`, and a return of `{play,reset}` only when it needs a script
animation. Put the container's `data-anim="name"` and the function's result
on `host._anim`. The engine calls `play()` when the slide opens and `reset()`
when it closes.

## Animation classes

| Class | Effect | Delay |
|---|---|---|
| `.step` | fade in, for a reading order inside one diagram only | `style="--d:.3s"` |
| `svg .pt` | a point that pops in | `style:'--d:.4s'` |
| `svg .vlabel` | a label that fades in | inline `transition-delay` |
| `svg .bar`, `.hbar`, `.line` | bars that grow, a line that draws | set by the chart functions |

Keep one rate for one diagram. Do not use `.step` on plain text. The print
rules and the overview thumbnails force every element visible.

## Keys for the presenter

| Key | Action |
|---|---|
| → ↓ Space PgDn | Next slide |
| ← ↑ PgUp Backspace | Previous slide |
| Home / End | First / last slide |
| F | Full screen |
| S | Speaker notes with a timer |
| O or Esc | Overview grid, click a thumbnail to jump |
| P | Print, or save as PDF with one slide per page |
| ? | Help |

## Add a slide

1. Copy a `<section>`. Give it a new `id` and a `data-section`.
2. Place it in order.
3. Add `src` and `notes`.
4. Update the slide list in the project's `AGENTS.md` and the README.

## Add a chart

1. Add `<div class="chart" id="c-name" style="height:NNNpx"></div>`.
2. Use a function from the table, or write a new one before the engine
   comment.
3. Add one call with the data.
4. Add a one-sentence caption next to the chart, and the source in `src`.

## Add a definition

1. Find the slide where the term first appears.
2. Print the deck and look at the free space on that slide.
3. Add the band. Use `.def.bottom` when the lower half is free.
4. Put the detail in `notes`, not in the band.

## Checks

Run all of them after every change. One syntax error stops the whole deck,
and a wrong end tag breaks the document with no error message. Set `DECK` to
the path of the deck and `N` to the number of slides.

```bash
DECK=path/to/deck.html
python3 -c "import re,sys;s=open(sys.argv[1]).read();open('/tmp/deck.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])" "$DECK"
node --check /tmp/deck.js

CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"   # or the Chrome of the system
"$CH" --headless=new --disable-gpu --virtual-time-budget=3000 --enable-logging=stderr --v=1 --dump-dom "file://$PWD/$DECK#/1" > /tmp/dom.html 2>/tmp/chrome.log
grep -ci CONSOLE /tmp/chrome.log                                 # must be 0
grep -o 'class="thumb' /tmp/dom.html | wc -l               # must be N

"$CH" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=/tmp/deck.pdf --virtual-time-budget=8000 "file://$PWD/$DECK"
pdftoppm -r 60 -png /tmp/deck.pdf /tmp/p                    # look at each changed slide
```

Count the open and close tags of each slide with a short script. A slide
that ends with `</div>` in place of `</h2>` gives no error.

A plain `--screenshot` catches a slide in the middle of its transitions. Use
the print path to judge the final look.

## Before you deliver

- Compare each number with its source.
- Re-check the fast-moving facts.
- Commit with a Conventional Commit message and push to `origin`.
- Keep the project's `AGENTS.md` current: the slide list, the defined terms,
  the data constants, and the open items.
