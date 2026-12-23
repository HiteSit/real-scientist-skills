#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Grilling document: the single HTML file holding every grilling round of one effort or review.

The document is EFFORT/grilling/grilling.html (--effort) or a direct HTML file (--out), rendered from the fixed
template ../assets/template.html. Its state lives inside it as <script type="application/json" id="grill-state">;
this script reads it from there and rewrites the file (atomic, up to 10 previous copies kept in backups/).

  uv run --script grill.py (--effort E | --out F) new --title T [--subtitle S]
  uv run --script grill.py (--effort E | --out F) add-round [--replace] round.json
  uv run --script grill.py (--effort E | --out F) apply answers.(md|json)
  uv run --script grill.py (--effort E | --out F) dump
"""
import argparse, datetime as dt, hashlib, html, json, math, os, re, shutil, sys, tempfile
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / 'assets' / 'template.html'
STATE_RE = re.compile(r'<script type="application/json" id="grill-state">(.*?)</script>', re.S)
FENCE_RE = re.compile(r'```grill-answers\s*\n(.*?)\n\s*```', re.S)
NO_ANSWER, FREE = '(no answer)', '(free answer)'
MAX_BACKUPS = 10
QTYPES = ('single', 'multi', 'text', 'number', 'scale')
BLOCK_TYPES = ('chart', 'matrix', 'callout', 'diff', 'figure', 'html')


class GrillError(Exception):
    pass


# ---- document I/O ------------------------------------------------------------------------------
def doc_path(effort):
    return Path(effort) / 'grilling' / 'grilling.html'


def make_doc_key(doc, slug):
    digest = hashlib.sha256(str(Path(doc).resolve()).encode('utf-8')).hexdigest()[:8]
    return f'{slug}-{digest}'


def read_state(doc):
    m = STATE_RE.search(Path(doc).read_text(encoding='utf-8'))
    if not m:
        raise GrillError(f'{doc}: no grill-state block found')
    return json.loads(m.group(1))


def read_answers(path):
    """The page's export: a downloaded JSON file, or the copied Markdown with its ```grill-answers block."""
    text = Path(path).read_text(encoding='utf-8')
    m = FENCE_RE.search(text)
    return json.loads(m.group(1) if m else text)


def render(state):
    # every '<' escaped, so no body_html can end the script block early
    data = json.dumps(state, ensure_ascii=False, indent=1).replace('<', '\\u003c')
    page = TEMPLATE.read_text(encoding='utf-8')
    return page.replace('__TITLE__', html.escape(state['title'])).replace('__STATE__', data)


def write_doc(doc, state):
    doc = Path(doc)
    if doc.exists():
        bk = doc.parent / 'backups'
        bk.mkdir(exist_ok=True)
        shutil.copy2(doc, bk / f'{doc.stem}-{dt.datetime.now():%Y%m%d-%H%M%S-%f}.html')
        backups = sorted(bk.glob('*.html'), key=lambda p: (p.stat().st_mtime_ns, p.name))
        for old in backups[:-MAX_BACKUPS]:
            old.unlink(missing_ok=True)
    fd, tmp = tempfile.mkstemp(dir=doc.parent, prefix='.grill-', suffix='.html')
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        f.write(render(state))
    os.chmod(tmp, 0o644)
    os.replace(tmp, doc)


# ---- state transitions -------------------------------------------------------------------------
def _opt_str(qid, obj, *keys):
    for k in keys:
        v = obj.get(k)
        if v is not None:
            if not isinstance(v, str):
                raise GrillError(f'{qid}: {k} must be a string')
            return v.strip()
    return ''


def _parse_numeric(qid, raw):
    if isinstance(raw, bool) or raw is None:
        raise GrillError(f'{qid}: expected numeric value, got {raw!r}')
    if isinstance(raw, (int, float)):
        num = raw
    elif isinstance(raw, str) and raw.strip():
        s = raw.strip()
        try:
            num = int(s)
        except ValueError:
            try:
                num = float(s)
            except ValueError:
                raise GrillError(f'{qid}: expected numeric value, got {raw!r}') from None
    else:
        raise GrillError(f'{qid}: expected numeric value, got {raw!r}')
    if not math.isfinite(num):
        raise GrillError(f'{qid}: numeric value must be finite, got {raw!r}')
    return num


def _normalize_answer(qid, q, a):
    if not isinstance(a, dict):
        raise GrillError(f'{qid}: answer must be an object')
    note = _opt_str(qid, a, 'note', 'qualifier')
    other = _opt_str(qid, a, 'other', 'text')
    kind, choice = a.get('kind'), a.get('choice')
    qtype = q.get('type', 'single')
    labels = [o['label'] for o in q.get('options') or []]

    if kind == 'skip' or choice == NO_ANSWER:
        return {'choice': NO_ANSWER, 'note': note}
    if kind == 'custom' or choice == FREE:
        if kind == 'custom' and not other:
            raise GrillError(f'{qid}: empty custom answer')
        if kind is None and not (other or note):
            raise GrillError(f'{qid}: empty custom answer')
        return {'choice': FREE, 'note': note, **({'other': other} if other else {})}
    if kind == 'multi' or isinstance(a.get('choices'), list):
        choices = a.get('choices')
        if not isinstance(choices, list) or not choices:
            raise GrillError(f'{qid}: multi answer needs at least one choice')
        for c in choices:
            if c not in labels:
                raise GrillError(f'{qid}: choice {c!r} is not one of its options')
        return {'kind': 'multi', 'choices': list(choices), 'note': note}
    if kind == 'value' or ('value' in a and qtype in ('text', 'number', 'scale')):
        if qtype not in ('text', 'number', 'scale'):
            raise GrillError(f"{qid}: kind 'value' is only valid for text/number/scale questions")
        raw = a.get('value')
        if qtype == 'text':
            if raw is None:
                return None
            if not isinstance(raw, str):
                raise GrillError(f'{qid}: expected text value, got {raw!r}')
            val = raw.strip()
            return {'kind': 'value', 'value': val, 'note': note} if val else None
        num = _parse_numeric(qid, raw)
        sc = q.get('scale')
        if qtype == 'scale' and isinstance(sc, dict):
            smin, smax = sc.get('min'), sc.get('max')
            if (smin is not None and num < smin) or (smax is not None and num > smax):
                raise GrillError(f'{qid}: value {num} outside scale [{smin}, {smax}]')
        return {'kind': 'value', 'value': num, 'note': note}
    if kind in (None, 'option'):
        if choice not in labels + [None]:
            raise GrillError(f'{qid}: choice {choice!r} is not one of its options')
        if choice is not None:
            return {'choice': choice, 'note': note}
        if kind == 'option':
            raise GrillError(f"{qid}: option answer needs a choice")
        return {'choice': FREE, 'note': note} if note else (
            {'choice': FREE, 'note': '', 'other': other} if other else None)
    raise GrillError(f'{qid}: unknown answer kind {kind!r}')


def apply(state, data, today):
    """Merge the page's export. Validates everything before changing anything."""
    if not isinstance(data, dict):
        raise GrillError('answers file must hold a JSON object')
    if data.get('doc', state['doc']) != state['doc']:
        raise GrillError(f"answers are for document {data['doc']!r}, this is {state['doc']!r}")
    where = {q['id']: (r, q) for r in state['rounds'] for q in r['questions']}
    open_round = next((r for r in state['rounds'] if r['status'] == 'open'), None)
    answers, amendments = data.get('answers') or {}, data.get('amendments') or []
    if not isinstance(answers, dict) or not isinstance(amendments, list):
        raise GrillError("'answers' must be an object and 'amendments' a list")
    raw_rn = data.get('round_notes')
    if raw_rn is not None and not isinstance(raw_rn, str):
        raise GrillError("'round_notes' must be a string")

    lock = data.get('round') is not None or bool(answers)
    if lock and (open_round is None or data.get('round') != open_round['id']):
        raise GrillError(f"answers are for round {data.get('round')!r}, but the open round is "
                         f"{open_round['id'] if open_round else 'none'!r}")
    planned = {}
    for qid, a in answers.items():
        if qid not in where:
            raise GrillError(f'unknown question id {qid!r}')
        rnd, q = where[qid]
        if rnd is not open_round:
            raise GrillError(f'{qid} belongs to locked {rnd["id"]}; a locked answer changes only through an amendment')
        planned[qid] = _normalize_answer(qid, q, a)
    new = []
    for am in amendments:
        qid, text = am.get('question'), (am.get('text') or '').strip()
        if qid not in where:
            raise GrillError(f'amendment for unknown question id {qid!r}')
        if where[qid][0]['status'] != 'locked':
            raise GrillError(f'{qid} is still open; answer it instead of amending it')
        if not text:
            raise GrillError(f'amendment for {qid} has no text')
        date = am.get('date') or today
        try:
            dt.date.fromisoformat(date)
        except (TypeError, ValueError):
            raise GrillError(f'amendment for {qid}: bad date {date!r} (want YYYY-MM-DD)') from None
        new.append((where[qid][1], {'date': date, 'text': text}))
    if not lock and not new:
        raise GrillError('nothing to apply: no answers for the open round and no amendments')

    if lock:
        for q in open_round['questions']:
            q['answer'] = planned.get(q['id'])
        if raw_rn is not None:
            rn = raw_rn.strip()
            if rn or 'round_notes' in open_round:
                open_round['round_notes'] = rn
        open_round['status'], open_round['date'] = 'locked', today
    for q, am in new:
        q['amendments'].append(am)
    done = [f"{open_round['id']} locked, {sum(q['answer'] is not None for q in open_round['questions'])}"
            f"/{len(open_round['questions'])} answered"] if lock else []
    return '; '.join(done + [f'{len(new)} amendment(s) appended'])


def _merge_tree_edges(existing, incoming):
    merged = list(existing or [])
    index = {(e['from'], e['to'], e.get('when', '')): i for i, e in enumerate(merged)}
    for e in incoming:
        if not isinstance(e, dict) or not e.get('from') or not e.get('to'):
            raise GrillError('tree_edges entries need non-empty "from" and "to"')
        edge = {'from': e['from'], 'to': e['to'], **({'when': e['when']} if e.get('when') else {})}
        key = (edge['from'], edge['to'], edge.get('when', ''))
        if key in index:
            merged[index[key]] = edge
        else:
            index[key] = len(merged)
            merged.append(edge)
    return merged


def add_round(state, spec, today, replace=False):
    """Append an open round, or with replace=True swap the content of the open round (answers live in the browser)."""
    open_round = next((r for r in state['rounds'] if r['status'] == 'open'), None)
    if replace and open_round is None:
        raise GrillError('no open round to replace')
    if not replace and open_round is not None:
        raise GrillError(f"{open_round['id']} is still open; apply its answers before adding a round (or --replace it)")
    if not isinstance(spec, dict) or not spec.get('title') or not spec.get('questions'):
        raise GrillError('round.json needs a title and a non-empty questions list')
    blocks = spec.get('blocks')
    if blocks is not None:
        if not isinstance(blocks, list) or not all(isinstance(b, dict) for b in blocks):
            raise GrillError('blocks must be a list of objects')
        for b in blocks:
            btype = b.get('type')
            if btype is not None and btype not in BLOCK_TYPES:
                raise GrillError(f'unknown block type {btype!r}')
    tree_edges = spec.get('tree_edges')
    if tree_edges is not None:
        if not isinstance(tree_edges, list):
            raise GrillError('tree_edges must be a list')
        merged_edges = _merge_tree_edges(state.get('tree_edges'), tree_edges)
    seen = {q['id'] for r in state['rounds'] if r is not open_round or not replace for q in r['questions']}
    questions = []
    for q in spec['questions']:
        qid = q.get('id')
        if not qid or qid in seen:
            raise GrillError(f'question id {qid!r} is missing or already used')
        seen.add(qid)
        qtype = q.get('type') or 'single'
        if qtype not in QTYPES:
            raise GrillError(f'{qid}: unknown question type {qtype!r}')
        raw_opts = q.get('options') or []
        labels = [o.get('label') for o in raw_opts]
        if qtype in ('single', 'multi'):
            if not labels or not all(labels) or len(set(labels)) != len(labels):
                raise GrillError(f'{qid}: options need distinct, non-empty labels')
        elif labels and (not all(labels) or len(set(labels)) != len(labels)):
            raise GrillError(f'{qid}: options need distinct, non-empty labels')
        opts = [{'label': o['label'], 'desc': o.get('desc', ''), 'recommended': bool(o.get('recommended')),
                 **({'title': o['title']} if o.get('title') else {})} for o in raw_opts]
        sc = q.get('scale')
        if sc is not None:
            if not isinstance(sc, dict):
                raise GrillError(f'{qid}: scale must be an object')
            smin, smax = _parse_numeric(qid, sc.get('min')), _parse_numeric(qid, sc.get('max'))
            if smin > smax:
                raise GrillError(f'{qid}: scale min {smin} exceeds max {smax}')
        qd = {'id': qid, 'title': q.get('title') or qid, 'type': qtype, 'body_html': q.get('body_html', ''),
              'allow_custom': bool(q.get('allow_custom', qtype in ('single', 'multi'))),
              'options': opts, 'answer': None, 'amendments': []}
        for opt_key in ('context', 'evidence', 'placeholder', 'scale'):
            if q.get(opt_key) is not None:
                qd[opt_key] = q[opt_key]
        questions.append(qd)
    rnd = {'title': spec['title'], 'date': today, 'status': 'open', 'intro_html': spec.get('intro_html', ''),
           'round_notes': (spec.get('round_notes') or '').strip(), 'questions': questions}
    if blocks is not None:
        rnd['blocks'] = blocks
    if tree_edges is not None:
        state['tree_edges'] = merged_edges
    if replace:
        open_round.update(rnd)
        return f"{open_round['id']} replaced with {len(questions)} questions"
    rid = f"round-{len(state['rounds']) + 1}"
    state['rounds'].append({'id': rid, **rnd})
    return f'{rid} added with {len(questions)} questions'


def _format_answer(a):
    if a.get('kind') == 'multi':
        return ', '.join(a.get('choices') or [])
    if a.get('kind') == 'value':
        return str(a.get('value'))
    if a.get('other'):
        return f"Other: {a['other']}"
    return a['choice']


def dump(state):
    out = [f"# {state['title']}", '']
    for n, r in enumerate(state['rounds'], 1):
        out += [f"## Round {n}: {r['title']} ({r['status']}, {r['date']})", '']
        if r.get('round_notes'):
            out += [f"Round notes: {r['round_notes']}", '']
        for q in r['questions']:
            a = q['answer']
            out.append(f"### {q['id']}: {q['title']}")
            if q.get('options'):
                out.append('- Options: ' + '; '.join(o['label'] + (' (recommended)' if o['recommended'] else '') for o in q['options']))
            else:
                qtype = q.get('type', 'single')
                sc = q.get('scale')
                rng = f" ({sc['min']}–{sc['max']})" if isinstance(sc, dict) and 'min' in sc and 'max' in sc else ''
                out.append(f'- Type: {qtype}{rng}')
            if a:
                out.append(f"- Answer: {_format_answer(a)}" + (' (superseded by amendment)' if q['amendments'] else ''))
                if a.get('note'):
                    out.append(f"- Note: {a['note']}")
            else:
                out.append('- Answer: ' + ('(not answered)' if r['status'] == 'locked' else '(awaiting answer)'))
            out += [f"- Amendment {am['date']}: {am['text']}" for am in q['amendments']]
            out.append('')
    return '\n'.join(out)


# ---- CLI ---------------------------------------------------------------------------------------
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    target = p.add_mutually_exclusive_group(required=True)
    target.add_argument('--effort', type=Path, help='the tracker effort directory, .scratch/<effort>/')
    target.add_argument('--out', type=Path, help='direct path to the grilling HTML file')
    sub = p.add_subparsers(dest='cmd', required=True)
    n = sub.add_parser('new')
    n.add_argument('--title', required=True)
    n.add_argument('--subtitle', default='One round of questions at a time. Locked rounds are the record; amend them rather than re-answer.')
    sub.add_parser('apply').add_argument('answers', type=Path)
    ar = sub.add_parser('add-round')
    ar.add_argument('round', type=Path)
    ar.add_argument('--replace', action='store_true', help='swap the content of the open round instead of adding one')
    sub.add_parser('dump')
    a = p.parse_args(argv)
    doc = a.out if a.out is not None else doc_path(a.effort)
    today = dt.date.today().isoformat()
    try:
        if a.cmd == 'dump':
            print(dump(read_state(doc)))
            return
        if a.cmd == 'new':
            if doc.exists():
                raise GrillError(f'{doc} exists: one grilling document per effort; add a round to it')
            doc.parent.mkdir(parents=True, exist_ok=True)
            raw_name = a.out.resolve().stem.lower() if a.out is not None else a.effort.resolve().name.lower()
            slug = re.sub(r'[^a-z0-9]+', '-', raw_name).strip('-') or 'grilling'
            state = {'schema': 2, 'doc': slug, 'doc_key': make_doc_key(doc, slug),
                     'title': a.title, 'subtitle': a.subtitle, 'rounds': []}
            msg = f'created {doc}'
        else:
            state = read_state(doc)
            data = read_answers(a.answers) if a.cmd == 'apply' else json.loads(a.round.read_text(encoding='utf-8'))
            msg = apply(state, data, today) if a.cmd == 'apply' else add_round(state, data, today, a.replace)
        write_doc(doc, state)
        print(msg)
    except (GrillError, OSError, json.JSONDecodeError) as e:
        sys.exit(f'grill.py {a.cmd}: {e}')


if __name__ == '__main__':
    main()
