"""Check the reusable deck's editable contract without a browser dependency."""
import base64
from html.parser import HTMLParser
import json
import re


class Template(HTMLParser):
    def __init__(self):
        super().__init__()
        self.slides = []
        self.current = None
        self.script = None
        self.scripts = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'section' and 'slide' in attrs.get('class', '').split():
            self.current = {**attrs, 'roles': []}
            self.slides.append(self.current)
        if self.current is not None and attrs.get('data-role'):
            self.current['roles'].append(attrs['data-role'])
        if tag == 'script':
            self.script = attrs.get('id')
            if self.script:
                self.scripts[self.script] = ''

    def handle_endtag(self, tag):
        if tag == 'section':
            self.current = None
        if tag == 'script':
            self.script = None

    def handle_data(self, data):
        if self.script:
            self.scripts[self.script] += data


def validate_template(root, tokens):
    errors = []
    def check(condition, message):
        if not condition:
            errors.append('presentation template: ' + message)
    try:
        content = (root / 'templates/presentation.html').read_text()
        doc = Template()
        doc.feed(content)
        data = json.loads(doc.scripts['deck-data'])
        ids = [s.get('id') for s in doc.slides]
        check(bool(ids) and all(ids) and len(ids) == len(set(ids)), 'slide IDs must be unique and nonempty')
        groups = [s.get('data-group') for s in doc.slides]
        check(groups.count('main') > 0 and groups == ['main'] * groups.count('main') + ['appendix'] * groups.count('appendix'), 'main slides must precede appendix slides')
        for slide in doc.slides:
            check(slide['roles'].count('title') == 1 and slide['roles'].count('page') == 1, f'{slide.get("id")}: needs one title and page field')
        notes = data['slides']
        note_ids = [n['slideId'] for n in notes]
        check(len(note_ids) == len(set(note_ids)) and set(note_ids) == set(ids), 'notes must match slide IDs exactly, with no orphan notes')
        refs = data['references']
        ref_ids = [r['id'] for r in refs]
        check(len(ref_ids) == len(set(ref_ids)), 'source IDs must be unique')
        for ref in refs:
            check(bool(re.fullmatch(r'S[1-9]\d*', ref['id'])), 'source IDs must use S1, S2, ...')
            for key in ('title', 'date', 'url', 'kind', 'observation', 'supports', 'limit'):
                check(isinstance(ref.get(key), str), f'{ref["id"]}: missing source {key}')
            check(ref.get('url', '').startswith(('https://', 'http://')), 'source links must use HTTP(S)')
        for note in notes:
            check(isinstance(note['seconds'], (int, float)) and note['seconds'] >= 0, 'invalid timing budget')
            for key in ('notes', 'expand', 'qa', 'refs'):
                check(isinstance(note.get(key), list), f'{note["slideId"]}: missing {key} list')
            cited = set(note['refs']) | set(re.findall(r'\[(S\d+)\]', json.dumps(note)))
            check(cited <= set(ref_ids), f'{note["slideId"]}: unknown source reference')
        for key, value in tokens.items():
            found = re.search(r'--' + re.escape(key) + r'\s*:\s*(#[0-9a-fA-F]{6})', content)
            check(found is not None and found[1].lower() == value.lower(), f'palette differs for {key}')
        fonts = re.findall(r'url\(data:font/ttf;base64,([A-Za-z0-9+/=]+)\)', content)
        embedded = {base64.b64decode(f) for f in fonts}
        expected = {(root / f'assets/fonts/Lato-{weight}.ttf').read_bytes() for weight in ('Regular', 'Bold')}
        check(embedded == expected and len(fonts) == 2, 'embedded Lato files differ from licensed assets')
        check(doc.scripts.get('font-license', '').strip() == (root / 'assets/fonts/OFL.txt').read_text().strip(), 'embedded font license differs')
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append('presentation template: ' + str(error))
    return errors
