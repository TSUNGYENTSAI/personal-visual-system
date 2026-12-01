#!/usr/bin/env python3
"""Lightweight structural checks, not a browser or full HTML conformance checker."""
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import struct
import sys
from urllib.parse import unquote, urlsplit

sys.dont_write_bytecode = True
from generate_tokens import ROOT, load_tokens, load_scale, json_text, css_text, preview_text, template_text
from validate_template import validate_template

VOID = set('area base br col embed hr img input link meta param source track wbr'.split())


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = set()
        self.ids = set()
        self.links = []
        self.stack = []
        self.errors = []
        self.doctype = False
        self.lang = False
        self.viewport = False
        self.title_text = ''

    def handle_decl(self, decl):
        self.doctype = decl.lower() == 'doctype html'

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.add(tag)
        if tag == 'html':
            self.lang = bool(attrs.get('lang'))
        if tag == 'meta' and attrs.get('name') == 'viewport':
            self.viewport = True
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                self.errors.append(f'duplicate id: {attrs["id"]}')
            self.ids.add(attrs['id'])
        for attr in ('href', 'src'):
            if attrs.get(attr):
                self.links.append(attrs[attr])
        if tag == 'img' and not attrs.get('alt'):
            self.errors.append('image missing nonempty alt text')
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f'unbalanced closing tag: {tag}')
        else:
            self.stack.pop()

    def handle_data(self, data):
        if self.stack and self.stack[-1] == 'title':
            self.title_text += data


def main():
    errors = []
    def check(condition, message):
        if not condition:
            errors.append(message)

    required = ['visual-style-guide.md', 'README.md', 'README.zh-TW.md', 'AGENTS.md',
                'tokens/tokens.json', 'tokens/tokens.css', 'styles/base.css', 'styles/patterns.css',
                'style-preview.html', 'assets/fonts/Lato-Regular.ttf', 'assets/fonts/Lato-Bold.ttf', 'assets/fonts/OFL.txt']
    required += ['templates/presentation.html', 'templates/README.md']
    required += [f'examples/{name}.html' for name in ('article', 'presentation', 'diagram')]
    required += [f'assets/examples/{name}.png' for name in ('article', 'presentation', 'diagram')]
    for name in required:
        check((ROOT / name).is_file(), f'missing {name}')
    try:
        tokens = load_tokens()
        scale = load_scale()
        errors.extend(validate_template(ROOT, tokens))
        template = (ROOT / 'templates/presentation.html').read_text()
        check(template == template_text(template, tokens), 'presentation template palette differs from guide; regenerate')
        check((ROOT / 'tokens/tokens.json').read_text() == json_text(tokens, scale), 'generated JSON differs from guide; regenerate')
        check((ROOT / 'tokens/tokens.css').read_text() == css_text(tokens, scale), 'generated CSS differs from guide; regenerate')
        preview = (ROOT / 'style-preview.html').read_text()
        check(preview == preview_text(preview, tokens), 'standalone preview palette differs from guide; regenerate')
    except (OSError, ValueError) as error:
        errors.append(str(error))

    documents = {}
    for path in sorted(ROOT.rglob('*.html')):
        doc = Document()
        try:
            doc.feed(path.read_text(encoding='utf-8'))
            doc.close()
            documents[path.resolve()] = doc
            check(doc.doctype and {'html','head','title','body','main'} <= doc.tags, f'{path.name}: incomplete document structure')
            check(doc.lang and doc.viewport and doc.title_text.strip(), f'{path.name}: missing language, viewport, or title')
            check(not doc.stack, f'{path.name}: unclosed tags {doc.stack}')
            errors.extend(f'{path.name}: {error}' for error in doc.errors)
        except (OSError, ValueError) as error:
            errors.append(f'{path.name}: {error}')

    def check_link(source, link):
        url = urlsplit(link)
        if url.scheme or url.netloc:
            return
        target = (source.parent / unquote(url.path)).resolve() if url.path else source.resolve()
        try:
            target.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f'{source.name}: link escapes repository: {link}')
            return
        check(target.exists(), f'{source.name}: unresolved link {link}')
        if url.fragment and target in documents:
            check(unquote(url.fragment) in documents[target].ids, f'{source.name}: unknown HTML anchor {link}')

    for path, doc in documents.items():
        for link in doc.links:
            check_link(path, link)
        for link in re.findall(r'url\([\s\'"]*([^\)\'\"]+)', path.read_text()):
            check_link(path, link)
    for path in sorted(ROOT.rglob('*.css')):
        for link in re.findall(r'url\([\s\'"]*([^\)\'\"]+)', path.read_text()):
            check_link(path, link)
    for path in sorted(ROOT.rglob('*.md')):
        text = re.sub(r'```.*?```', '', path.read_text(), flags=re.S)
        for link in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)(?:\s+"[^"]*")?\)', text):
            check_link(path, link.strip('<>'))

    for name in ('article','presentation','diagram'):
        path = ROOT / f'assets/examples/{name}.png'
        if path.exists():
            data = path.read_bytes()
            check(data[:8] == b'\x89PNG\r\n\x1a\n' and len(data) > 1000, f'{path.name}: invalid or empty PNG')
            if len(data) >= 24:
                width, height = struct.unpack('>II', data[16:24])
                check(width >= 600 and height >= 300, f'{path.name}: preview unexpectedly small')
    for name in ('README.md', 'README.zh-TW.md'):
        path = ROOT / name
        if path.exists():
            content = path.read_text()
            for asset in ('article','presentation','diagram'):
                check(f'(assets/examples/{asset}.png)' in content, f'{name}: missing displayed {asset} image')
    if errors:
        print(f'FAIL: {len(errors)} issue(s)')
        for error in errors:
            print(f'  - {error}')
        return 1
    print(f'PASS: palette source and generated files, {len(documents)} HTML documents, local references, fonts, and three README images.')
    print('Manual review still required: visual quality, interactions, contrast, and screenshot freshness.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
