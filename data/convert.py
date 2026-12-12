#!/usr/bin/env python3
r"""MicroPython ToolBox · Markdown to JS converter

Converts a knowledge-base / example-library Markdown file into the JavaScript
file that index.html (and build.py) can read.

Usage
    python convert.py -k FILE.md [-l LANG]
    python convert.py -e FILE.md [-l LANG]

    -k  knowledge base    ->  KnowledgeBase.js
    -e  example library   ->  mpy_examples.js
    -l  language code     ->  inserted before ".js", e.g. en / zh_cn / zh_tw

    python convert.py -e mpy_examples.md -l en    ->  mpy_examples.en.js
    python convert.py -k KnowledgeBase.md         ->  KnowledgeBase.js

The result is always written to the CURRENT working directory, never next to
this script, so a mistyped command cannot overwrite the sources in data/ or
the copies in js/. Copy the output where you need it.

Markdown layout
    # Library name
    - name||...   - url||...   - version||...   - count||...   - date||...

    ## Category
    - question||answer||wrong 1||wrong 2          (knowledge base)
    - example name||source code                   (example library)

Escapes
    knowledge base : a backslash before Markdown punctuation is removed (\_ -> _)
    example library: \n \r \t \\ are restored to real characters, any other
                     backslash is kept unchanged
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

KB_BASE = 'KnowledgeBase'
EX_BASE = 'mpy_examples'

# Keys accepted on "- key||value" lines before the first "## category".
META_KEYS = {
    'name', 'url', 'version', 'count', 'date', 'author', 'source',
    'desc', 'description', 'title', 'homepage', 'license', 'lang', 'language',
}

MD_PUNCT = set('\\`*_{}[]()#+-.!|~<>')
CODE_ESC = {'n': '\n', 'r': '\r', 't': '\t', '\\': '\\'}


# ---------------------------------------------------------------- unescaping

def unescape_md(text: str) -> str:
    """Remove Markdown backslash escapes: \\_ -> _, \\[ -> [, \\\\ -> \\."""
    out = []
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == '\\' and i + 1 < n and text[i + 1] in MD_PUNCT:
            out.append(text[i + 1])
            i += 2
            continue
        out.append(ch)
        i += 1
    return ''.join(out)


def unescape_code(text: str) -> str:
    """Restore \\n \\r \\t \\\\ , keep every other backslash untouched."""
    out = []
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == '\\' and i + 1 < n and text[i + 1] in CODE_ESC:
            out.append(CODE_ESC[text[i + 1]])
            i += 2
            continue
        out.append(ch)
        i += 1
    return ''.join(out)


# ---------------------------------------------------------------- JS literal

def js(value) -> str:
    text = json.dumps(str(value), ensure_ascii=False)
    return text.replace('</', '<\\/')


def js_any(value) -> str:
    return json.dumps(value, ensure_ascii=False).replace('</', '<\\/')


# ---------------------------------------------------------------- parsing

def parse_md(path: Path, kind: str, notes: list) -> tuple:
    """Return (title, meta, groups). Each group is {'cat': str, 'items': [...]}."""
    text = path.read_text(encoding='utf-8-sig', errors='replace')
    title = ''
    meta: dict = {}
    groups: list = []
    cur = None

    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith('## '):
            cur = {'cat': line[3:].strip() or 'Category %d' % (len(groups) + 1), 'items': []}
            groups.append(cur)
            continue
        if line.startswith('# '):
            heading = line[2:].strip()
            if not title:
                title = heading
            elif heading != title:
                notes.append('line %d: extra top-level heading ignored: %s' % (lineno, heading))
            continue
        if not line.startswith('- '):
            notes.append('line %d: not a list item, skipped' % lineno)
            continue

        body = line[2:].strip()
        if '||' not in body:
            notes.append('line %d: no "||" separator, skipped' % lineno)
            continue

        head = body.split('||', 1)[0].strip()
        if cur is None and head.lower() in META_KEYS:
            meta[head.lower()] = body.split('||', 1)[1].strip()
            continue

        if cur is None:
            cur = {'cat': 'General', 'items': []}
            groups.append(cur)
            notes.append('line %d: item before any "## category", put into "General"' % lineno)

        if kind == 'kb':
            parts = [p.strip() for p in body.split('||')]
            question = unescape_md(parts[0])
            answer = unescape_md(parts[1]) if len(parts) > 1 else ''
            wrong = [unescape_md(p) for p in parts[2:] if p]
            if not question or not answer:
                notes.append('line %d: empty question or answer, skipped' % lineno)
                continue
            if len(wrong) < 1:
                notes.append('line %d: no wrong options, question kept' % lineno)
            cur['items'].append({'q': question, 'a': answer, 'w': wrong})
        else:
            name = unescape_md(head)
            code = unescape_code(body.split('||', 1)[1])
            if not name:
                notes.append('line %d: empty example name, skipped' % lineno)
                continue
            if not code.strip():
                notes.append('line %d: empty example code, kept' % lineno)
            cur['items'].append({'name': name, 'code': code})

    return title, meta, [g for g in groups if g['items']]


# ---------------------------------------------------------------- rendering

def make_header(source: Path, kind: str, summary: list) -> str:
    stamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    what = 'knowledge base' if kind == 'kb' else 'example library'
    lines = [
        '/* MicroPython ToolBox %s' % what,
        ' * Source    : %s' % source.name,
        ' * Converted : %s  (data/convert.py)' % stamp,
    ]
    lines += [' * %-10s: %s' % (k, v) for k, v in summary]
    lines += [
        ' *',
        ' * Copy to js/%s (or js/%s.<lang>.js for one language).' % (
            KB_BASE + '.js' if kind == 'kb' else EX_BASE + '.js',
            KB_BASE if kind == 'kb' else EX_BASE),
        ' * Layout  : window.%s' % ('QUIZ_DATA' if kind == 'kb' else 'MPY_EXAMPLES_DATA'),
        ' */',
    ]
    return '\n'.join(lines)


def render_examples(source: Path, title: str, meta: dict, groups: list) -> tuple:
    total = sum(len(g['items']) for g in groups)
    header = make_header(source, 'ex', [
        ('Library', title or meta.get('name') or '(unnamed)'),
        ('Version', meta.get('version', '1.0')),
        ('Groups', '%d categories / %d examples' % (len(groups), total)),
    ])
    out = [header, 'window.MPY_EXAMPLES_DATA = {',
           '  "format": "mpy-examples-v1",',
           '  "version": %s,' % js(meta.get('version') or '1.0')]
    if title or meta.get('name'):
        out.append('  "name": %s,' % js(title or meta.get('name')))
    out.append('  "groups": [')
    for g in groups:
        out.append('    { "cat": %s, "items": [' % js(g['cat']))
        for it in g['items']:
            out.append('      { "name": %s, "code": %s },' % (js(it['name']), js(it['code'])))
        out.append('    ] },')
    out.append('  ]')
    out.append('};')
    body = '\n'.join(out)
    # 最后一个 group 后面的逗号去掉，保持合法且整洁
    body = re.sub(r'\},(\s*\n\s*\]\s*\n\};)', r'}\1', body, count=1)
    return body + '\n', total, len(groups)


def render_kb(source: Path, title: str, meta: dict, groups: list) -> tuple:
    total = sum(len(g['items']) for g in groups)
    header = make_header(source, 'kb', [
        ('Library', meta.get('name') or title or '(unnamed)'),
        ('Version', meta.get('version', '1.0')),
        ('Categories', '%d  (questions: %d)' % (len(groups), total)),
    ])
    cats = [g['cat'] for g in groups]
    out = [header, 'window.QUIZ_DATA = {',
           '  "version": %s,' % js(meta.get('version') or '1.0'),
           '  "name": %s,' % js(meta.get('name') or title or 'Knowledge base')]
    if meta.get('url'):
        out.append('  "url": %s,' % js(meta['url']))
    out.append('  "categories": %s,' % js_any(cats))
    out.append('  "questions": [')
    for index, g in enumerate(groups):
        for it in g['items']:
            out.append('    [%d, %s, %s, %s],' % (index, js(it['q']), js(it['a']), js_any(it['w'])))
    out.append('  ]')
    out.append('};')
    body = '\n'.join(out)
    body = re.sub(r',(\s*\n\s*\]\s*\n\};)', r'\1', body, count=1)
    return body + '\n', total, len(groups)


# ---------------------------------------------------------------- CLI

class Parser(argparse.ArgumentParser):
    """Print the full help text whenever the command line is wrong."""

    def error(self, message):
        self.print_help(sys.stderr)
        sys.stderr.write('\nerror: %s\n' % message)
        raise SystemExit(2)


def build_parser() -> Parser:
    parser = Parser(
        prog='convert.py',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description='Convert a MicroPython ToolBox Markdown source into the JS file used by index.html.',
        epilog=(
            'examples\n'
            '  python convert.py -e mpy_examples.md              -> mpy_examples.js\n'
            '  python convert.py -e mpy_examples.md -l en       -> mpy_examples.en.js\n'
            '  python convert.py -k "bank 200.md" -l zh_cn      -> KnowledgeBase.zh_cn.js\n'
            '\n'
            'output is written to the current directory; copy it to js/ yourself.'
        ),
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-k', '--kb', action='store_true',
                       help='convert a knowledge base (output KnowledgeBase.js)')
    group.add_argument('-e', '--examples', action='store_true',
                       help='convert an example library (output mpy_examples.js)')
    parser.add_argument('-l', '--lang', metavar='CODE',
                        help='language code inserted before ".js" (en, zh_cn, ...)')
    parser.add_argument('file', metavar='FILE.md', help='Markdown file to convert')
    return parser


def human_size(size: int) -> str:
    if size >= 1024 * 1024:
        return '%.2f MB' % (size / (1024.0 * 1024.0))
    if size >= 1024:
        return '%.1f KB' % (size / 1024.0)
    return '%d B' % size


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    lang = (args.lang or '').strip()
    if args.lang is not None:
        if not lang:
            parser.error('language code is empty')
        if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_\-]*', lang):
            parser.error('invalid language code %r: use letters, digits, "_" or "-"' % args.lang)

    source = Path(args.file)
    if not source.is_file():
        parser.error('file not found: %s' % args.file)

    kind = 'kb' if args.kb else 'ex'
    base = KB_BASE if kind == 'kb' else EX_BASE
    out_name = '%s.%s.js' % (base, lang) if lang else '%s.js' % base
    target = Path.cwd() / out_name
    if target.resolve() == source.resolve():
        parser.error('output would overwrite the input file: %s' % target)

    notes: list = []
    title, meta, groups = parse_md(source, kind, notes)
    if not groups:
        sys.stderr.write('error: no "## category" with entries found in %s\n' % source)
        return 1

    if kind == 'kb':
        text, total, cats = render_kb(source, title, meta, groups)
    else:
        text, total, cats = render_examples(source, title, meta, groups)

    existed = target.exists()
    with open(target, 'w', encoding='utf-8', newline='\n') as handle:
        handle.write(text)

    unit = 'questions' if kind == 'kb' else 'examples'
    print('MicroPython ToolBox converter')
    print('  kind      : %s' % ('knowledge base' if kind == 'kb' else 'example library'))
    print('  input     : %s  (%s)' % (source.resolve(), human_size(source.stat().st_size)))
    print('  output    : %s  (%s)%s' % (target, human_size(target.stat().st_size),
                                       '  [overwrote existing file]' if existed else ''))
    print('  library   : %s' % (meta.get('name') or title or '(unnamed)'))
    print('  version   : %s' % (meta.get('version') or '1.0'))
    print('  categories: %d' % cats)
    print('  %-10s: %d' % (unit, total))
    if notes:
        print('  notes     : %d issue(s)' % len(notes))
        for note in notes[:10]:
            print('              - %s' % note)
        if len(notes) > 10:
            print('              - ... %d more' % (len(notes) - 10))
    print('')
    print('next: copy %s to js/%s' % (out_name, out_name))
    print('      (or keep it here and run build.py to embed it into ../index.html)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
