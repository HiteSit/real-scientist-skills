#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Run: uv run --script test_grill.py"""
import json, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grill

OPT = lambda label, rec=False: {'label': label, 'desc': f'<i>{label}</i> desc', 'recommended': rec}


def tiny_state():
    return {'doc': 'test-doc', 'title': 'Test grilling', 'subtitle': 'tiny', 'rounds': [
        {'id': 'round-1', 'title': 'First', 'date': '2026-10-01', 'status': 'locked', 'intro_html': '<p>one</p>',
         'questions': [{'id': 'Q1', 'title': 'Story?', 'body_html': '<p>x</p>', 'options': [OPT('A', True), OPT('B')],
                        'answer': {'choice': 'A', 'note': 'n'}, 'amendments': []}]},
        {'id': 'round-2', 'title': 'Second', 'date': '2026-10-02', 'status': 'open',
         'intro_html': '<svg><text>flow</text></svg><script>alert(1)</script> & </b>',
         'questions': [{'id': 'Q2', 'title': 'Pair?', 'body_html': '<p>y &lt;</p>', 'options': [OPT('P1', True), OPT('P2')],
                        'answer': None, 'amendments': []},
                       {'id': 'Q3', 'title': 'Depth?', 'body_html': '', 'options': [OPT('deep'), OPT('shallow')],
                        'answer': None, 'amendments': []}]}]}


class GrillTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())          # stands in for .scratch/<effort>/
        self.doc = grill.doc_path(self.tmp)
        self.doc.parent.mkdir(parents=True)
        grill.write_doc(self.doc, tiny_state())

    def cli(self, *args, effort=None):
        return subprocess.run([sys.executable, str(HERE / 'grill.py'), '--effort', str(effort or self.tmp), *args],
                              capture_output=True, text=True)

    def answers(self, data):
        p = self.tmp / 'answers.json'
        p.write_text(json.dumps({'doc': 'test-doc', **data}))
        return str(p)

    def test_roundtrip(self):
        self.assertEqual(grill.read_state(self.doc), tiny_state())

    def test_apply_locks_and_records(self):
        r = self.cli('apply', self.answers({'round': 'round-2', 'answers': {
            'Q2': {'choice': 'P2', 'note': 'because'}, 'Q3': {'choice': None, 'note': 'my own idea'}}}))
        self.assertEqual(r.returncode, 0, r.stderr)
        r2 = grill.read_state(self.doc)['rounds'][1]
        self.assertEqual(r2['status'], 'locked')
        self.assertEqual(r2['questions'][0]['answer'], {'choice': 'P2', 'note': 'because'})
        self.assertEqual(r2['questions'][1]['answer'], {'choice': '(free answer)', 'note': 'my own idea'})
        self.assertEqual(len(list((self.doc.parent / 'backups').iterdir())), 1)

    def test_apply_unknown_id_fails(self):
        r = self.cli('apply', self.answers({'round': 'round-2', 'answers': {'Q99': {'choice': 'P1', 'note': ''}}}))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('Q99', r.stderr)
        self.assertEqual(grill.read_state(self.doc), tiny_state())

    def test_locked_answer_only_by_amendment(self):
        r = self.cli('apply', self.answers({'round': 'round-2', 'answers': {'Q1': {'choice': 'B', 'note': ''}}}))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('locked', r.stderr)
        self.assertEqual(grill.read_state(self.doc), tiny_state())
        r = self.cli('apply', self.answers({'amendments': [{'question': 'Q1', 'text': 'B after all', 'date': '2026-10-03'}]}))
        self.assertEqual(r.returncode, 0, r.stderr)
        q1 = grill.read_state(self.doc)['rounds'][0]['questions'][0]
        self.assertEqual(q1['answer'], {'choice': 'A', 'note': 'n'})
        self.assertEqual(q1['amendments'], [{'date': '2026-10-03', 'text': 'B after all'}])

    def test_add_round_refused_while_open(self):
        p = self.tmp / 'round.json'
        p.write_text(json.dumps({'title': 'Third', 'intro_html': '', 'questions': [
            {'id': 'Q4', 'title': 't', 'body_html': '', 'options': [OPT('x')]}]}))
        r = self.cli('add-round', str(p))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('open', r.stderr)
        self.assertEqual(self.cli('apply', self.answers({'round': 'round-2', 'answers': {}})).returncode, 0)
        r = self.cli('add-round', str(p))
        self.assertEqual(r.returncode, 0, r.stderr)
        r3 = grill.read_state(self.doc)['rounds'][2]
        self.assertEqual((r3['id'], r3['status'], r3['questions'][0]['answer']), ('round-3', 'open', None))

    def test_replace_fixes_only_the_open_round(self):
        p = self.tmp / 'round.json'
        p.write_text(json.dumps({'title': 'Second, fixed', 'intro_html': '', 'questions': [
            {'id': 'Q2', 'title': 'Pair, redrawn', 'body_html': '<p>new</p>', 'options': [OPT('P1'), OPT('P2')]}]}))
        r = self.cli('add-round', '--replace', str(p))
        self.assertEqual(r.returncode, 0, r.stderr)
        rounds = grill.read_state(self.doc)['rounds']
        self.assertEqual(len(rounds), 2)
        self.assertEqual((rounds[1]['id'], rounds[1]['title'], rounds[1]['status']), ('round-2', 'Second, fixed', 'open'))
        self.assertEqual(rounds[0], tiny_state()['rounds'][0])                      # locked round untouched
        p.write_text(json.dumps({'title': 'x', 'questions': [
            {'id': 'Q1', 'title': 'clash', 'options': [OPT('A')]}]}))              # id owned by the locked round
        self.assertNotEqual(self.cli('add-round', '--replace', str(p)).returncode, 0)
        self.cli('apply', self.answers({'round': 'round-2', 'answers': {}}))
        r = self.cli('add-round', '--replace', str(p))                               # nothing open to replace
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('no open round', r.stderr)

    def test_apply_pasted_markdown(self):
        # what 'Copy answers (Markdown)' puts on the clipboard: readable lines + the machine block
        data = {'doc': 'test-doc', 'round': 'round-2', 'answers': {'Q2': {'choice': 'P1', 'note': 'a: b'},
                                                                  'Q3': {'choice': 'deep', 'note': ''}}}
        p = self.tmp / 'pasted.md'
        p.write_text('# Test grilling: answers\n- Q2 Pair?: P1\n  note: a: b\n\n```grill-answers\n'
                     + json.dumps(data) + '\n```\n')
        r = self.cli('apply', str(p))
        self.assertEqual(r.returncode, 0, r.stderr)
        qs = grill.read_state(self.doc)['rounds'][1]['questions']
        self.assertEqual([q['answer']['choice'] for q in qs], ['P1', 'deep'])

    def test_other_answer_recorded_apart_from_the_note(self):
        r = self.cli('apply', self.answers({'round': 'round-2', 'answers': {
            'Q2': {'choice': '(free answer)', 'note': 'why', 'other': 'P3, a new pair'},
            'Q3': {'choice': 'deep', 'note': '', 'other': 'typed, then picked an option'}}}))
        self.assertEqual(r.returncode, 0, r.stderr)
        qs = grill.read_state(self.doc)['rounds'][1]['questions']
        self.assertEqual(qs[0]['answer'], {'choice': '(free answer)', 'note': 'why', 'other': 'P3, a new pair'})
        self.assertEqual(qs[1]['answer'], {'choice': 'deep', 'note': ''})       # other text counts only with Other
        self.assertIn('- Answer: Other: P3, a new pair', self.cli('dump').stdout)

    def test_new_creates_the_single_document(self):
        effort = self.tmp / 'fresh-effort'
        r = self.cli('new', '--title', 'My plan', effort=effort)
        self.assertEqual(r.returncode, 0, r.stderr)
        s = grill.read_state(effort / 'grilling' / 'grilling.html')
        self.assertEqual((s['doc'], s['title'], s['rounds']), ('fresh-effort', 'My plan', []))
        r = self.cli('new', '--title', 'Again', effort=effort)        # one document per effort, never a second
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('one grilling document per effort', r.stderr)

    # ---- v2 tests ----------------------------------------------------------------------------------
    def cli_out(self, out_path, *args):
        return subprocess.run([sys.executable, str(HERE / 'grill.py'), '--out', str(out_path), *args],
                              capture_output=True, text=True)

    def test_new_sets_schema_and_doc_key(self):
        e1 = self.tmp / 'dir-a' / 'same'
        e2 = self.tmp / 'dir-b' / 'same'
        self.assertEqual(self.cli('new', '--title', 'A', effort=e1).returncode, 0)
        self.assertEqual(self.cli('new', '--title', 'B', effort=e2).returncode, 0)
        s1 = grill.read_state(grill.doc_path(e1))
        s2 = grill.read_state(grill.doc_path(e2))
        self.assertEqual(s1['schema'], 2)
        self.assertEqual(s1['doc'], 'same')
        self.assertRegex(s1['doc_key'], r'^same-[0-9a-f]{8}$')
        self.assertNotEqual(s1['doc_key'], s2['doc_key'])

    def test_out_flag_creates_and_uses_sibling_backups(self):
        out = self.tmp / 'standalone' / 'review.html'
        r = self.cli_out(out, 'new', '--title', 'Standalone')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(out.exists())
        s = grill.read_state(out)
        self.assertEqual((s['doc'], s['schema']), ('review', 2))
        self.assertRegex(s['doc_key'], r'^review-[0-9a-f]{8}$')
        rp = self.tmp / 'r.json'
        rp.write_text(json.dumps({'title': 'R1', 'questions': [{'id': 'Q1', 'title': 'Pick', 'options': [OPT('A')]}]}))
        self.assertEqual(self.cli_out(out, 'add-round', str(rp)).returncode, 0)
        self.assertEqual(len(list((out.parent / 'backups').glob('*.html'))), 1)

    def test_effort_and_out_are_mutually_exclusive_and_required(self):
        out = self.tmp / 'x.html'
        both = subprocess.run([sys.executable, str(HERE / 'grill.py'), '--effort', str(self.tmp), '--out', str(out), 'dump'],
                              capture_output=True, text=True)
        neither = subprocess.run([sys.executable, str(HERE / 'grill.py'), 'dump'], capture_output=True, text=True)
        self.assertNotEqual(both.returncode, 0)
        self.assertIn('not allowed with argument', both.stderr)
        self.assertNotEqual(neither.returncode, 0)
        self.assertIn('--out', neither.stderr)

    def test_write_doc_caps_backups_at_10(self):
        bk = self.doc.parent / 'backups'
        state = tiny_state()
        for i in range(15):
            state['title'] = f'Test {i}'
            grill.write_doc(self.doc, state)
        files = sorted(bk.glob('*.html'))
        self.assertEqual(len(files), 10)
        # Ensure the newest backups survived (latest written doc was 'Test 14', so backup holds 'Test 13')
        self.assertEqual(grill.read_state(files[-1])['title'], 'Test 13')

    def test_empty_custom_answer_rejected(self):
        # v2 kind='custom' with blank other/text rejected even if note is present
        r = self.cli('apply', self.answers({'round': 'round-2', 'answers': {
            'Q2': {'kind': 'custom', 'other': '   ', 'note': 'side note'}}}))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('empty custom', r.stderr.lower())
        # legacy v1 choice='(free answer)' with both other and note empty rejected
        r = self.cli('apply', self.answers({'round': 'round-2', 'answers': {
            'Q2': {'choice': '(free answer)', 'other': '', 'note': '   '}}}))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('empty custom', r.stderr.lower())
        # state untouched
        self.assertEqual(grill.read_state(self.doc), tiny_state())

    def test_v2_add_round_fields_and_tree_edges_dedup(self):
        self.assertEqual(self.cli('apply', self.answers({'round': 'round-2', 'answers': {}})).returncode, 0)
        p = self.tmp / 'r3.json'
        p.write_text(json.dumps({
            'title': 'V2 round',
            'round_notes': 'initial note',
            'blocks': [
                {'id': 'b1', 'type': 'chart', 'title': 'Perf', 'svg': '<svg/>'},
                {'id': 'b2', 'type': 'matrix', 'title': 'Cmp', 'columns': ['A', 'B'], 'rows': [['r1', '1', '2']]},
            ],
            'tree_edges': [
                {'from': 'Q1', 'to': 'Q2', 'when': 'A'},
                {'from': 'Q1', 'to': 'Q2', 'when': 'A'},
                {'from': 'Q2', 'to': 'Q4'},
            ],
            'questions': [
                {'id': 'Q4', 'title': 'Multi', 'type': 'multi', 'context': 'ctx', 'evidence': ['b1'],
                 'options': [{'label': 'A', 'title': 'Alpha', 'desc': 'd1', 'recommended': True},
                             {'label': 'B', 'title': 'Beta', 'desc': 'd2'}]},
                {'id': 'Q5', 'title': 'Why?', 'type': 'text', 'placeholder': 'reason', 'options': []},
                {'id': 'Q6', 'title': 'Count', 'type': 'number', 'options': []},
                {'id': 'Q7', 'title': 'Confidence', 'type': 'scale',
                 'scale': {'min': 1, 'max': 5, 'min_label': 'low', 'max_label': 'high'}, 'options': []},
            ],
        }))
        r = self.cli('add-round', str(p))
        self.assertEqual(r.returncode, 0, r.stderr)
        s = grill.read_state(self.doc)
        self.assertEqual(s['tree_edges'], [{'from': 'Q1', 'to': 'Q2', 'when': 'A'}, {'from': 'Q2', 'to': 'Q4'}])
        r3 = s['rounds'][2]
        self.assertEqual(r3['round_notes'], 'initial note')
        self.assertEqual(len(r3['blocks']), 2)
        q4, q5, q6, q7 = r3['questions']
        self.assertEqual((q4['type'], q4['allow_custom'], q4['context'], q4['evidence']), ('multi', True, 'ctx', ['b1']))
        self.assertEqual(q4['options'][0]['title'], 'Alpha')
        self.assertEqual((q5['type'], q5['allow_custom'], q5['placeholder']), ('text', False, 'reason'))
        self.assertEqual((q6['type'], q6['allow_custom']), ('number', False))
        self.assertEqual((q7['type'], q7['allow_custom'], q7['scale']['max']), ('scale', False, 5))

        # Adding another round deduplicates against existing tree_edges
        self.assertEqual(self.cli('apply', self.answers({'round': 'round-3', 'answers': {}})).returncode, 0)
        p2 = self.tmp / 'r4.json'
        p2.write_text(json.dumps({
            'title': 'V2 round 2',
            'tree_edges': [{'from': 'Q1', 'to': 'Q2', 'when': 'A'}, {'from': 'Q4', 'to': 'Q8'}],
            'questions': [{'id': 'Q8', 'title': 'Next', 'type': 'text', 'options': []}],
        }))
        self.assertEqual(self.cli('add-round', str(p2)).returncode, 0)
        self.assertEqual(len(grill.read_state(self.doc)['tree_edges']), 3)

    def test_v2_apply_all_kinds_and_round_notes_and_dump(self):
        self.assertEqual(self.cli('apply', self.answers({'round': 'round-2', 'answers': {}})).returncode, 0)
        p = self.tmp / 'r3.json'
        p.write_text(json.dumps({
            'title': 'All kinds',
            'questions': [
                {'id': 'Q4', 'title': 'Pick many', 'type': 'multi', 'options': [OPT('A'), OPT('B'), OPT('C')]},
                {'id': 'Q5', 'title': 'Comment', 'type': 'text', 'options': []},
                {'id': 'Q6', 'title': 'Batch', 'type': 'number', 'options': []},
                {'id': 'Q7', 'title': 'Score', 'type': 'scale',
                 'scale': {'min': 1, 'max': 5, 'min_label': 'low', 'max_label': 'high'}, 'options': []},
                {'id': 'Q8', 'title': 'Custom v2', 'type': 'single', 'options': [OPT('X')]},
                {'id': 'Q9', 'title': 'Skip v2', 'type': 'single', 'options': [OPT('Y')]},
                {'id': 'Q10', 'title': 'Opt v2', 'type': 'single', 'options': [OPT('Z')]},
            ],
        }))
        self.assertEqual(self.cli('add-round', str(p)).returncode, 0)

        # Validation failures: invalid multi choice, empty multi, out-of-range scale, non-numeric number
        for bad in [
            {'Q4': {'kind': 'multi', 'choices': ['A', 'NOPE']}},
            {'Q4': {'kind': 'multi', 'choices': []}},
            {'Q7': {'kind': 'value', 'value': 9}},
            {'Q6': {'kind': 'value', 'value': 'abc'}},
            {'Q6': {'kind': 'value', 'value': True}},
        ]:
            r = self.cli('apply', self.answers({'round': 'round-3', 'answers': bad}))
            self.assertNotEqual(r.returncode, 0, f'expected failure for {bad}')

        r = self.cli('apply', self.answers({
            'round': 'round-3',
            'round_notes': '  wrap up  ',
            'answers': {
                'Q4': {'kind': 'multi', 'choices': ['A', 'C'], 'qualifier': 'both needed'},
                'Q5': {'kind': 'value', 'value': '  keep it simple  '},
                'Q6': {'kind': 'value', 'value': 12},
                'Q7': {'kind': 'value', 'value': 4, 'note': 'solid'},
                'Q8': {'kind': 'custom', 'text': 'my alt', 'qualifier': 'better'},
                'Q9': {'kind': 'skip', 'note': 'later'},
                'Q10': {'kind': 'option', 'choice': 'Z', 'qualifier': 'ok'},
            },
        }))
        self.assertEqual(r.returncode, 0, r.stderr)
        r3 = grill.read_state(self.doc)['rounds'][2]
        self.assertEqual(r3['round_notes'], 'wrap up')
        ans = {q['id']: q['answer'] for q in r3['questions']}
        self.assertEqual(ans['Q4'], {'kind': 'multi', 'choices': ['A', 'C'], 'note': 'both needed'})
        self.assertEqual(ans['Q5'], {'kind': 'value', 'value': 'keep it simple', 'note': ''})
        self.assertEqual(ans['Q6'], {'kind': 'value', 'value': 12, 'note': ''})
        self.assertEqual(ans['Q7'], {'kind': 'value', 'value': 4, 'note': 'solid'})
        self.assertEqual(ans['Q8'], {'choice': '(free answer)', 'note': 'better', 'other': 'my alt'})
        self.assertEqual(ans['Q9'], {'choice': '(no answer)', 'note': 'later'})
        self.assertEqual(ans['Q10'], {'choice': 'Z', 'note': 'ok'})

        dumped = self.cli('dump').stdout
        self.assertIn('Round notes: wrap up', dumped)
        self.assertIn('- Answer: A, C', dumped)
        self.assertIn('- Answer: keep it simple', dumped)
        self.assertIn('- Answer: 12', dumped)
        self.assertIn('- Answer: 4', dumped)
        self.assertIn('- Answer: Other: my alt', dumped)
        self.assertIn('- Answer: (no answer)', dumped)

    def test_v2_blank_text_treated_as_unanswered(self):
        self.assertEqual(self.cli('apply', self.answers({'round': 'round-2', 'answers': {}})).returncode, 0)
        p = self.tmp / 'r3.json'
        p.write_text(json.dumps({'title': 'Text', 'questions': [{'id': 'Q4', 'title': 'T', 'type': 'text', 'options': []}]}))
        self.assertEqual(self.cli('add-round', str(p)).returncode, 0)
        r = self.cli('apply', self.answers({'round': 'round-3', 'answers': {'Q4': {'kind': 'value', 'value': '   '}}}))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIsNone(grill.read_state(self.doc)['rounds'][2]['questions'][0]['answer'])

    def test_round_template_v2_helpers(self):
        import round_template as rt
        cb = rt.chart_block('c1', 'Latency', '<svg/>', series_links={'s1': ['Q1']})
        self.assertEqual(cb, {'id': 'c1', 'type': 'chart', 'title': 'Latency', 'svg': '<svg/>', 'series_links': {'s1': ['Q1']}})
        mb = rt.matrix_block('m1', 'Options', ['A', 'B'], [['cost', '1', '2']])
        self.assertEqual(mb, {'id': 'm1', 'type': 'matrix', 'title': 'Options', 'columns': ['A', 'B'], 'rows': [['cost', '1', '2']]})
        ca = rt.callout_block('<p>hi</p>', kind='warn', title='Heads up', bid='k1')
        self.assertEqual(ca, {'id': 'k1', 'type': 'callout', 'kind': 'warn', 'title': 'Heads up', 'html': '<p>hi</p>'})
        df = rt.diff_block('Schema', 'old', 'new', bid='d1')
        self.assertEqual(df, {'id': 'd1', 'type': 'diff', 'title': 'Schema', 'before': 'old', 'after': 'new'})
        o = rt.opt('A', 'fast', True, title='Alpha')
        self.assertEqual(o, {'label': 'A', 'desc': 'fast', 'recommended': True, 'title': 'Alpha'})
        q = rt.question('Q1', 'Rate', '', [], qtype='scale', context='ctx', evidence=['c1'],
                        scale={'min': 1, 'max': 5, 'min_label': 'low', 'max_label': 'high'}, placeholder='pick')
        self.assertEqual(q['type'], 'scale')
        self.assertEqual(q['context'], 'ctx')
        self.assertEqual(q['evidence'], ['c1'])
        self.assertEqual(q['scale']['max'], 5)
        self.assertEqual(q['placeholder'], 'pick')
        # legacy call stays compatible
        self.assertEqual(rt.opt('B', 'slow'), {'label': 'B', 'desc': 'slow', 'recommended': False})
        self.assertEqual(rt.question('Q2', 'T', '<p>b</p>', [rt.opt('B')]),
                         {'id': 'Q2', 'title': 'T', 'body_html': '<p>b</p>', 'options': [rt.opt('B')]})


if __name__ == '__main__':
    unittest.main()
