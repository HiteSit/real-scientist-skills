#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []   # add only what this round's visuals need, e.g. "matplotlib", "rdkit", "pandas"
# ///
"""Round builder. Copy to EFFORT/grilling/rounds/round-NN.py, fill TITLE/INTRO/QUESTIONS, then:
    uv run --script EFFORT/grilling/rounds/round-NN.py        -> writes round-NN.json beside it
    uv run --script grill.py --effort EFFORT add-round EFFORT/grilling/rounds/round-NN.json
Helpers return HTML strings using the page's visual vocabulary (see VISUALS.md). Every picture is embedded,
so the document stays standalone and grilling/ holds no image files."""
import base64, html, json, mimetypes, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent          # EFFORT/grilling/rounds/
TMP = Path(tempfile.mkdtemp(prefix='grill-'))   # render generated pictures here, then embed them with image()
E = html.escape


def image(src, caption=''):
    """Embed a picture file (plot, screenshot, render, photo): SVG inline, raster as base64. Click zooms it."""
    src = Path(src)
    if src.suffix.lower() == '.svg':
        body = src.read_text(encoding='utf-8').split('?>', 1)[-1]
    else:
        mime = mimetypes.guess_type(src.name)[0] or 'image/png'
        body = f'<img src="data:{mime};base64,{base64.b64encode(src.read_bytes()).decode()}" alt="{E(caption or src.name)}">'
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure class="fig">{body}{cap}</figure>'


def svg_of(fig):
    """A matplotlib figure as inline SVG (needs "matplotlib" in dependencies). Use for data plots and plot mockups."""
    import io
    buf = io.StringIO()
    fig.savefig(buf, format='svg', bbox_inches='tight')
    return buf.getvalue().split('?>', 1)[-1]


BADGE = {'good': 'GOOD', 'bad': 'BAD', 'hl': 'RECOMMENDED'}


def card(head, body, tone=''):
    """One option or case. tone: 'good' / 'bad' for observed outcomes, 'hl' for the recommended option, '' neutral."""
    badge = f'<span class="badge {tone}">{BADGE[tone]}</span>' if tone in BADGE else ''
    return f'<div class="card {tone}"><div class="card-head">{badge}{head}</div>{body}</div>'


def compare(*cards):
    """Side-by-side cards: alternatives, before/after, success/failure."""
    return f'<div class="compare">{"".join(cards)}</div>'


def flowline(steps, highlight=()):
    """A linear sequence: pipeline, mechanism, user journey. steps = [(label, inner_html), ...]."""
    out = []
    for i, (label, inner) in enumerate(steps):
        out.append(f'<div class="step{" hl" if i in highlight else ""}">{inner}<div class="small">{E(label)}</div></div>')
        if i < len(steps) - 1:
            out.append('<div class="arrow">&rarr;</div>')
    return f'<div class="flowline">{"".join(out)}</div>'


def gallery(tiles):
    """Many small items: candidates, palettes, icons, structures. tiles = [(inner_html, caption, tone), ...]."""
    return '<div class="gallery">' + ''.join(
        f'<div class="tile {tone}">{inner}<div class="small">{cap}</div></div>' for inner, cap, tone in tiles) + '</div>'


def mock(inner_html):
    """A UI/layout mockup inside a window frame. Build the mockup from plain HTML/CSS inside."""
    return f'<div class="mock">{inner_html}</div>'


def table(header, rows, num=()):
    """A compact data table; columns whose index is in num are right-aligned."""
    th = ''.join(f'<th>{E(str(h))}</th>' for h in header)
    tr = ''.join('<tr>' + ''.join(f'<td{" class=num" if j in num else ""}>{E(str(c))}</td>' for j, c in enumerate(r)) + '</tr>'
                 for r in rows)
    return f'<table class="data"><tr>{th}</tr>{tr}</table>'


def chart_block(bid, title, svg, series_links=None):
    """Structured chart evidence block with optional series-to-question cross-links."""
    blk = {'id': bid, 'type': 'chart', 'title': title, 'svg': svg}
    if series_links is not None:
        blk['series_links'] = series_links
    return blk


def matrix_block(bid, title, columns, rows):
    """Structured comparison matrix evidence block."""
    return {'id': bid, 'type': 'matrix', 'title': title, 'columns': columns, 'rows': rows}


def callout_block(html_body, kind='note', title='', bid=''):
    """Structured callout block (note, warn, tip, risk)."""
    return {**({'id': bid} if bid else {}), 'type': 'callout', 'kind': kind,
            **({'title': title} if title else {}), 'html': html_body}


def diff_block(title, before, after, bid=''):
    """Structured before/after diff block."""
    return {**({'id': bid} if bid else {}), 'type': 'diff', 'title': title, 'before': before, 'after': after}


def opt(label, desc='', recommended=False, title=''):
    return {'label': label, 'desc': desc, 'recommended': recommended, **({'title': title} if title else {})}


def question(qid, title, body_html, options, qtype='single', context='', evidence=None, scale=None, placeholder=''):
    """qid unique across the whole document (Q1, Q2, ... continuing from earlier rounds)."""
    q = {'id': qid, 'title': title, 'body_html': body_html, 'options': options}
    if qtype != 'single':
        q['type'] = qtype
    if context:
        q['context'] = context
    if evidence is not None:
        q['evidence'] = evidence
    if scale is not None:
        q['scale'] = scale
    if placeholder:
        q['placeholder'] = placeholder
    return q


# ---- fill in ---------------------------------------------------------------------------------------------
TITLE = 'Round title'
INTRO = '<p>What was decided so far, and how this round\'s questions depend on each other.</p>'
QUESTIONS = [
    question('Q1', 'Question title', '<p>Standalone context: what is being decided and why it matters.</p>'
             + compare(card('Option A', '<p>what it looks like</p>', 'hl'), card('Option B', '<p>what it looks like</p>')),
             [opt('A', 'tradeoff in one line', True), opt('B', 'tradeoff in one line')]),
]

if __name__ == '__main__':
    out = HERE / f'{Path(__file__).stem}.json'
    out.write_text(json.dumps({'title': TITLE, 'intro_html': INTRO, 'questions': QUESTIONS}, ensure_ascii=False, indent=1))
    print(f'wrote {out}')
