#!/usr/bin/env python3
"""Generate palette artifacts from the guide using only the standard library."""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = frozenset('canvas text heading muted accent-text accent-line accent-fill accent-surface accent-border secondary secondary-text secondary-fill secondary-border neutral-fill neutral-surface border on-dark'.split())
START = '<!-- style-tokens:start -->'
END = '<!-- style-tokens:end -->'
SCALE_START = '<!-- scale-tokens:start -->'
SCALE_END = '<!-- scale-tokens:end -->'
PREVIEW_START = '/* generated-tokens:start */'
PREVIEW_END = '/* generated-tokens:end */'


def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate token: {key}')
        result[key] = value
    return result


def read_block(start, end, root=ROOT):
    guide = (root / 'visual-style-guide.md').read_text(encoding='utf-8')
    if guide.count(start) != 1 or guide.count(end) != 1:
        raise ValueError(f'Expected exactly one {start} block')
    block = guide.split(start)[1].split(end)[0]
    match = re.fullmatch(r'\s*```json\s*\n(.*?)\n```\s*', block, re.S)
    if not match:
        raise ValueError('Canonical block must contain one fenced JSON object')
    return json.loads(match[1], object_pairs_hook=no_duplicates)


def load_scale(root=ROOT):
    """Typography, spacing, radius, and layout values; strings emitted as CSS custom properties."""
    scale = read_block(SCALE_START, SCALE_END, root)
    if not isinstance(scale, dict):
        raise ValueError('Scale block must be a JSON object')
    for key, value in scale.items():
        if not re.fullmatch(r'[a-z][a-z0-9-]*', key) or not isinstance(value, str) or not value or re.search(r'[;{}<>]', value):
            raise ValueError(f'Invalid scale token: {key}')
    return scale


def load_tokens(root=ROOT):
    tokens = read_block(START, END, root)
    if not isinstance(tokens, dict) or not REQUIRED <= tokens.keys():
        raise ValueError('Missing required palette keys')
    for key, value in tokens.items():
        if not re.fullmatch(r'[a-z][a-z0-9-]*', key) or not isinstance(value, str) or not re.fullmatch(r'#[0-9A-Fa-f]{6}', value):
            raise ValueError(f'Invalid color token: {key}')
    return tokens


def json_text(tokens, scale):
    return json.dumps({'_generated': 'Generated from visual-style-guide.md; do not edit.', 'tokens': tokens, 'scale': scale}, indent=2, ensure_ascii=False) + '\n'


def css_text(tokens, scale=None):
    values = {**tokens, **(scale or {})}
    return '/* Generated from visual-style-guide.md; do not edit. */\n:root {\n' + ''.join(f'  --{key}: {value};\n' for key, value in values.items()) + '}\n'


TEMPLATE_PALETTE = re.compile(r':root\{(?:--[a-z0-9-]+:#[0-9A-Fa-f]{6};)+')


def template_text(template, tokens):
    """Rewrite the presentation template's inline palette; its other variables stay."""
    if len(TEMPLATE_PALETTE.findall(template)) != 1:
        raise ValueError('Presentation template is missing a unique inline palette')
    palette = ':root{' + ''.join(f'--{key}:{value};' for key, value in tokens.items())
    return TEMPLATE_PALETTE.sub(lambda _: palette, template, count=1)


def preview_text(preview, tokens):
    if preview.count(PREVIEW_START) != 1 or preview.count(PREVIEW_END) != 1:
        raise ValueError('Standalone preview is missing unique palette markers')
    pattern = re.escape(PREVIEW_START) + '.*?' + re.escape(PREVIEW_END)
    palette = PREVIEW_START + '\n' + css_text(tokens) + PREVIEW_END
    preview = re.sub(pattern, lambda _: palette, preview, flags=re.S)
    for key, value in tokens.items():
        pattern = r'(<code>' + re.escape(key) + r'</code><span>)#[0-9A-Fa-f]{6}(</span>)'
        preview, count = re.subn(pattern, lambda m: m[1] + value + m[2], preview)
        if count != 1:
            raise ValueError(f'Expected one preview swatch for {key}')
    return preview


def main():
    try:
        tokens = load_tokens()
        scale = load_scale()
        path = ROOT / 'style-preview.html'
        preview = preview_text(path.read_text(encoding='utf-8'), tokens)
        template_path = ROOT / 'templates/presentation.html'
        template = template_text(template_path.read_text(encoding='utf-8'), tokens)
        (ROOT / 'tokens').mkdir(exist_ok=True)
        (ROOT / 'tokens/tokens.json').write_text(json_text(tokens, scale), encoding='utf-8')
        (ROOT / 'tokens/tokens.css').write_text(css_text(tokens, scale), encoding='utf-8')
        path.write_text(preview, encoding='utf-8')
        template_path.write_text(template, encoding='utf-8')
    except (OSError, ValueError) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1
    print(f'Generated {len(tokens)} colors and {len(scale)} scale values: JSON, CSS, preview, and template palette.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
