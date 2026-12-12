#!/usr/bin/env python3
"""MicroPython ToolBox builder - embed data into index.html.

Writes the example library, the knowledge base and the wasm kernel into the
marked regions of ../index.html, so the page keeps working as one self-contained
file (offline, file://, any static host).

Usage (paths are resolved from this file, so it runs from any directory):

    python3 data/build.py        interactive menu
    python3 data/build.py 0      update all
    python3 data/build.py 1      wasm only
    python3 data/build.py 2      examples only
    python3 data/build.py 3      knowledge base only

Sources:

    wasm       ../js/micropython.mjs + ../js/micropython.wasm
    examples   data/mpy_examples.js (zh), data/mpy_examples.en.js (en)
    knowledge  data/KnowledgeBase.js (zh), data/KnowledgeBase.en.js (en)

Every source is checked before it is used. A missing, unreadable or malformed
source is skipped with a warning and its region in index.html is left untouched,
so a broken file can never overwrite good data with garbage.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent          # data/ : this script and its sources
ROOT = HERE.parent                              # repository root: index.html, js/
HTML = ROOT / 'index.html'
MJS = ROOT / 'js' / 'micropython.mjs'
WASM = ROOT / 'js' / 'micropython.wasm'

EXAMPLES = {
    'zh': (HERE / 'mpy_examples.js', 'BUILTIN_SAMPLE_GROUPS'),
    'en': (HERE / 'mpy_examples.en.js', 'BUILTIN_SAMPLE_GROUPS_EN'),
}
KNOWLEDGE = {
    'zh': HERE / 'KnowledgeBase.js',
    'en': HERE / 'KnowledgeBase.en.js',
}

# Region markers inside index.html. Start strings are prefixes: the marker that
# is written into the page carries a short comment behind them.
KERNEL_MARK = ('<!-- BUILD:KERNEL:START', '<!-- BUILD:KERNEL:END -->')
EXAMPLE_MARK = {
    'zh': ('/* BUILD:EXAMPLES_ZH:START', '/* BUILD:EXAMPLES_ZH:END */'),
    'en': ('/* BUILD:EXAMPLES_EN:START', '/* BUILD:EXAMPLES_EN:END */'),
}
KB_MARK = {
    'zh': ('/* BUILD:KB_ZH:START', '/* BUILD:KB_ZH:END */'),
    'en': ('/* BUILD:KB_EN:START', '/* BUILD:KB_EN:END */'),
}
KB_CAT = {'zh': '内置题库', 'en': 'Built-in bank'}

# The browser never takes the Node branch, so import.meta.url is replaced.
PLACEHOLDER = '"http://localhost/micropython.mjs"'

# The MicroPython banner lives inside the wasm binary, e.g.
# "MicroPython v1.29.0-6.gc763859f35 on 2026-08-25".
VERSION_RE = re.compile(rb'MicroPython v(\d+\.\d+\.\d+[0-9A-Za-z.\-]*)')

MENU = """  0  Update all
  1  Update wasm              (js/micropython.mjs + js/micropython.wasm)
  2  Update examples          (data/mpy_examples.js, data/mpy_examples.en.js)
  3  Update knowledge base    (data/KnowledgeBase.js, data/KnowledgeBase.en.js)"""

CHANGED: list[str] = []      # regions rewritten during the current run
SKIPPED = 0                  # sources rejected during the current run


# --------------------------------------------------------------------- helpers

def log(msg: str) -> None:
    print(msg, flush=True)


def warn(msg: str) -> None:
    print('  ! ' + msg, flush=True)


def skip(msg: str) -> None:
    """A source was not usable: warn and count it."""
    global SKIPPED
    SKIPPED += 1
    warn(msg)


def read_text(path: Path) -> str:
    return path.read_text(encoding='utf-8')


def rel(path: Path) -> str:
    """Path relative to the repository root, e.g. data/KnowledgeBase.js."""
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.name


def human_size(n: int) -> str:
    if n >= 1048576:
        return '%.1f MB' % (n / 1048576.0)
    if n >= 1024:
        return '%.1f KB' % (n / 1024.0)
    return '%d B' % n


def atomic_write(path: Path, text: str) -> None:
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(text, encoding='utf-8')
    tmp.replace(path)


def js_str(value) -> str:
    """String -> JS literal. '</' is escaped so a string cannot close the script."""
    return json.dumps(str(value), ensure_ascii=False).replace('</', '<\\/')


# ------------------------------------------------------------------ region i/o

def region_pattern(start: str, end: str) -> re.Pattern:
    return re.compile(re.escape(start) + r'.*?' + re.escape(end), re.S)


def get_region(html: str, start: str, end: str) -> str:
    found = region_pattern(start, end).findall(html)
    if len(found) != 1:
        raise SystemExit('index.html: expected one "%s ... %s" block, found %d'
                         % (start, end, len(found)))
    return found[0]


def set_region(html: str, start: str, end: str, block: str) -> str:
    return region_pattern(start, end).sub(lambda _m: block, html, count=1)


def put_region(html: str, name: str, mark: tuple, block: str) -> str:
    """Write one region, but only when its text actually changes."""
    start, end = mark
    if get_region(html, start, end) == block:
        return html
    CHANGED.append(name)
    return set_region(html, start, end, block)


def header(start: str, parts: list) -> str:
    """One-line comment that opens a generated region."""
    return '%s build.py%s */' % (start, ''.join(' | ' + p for p in parts if p))


def strip_header(text: str) -> str:
    """Drop the leading /* ... */ comment of a region and keep the payload."""
    return re.sub(r'\A\s*/\*.*?\*/', '', text, count=1, flags=re.S)


# ------------------------------------------------------ JS object literal parser
# Sources are JS object literals (bare keys, single quotes), not JSON. This small
# parser understands objects, arrays, strings, numbers and true/false/null only,
# so the build needs no node/npm.

class JSParseError(ValueError):
    pass


class JSLiteral:
    __slots__ = ('s', 'i', 'n')

    def __init__(self, s: str, pos: int = 0):
        self.s, self.i, self.n = s, pos, len(s)

    def error(self, msg: str):
        raise JSParseError('%s (offset %d: %r)' % (msg, self.i, self.s[self.i:self.i + 30]))

    def ws(self) -> None:
        while self.i < self.n and self.s[self.i] in ' \t\r\n':
            self.i += 1

    def value(self):
        self.ws()
        if self.i >= self.n:
            self.error('unexpected end of input')
        ch = self.s[self.i]
        if ch == '{':
            return self.obj()
        if ch == '[':
            return self.arr()
        if ch in '"\'':
            return self.string()
        if ch == '`':
            self.error('template literals are not supported')
        if ch == '-' or ch.isdigit():
            return self.number()
        for word, val in (('true', True), ('false', False), ('null', None), ('undefined', None)):
            if self.s.startswith(word, self.i):
                self.i += len(word)
                return val
        self.error('unrecognised value')

    def number(self):
        start = self.i
        if self.s[self.i] == '-':
            self.i += 1
        while self.i < self.n and self.s[self.i] in '0123456789.eE+-xXabcdefABCDEF':
            self.i += 1
        raw = self.s[start:self.i]
        try:
            return int(raw, 0) if ('x' in raw.lower() or raw.lstrip('-').isdigit()) else float(raw)
        except ValueError:
            self.error('bad number %r' % raw)

    def string(self) -> str:
        quote = self.s[self.i]
        self.i += 1
        out = []
        while True:
            if self.i >= self.n:
                self.error('unterminated string')
            ch = self.s[self.i]
            if ch == quote:
                self.i += 1
                return ''.join(out)
            if ch != '\\':
                out.append(ch)
                self.i += 1
                continue
            self.i += 1
            if self.i >= self.n:
                self.error('unfinished escape')
            esc = self.s[self.i]
            self.i += 1
            simple = {'n': '\n', 'r': '\r', 't': '\t', 'b': '\b', 'f': '\f', 'v': '\v',
                      '0': '\0', '\\': '\\', '/': '/', "'": "'", '"': '"', '\n': ''}
            if esc in simple:
                out.append(simple[esc])
            elif esc == 'x':
                out.append(chr(int(self.s[self.i:self.i + 2], 16)))
                self.i += 2
            elif esc == 'u':
                if self.s[self.i] == '{':
                    end = self.s.index('}', self.i)
                    out.append(chr(int(self.s[self.i + 1:end], 16)))
                    self.i = end + 1
                else:
                    out.append(chr(int(self.s[self.i:self.i + 4], 16)))
                    self.i += 4
            else:
                out.append(esc)
        return ''.join(out)

    def arr(self) -> list:
        self.i += 1                              # [
        items = []
        while True:
            self.ws()
            if self.i >= self.n:
                self.error('unterminated array')
            if self.s[self.i] == ']':
                self.i += 1
                return items
            items.append(self.value())
            self.ws()
            if self.i < self.n and self.s[self.i] == ',':
                self.i += 1
            elif self.i < self.n and self.s[self.i] == ']':
                continue
            else:
                self.error('array needs , or ]')

    def obj(self) -> dict:
        self.i += 1                              # {
        out = {}
        while True:
            self.ws()
            if self.i >= self.n:
                self.error('unterminated object')
            if self.s[self.i] == '}':
                self.i += 1
                return out
            if self.s[self.i] in '"\'':
                key = self.string()
            else:
                start = self.i
                while self.i < self.n and (self.s[self.i].isalnum() or self.s[self.i] in '_$'):
                    self.i += 1
                key = self.s[start:self.i]
                if not key:
                    self.error('unrecognised key')
            self.ws()
            if self.i >= self.n or self.s[self.i] != ':':
                self.error('missing : after key')
            self.i += 1
            out[key] = self.value()
            self.ws()
            if self.i < self.n and self.s[self.i] == ',':
                self.i += 1
            elif self.i < self.n and self.s[self.i] == '}':
                continue
            else:
                self.error('object needs , or }')


def load_object(path: Path, var: str) -> dict | None:
    """Read `window.<var> = {...}` from a source file; None when unusable."""
    if not path.is_file():
        skip('missing %s, skipped' % rel(path))
        return None
    text = read_text(path)
    m = re.search(r'^\s*window\.%s\s*=\s*\{' % re.escape(var), text, re.M)
    if not m:
        skip('%s has no window.%s, skipped' % (rel(path), var))
        return None
    try:
        data = JSLiteral(text, m.end() - 1).value()
    except (JSParseError, IndexError, ValueError) as exc:
        skip('%s cannot be parsed, skipped: %s' % (rel(path), exc))
        return None
    if not isinstance(data, dict):
        skip('%s is not an object, skipped' % rel(path))
        return None
    return data


# --------------------------------------------------------------- data validity

def valid_groups(data: dict) -> list | None:
    """Keep well-formed groups/items only; None when nothing usable is left."""
    groups = []
    for group in data.get('groups') or []:
        if not isinstance(group, dict):
            continue
        cat = group.get('cat')
        if not isinstance(cat, str) or not cat.strip():
            continue
        items = []
        for item in group.get('items') or []:
            if not isinstance(item, dict):
                continue
            name, code = item.get('name'), item.get('code')
            if isinstance(name, str) and name.strip() and isinstance(code, str) and code.strip():
                items.append({'name': name, 'code': code})
        if items:
            groups.append({'cat': cat, 'items': items})
    return groups or None


def valid_questions(data: dict) -> list | None:
    """Keep `[stem, answer, [options]]` only; None when nothing usable is left."""
    out = []
    for q in data.get('questions') or []:
        if not isinstance(q, (list, tuple)) or len(q) < 3:
            continue
        stem, answer = q[1], q[2]
        options = q[3] if len(q) > 3 else []
        if not isinstance(stem, str) or not stem.strip():
            continue
        if not isinstance(answer, str) or not answer.strip():
            continue
        if not isinstance(options, (list, tuple)):
            continue
        options = [o for o in options if isinstance(o, str) and o.strip()]
        if options:
            out.append([stem, answer, options])
    return out or None


# -------------------------------------------------------------------- renderers

def render_groups(const: str, groups: list) -> str:
    lines = ['const %s = [' % const]
    for group in groups:
        lines.append('  { cat: %s, items: [' % js_str(group['cat']))
        for item in group['items']:
            lines.append('    { name: %s, code: %s },' % (js_str(item['name']), js_str(item['code'])))
        lines.append('  ] },')
    lines.append('];')
    return '\n'.join(lines).replace(',\n];', '\n];')      # drop the last comma


def render_kb(key: str, name: str, version: str, questions: list, comma: bool) -> str:
    """Built-in bank: one category, so every question keeps category index 0."""
    lines = ['  %s: {' % key,
             '    version: %s, name: %s, categories: [%s],'
             % (js_str(version), js_str(name), js_str(KB_CAT[key])),
             '    questions: [']
    for stem, answer, options in questions:
        lines.append('    [0,%s,%s,[%s]],'
                     % (js_str(stem), js_str(answer), ', '.join(js_str(o) for o in options)))
    lines.append('    ]')
    lines.append('  }' + (',' if comma else ''))
    return '\n'.join(lines)


def build_kernel() -> tuple[str, str, str] | None:
    """mjs (ESM syntax removed) + wasm (base64) -> one classic script."""
    if not (MJS.is_file() and WASM.is_file()):
        skip('missing js/micropython.mjs or js/micropython.wasm, skipped')
        return None
    mjs = read_text(MJS)
    if mjs.count('export default _createMicroPythonModule;') != 1:
        skip('js/micropython.mjs has an unexpected layout (export default anchor), skipped')
        return None
    if mjs.count('export async function loadMicroPython(') != 1:
        skip('js/micropython.mjs has an unexpected layout (loadMicroPython anchor), skipped')
        return None
    raw = WASM.read_bytes()
    wasm = base64.b64encode(raw).decode('ascii')
    found = VERSION_RE.search(raw)
    version = found.group(1).decode('ascii', 'ignore') if found else ''
    mod = mjs.replace('import.meta.url', PLACEHOLDER)
    mod = mod.replace('export default _createMicroPythonModule;', 'var __mpDefault = _createMicroPythonModule;')
    mod = mod.replace('export async function loadMicroPython(', 'async function loadMicroPython(')
    # The mjs top level awaits `import("node:module")`, so it needs an async wrapper.
    bundle = ('(async function(){\n' + mod + '\n'
              + 'globalThis.__MP_BUNDLE__ = { default: __mpDefault, '
              + 'loadMicroPython: loadMicroPython, wasmBase64: ' + repr(wasm) + ' };\n'
              + '})().catch(function(e){ globalThis.__MP_BUNDLE_ERR__ = String(e); });\n')
    return bundle, hashlib.sha256(bundle.encode('utf-8')).hexdigest(), version


# --------------------------------------------------------------------- updaters

def update_wasm(html: str) -> str:
    log('[1] Wasm')
    built = build_kernel()
    if not built:
        return html
    bundle, sha, version = built
    size = len(bundle)

    stamp = time.strftime('%Y-%m-%d %H:%M')
    prev = re.search(r'data-sha="([0-9a-f]+)"\s+data-built="([^"]*)"', html)
    if prev and prev.group(1) == sha[:12]:
        stamp = prev.group(2)            # same kernel: keep the original build time

    enc = ''
    body = bundle
    if '</script' in bundle or '<!--' in bundle:
        body = base64.b64encode(bundle.encode('utf-8')).decode('ascii')
        enc = 'b64'
        warn('kernel source contains </script or <!--, stored as base64 (+33% size)')

    log('    %s   sha256 %s   %s'
        % (human_size(size), sha[:8], 'v' + version if version else '(version unknown)'))
    block = ('<!-- BUILD:KERNEL:START -->\n'
             '<script type="text/plain" id="mpKernelBundle" data-ver="%s" data-sha="%s"'
             ' data-built="%s" data-enc="%s">%s</script>\n'
             '<!-- BUILD:KERNEL:END -->' % (version, sha[:12], stamp, enc, body))
    return put_region(html, 'wasm', KERNEL_MARK, block)


def update_examples(html: str) -> str:
    log('[2] Examples')
    for lang in ('zh', 'en'):
        path, const = EXAMPLES[lang]
        data = load_object(path, 'MPY_EXAMPLES_DATA')
        if not data:
            continue
        groups = valid_groups(data)
        if not groups:
            skip('%s has no usable example, index.html kept as is' % rel(path))
            continue
        version = str(data.get('version') or '')
        count = sum(len(g['items']) for g in groups)
        log('    %-3s %d categories / %d examples   (%s%s)'
            % (lang, len(groups), count, rel(path), ', v' + version if version else ''))
        block = '%s\n%s\n%s' % (
            header(EXAMPLE_MARK[lang][0],
                   ['v' + version if version else '',
                    '%d categories / %d examples' % (len(groups), count)]),
            render_groups(const, groups), EXAMPLE_MARK[lang][1])
        html = put_region(html, 'examples ' + lang, EXAMPLE_MARK[lang], block)
    return html


def update_kb(html: str) -> str:
    log('[3] Knowledge base')
    for lang in ('zh', 'en'):
        path = KNOWLEDGE[lang]
        data = load_object(path, 'QUIZ_DATA')
        if not data:
            continue
        questions = valid_questions(data)
        if not questions:
            skip('%s has no usable question, index.html kept as is' % rel(path))
            continue
        version = str(data.get('version') or '')
        name = str(data.get('name') or KB_CAT[lang])
        log('    %-3s %d questions   (%s%s)'
            % (lang, len(questions), rel(path), ', v' + version if version else ''))
        block = '%s\n%s\n%s' % (
            header(KB_MARK[lang][0],
                   ['v' + version if version else '', '%d questions' % len(questions)]),
            render_kb(lang, name, version, questions, lang == 'zh'), KB_MARK[lang][1])
        html = put_region(html, 'knowledge ' + lang, KB_MARK[lang], block)
    return html


# ---------------------------------------------------------------- read current

def read_kernel(html: str) -> dict | None:
    m = re.search(r'<script\b[^>]*id="mpKernelBundle"[^>]*>', html)
    if not m:
        return None
    attrs = dict(re.findall(r'(data-[\w-]+)="([^"]*)"', m.group(0)))
    end = html.find('</script>', m.end())
    body = html[m.end():end] if end >= 0 else ''
    size = int(len(body) * 3 / 4) if attrs.get('data-enc') == 'b64' else len(body)
    return {'version': attrs.get('data-ver', ''), 'sha': attrs.get('data-sha', ''),
            'built': attrs.get('data-built', ''), 'size': size}


def read_examples(html: str) -> dict:
    """Counts and version of the examples embedded right now, per language."""
    out = {}
    for lang, mark in EXAMPLE_MARK.items():
        try:
            text = get_region(html, *mark)
        except SystemExit:
            continue
        body = strip_header(text)
        i = body.find('[')
        if i < 0:
            continue
        try:
            groups = JSLiteral(body, i).value()
        except (JSParseError, IndexError, ValueError):
            continue
        if not isinstance(groups, list):
            continue
        count = sum(len(g.get('items') or []) for g in groups if isinstance(g, dict))
        m = re.search(r'\|\s*v([\d.]+)\s*\|', text)
        out[lang] = {'groups': len(groups), 'items': count,
                     'version': m.group(1) if m else ''}
    return out


def read_kb(html: str) -> dict:
    out = {}
    for lang, mark in KB_MARK.items():
        try:
            text = get_region(html, *mark)
        except SystemExit:
            continue
        body = strip_header(text)
        i = body.find('{')
        if i < 0:
            continue
        try:
            bank = JSLiteral(body, i).value()
        except (JSParseError, IndexError, ValueError):
            continue
        if not isinstance(bank, dict):
            continue
        out[lang] = {'questions': len(bank.get('questions') or []),
                     'version': str(bank.get('version') or ''),
                     'name': str(bank.get('name') or '')}
    return out


def status_row(label: str, value: str) -> None:
    log('    ' + label.ljust(10) + value)


def show_status(html: str) -> None:
    """What index.html holds right now, followed by the menu."""
    log('MicroPython ToolBox builder')
    log('  Copy the wasm kernel, the example library and the knowledge base into index.html,')
    log('  so the page runs as a single file.')
    log('')
    log('  In index.html now:')

    kernel = read_kernel(html)
    if kernel:
        # the full string carries a git suffix (1.29.0-6.gc763859f35); show the release
        short = kernel['version'].split('-')[0]
        status_row('wasm', '%-10s %-9s sha256 %-8s built %s'
                   % ('v' + short if short else '-', human_size(kernel['size']),
                      kernel['sha'][:8] or '-', kernel['built'] or '-'))
    else:
        status_row('wasm', '(not embedded)')

    examples = read_examples(html)
    if not examples:
        status_row('examples', '(not embedded)')
    for i, lang in enumerate(l for l in ('zh', 'en') if l in examples):
        info = examples[lang]
        status_row('examples' if i == 0 else '',
                   '%-3s %d categories / %d examples%s'
                   % (lang, info['groups'], info['items'],
                      '   v' + info['version'] if info['version'] else ''))

    kb = read_kb(html)
    if not kb:
        status_row('knowledge', '(not embedded)')
    for i, lang in enumerate(l for l in ('zh', 'en') if l in kb):
        info = kb[lang]
        status_row('knowledge' if i == 0 else '',
                   '%-3s %d questions   %s'
                   % (lang, info['questions'],
                      '   '.join(x for x in ('v' + info['version'] if info['version'] else '',
                                             info['name']) if x)))

    log('')
    log(MENU)


# ------------------------------------------------------------------------ main

def run(choice: str, html: str) -> str:
    global SKIPPED
    SKIPPED = 0
    if choice in ('0', '1'):
        html = update_wasm(html)
    if choice in ('0', '2'):
        html = update_examples(html)
    if choice in ('0', '3'):
        html = update_kb(html)
    return html


def save(html: str) -> None:
    """Write index.html when a region changed, and say what happened."""
    log('')
    if not CHANGED:
        log('nothing to do - %d source(s) skipped, index.html left as is' % SKIPPED
            if SKIPPED else 'nothing to do - index.html already holds this data')
        return
    before = HTML.stat().st_size
    after = len(html.encode('utf-8'))
    atomic_write(HTML, html)
    log('index.html  %s -> %s  (%+d B), updated: %s'
        % (human_size(before), human_size(after), after - before, ', '.join(CHANGED)))
    log('reload the page to see the new data.')


def main() -> None:
    parser = argparse.ArgumentParser(
        description='MicroPython ToolBox builder - embed the wasm kernel, the example '
                    'library and the knowledge base into ../index.html.',
        epilog='run without arguments to get the interactive menu')
    parser.add_argument('action', nargs='?', choices=['0', '1', '2', '3'],
                        help='0=all, 1=wasm, 2=examples, 3=knowledge base')
    args = parser.parse_args()

    if not HTML.is_file():
        raise SystemExit('index.html not found: %s' % HTML)
    html = read_text(HTML)

    if args.action is not None:
        CHANGED.clear()
        html = run(args.action, html)
        save(html)
        return

    show_status(html)
    while True:
        try:
            answer = input('Choice [0-3, q=quit]: ').strip().lower()
        except (EOFError, KeyboardInterrupt):
            log('')
            return
        if answer in ('q', 'quit', 'exit'):
            return
        if answer == '':
            log('')
            log(MENU)
            continue
        if answer not in ('0', '1', '2', '3'):
            warn('please enter 0 / 1 / 2 / 3, or q to quit')
            continue
        CHANGED.clear()
        try:
            html = run(answer, html)
            save(html)
        except SystemExit:
            raise
        except Exception as exc:                 # one failed item must not end the menu
            warn('update failed: %s' % exc)
        log('')
        log(MENU)


if __name__ == '__main__':
    sys.exit(main())
