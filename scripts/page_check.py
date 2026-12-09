#!/usr/bin/env python3
"""page_check.py — skeleton and compare for portfolio page edits.

Subcommands
-----------
  skeleton <file> [out]
      Strip text-node content and mask JS string/number literals so that
      two skeletons can be diffed to verify structural stability.

  compare <before> <after> [--allow storefront_node] [--allow github_li]
                           [--allow need_changes] [--allow template_labels]
                           [--allow og_image_meta]
      Diff skeletons; exit 1 if any structural change is found.
      --allow storefront_node  permit the N-array storefront insertion (x:960,y:410,w:215)
                               and the matching P[3].ids extension
      --allow github_li        permit one new <li> in the Detection <ul>
      --allow need_changes     permit need:"ess"→need:"opt" for def, fw and fd
      --allow figures_row_ent  permit replacing the computed Enterprise figures-row slot
                               with a static string (D-4 Option C)
      --allow template_labels  permit edition/need label changes inside JS template literals
                               (Demo→Base Edition, Enterprise→Enterprise Edition, etc.)
      --allow resilience_note  permit the design-target <p class="note"> insertion in the
                               Resilience section (D-9)
      --allow og_image_meta    permit the five new OG/Twitter image meta elements:
                               og:image (URL update), og:image:width, og:image:height,
                               og:image:alt, twitter:image (URL update), twitter:image:alt
      Also runs `node --check` on each inline <script> block in <after>.
"""

import re
import sys
import os
import difflib
import subprocess
import tempfile


# ---------------------------------------------------------------------------
# File I/O
# ---------------------------------------------------------------------------

def _read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


# ---------------------------------------------------------------------------
# Skeleton: HTML lines
# ---------------------------------------------------------------------------

def _mask_text_nodes(line):
    """Replace text between > and < (or > and end-of-line) with · chars."""
    return re.sub(r'(?<=>)[^<]+(?=<|$)', lambda m: '·' * len(m.group()), line)


def _mask_aria_meta(line):
    """Mask aria-label and <meta content> attribute values."""
    line = re.sub(
        r'(aria-label=")([^"]*?)(")',
        lambda m: m.group(1) + '«MASKED»' + m.group(3),
        line,
    )
    line = re.sub(
        r'(<meta\b[^>]*?\bcontent=")([^"]*?)(")',
        lambda m: m.group(1) + '«MASKED»' + m.group(3),
        line,
    )
    return line


def _process_html_line(line):
    line = _mask_aria_meta(line)
    line = _mask_text_nodes(line)
    return line


# ---------------------------------------------------------------------------
# Skeleton: script lines
# ---------------------------------------------------------------------------

# String values for these property keys are kept verbatim so that changes to
# structural identity fields are detected rather than silently masked.
PRESERVE_KEYS = frozenset({'tag', 'id', 'c', 'need', 'pf'})


def _mask_js_strings(line):
    """Mask JS string literals; preserve values of structural keys and ids arrays."""
    out, i = [], 0
    in_ids = False
    bracket_depth = 0

    while i < len(line):
        ch = line[i]

        if ch == '[':
            if not in_ids:
                prefix = ''.join(out)
                if re.search(r'\bids:\s*$', prefix):
                    in_ids = True
                    bracket_depth = 1
            else:
                bracket_depth += 1
            out.append(ch)
            i += 1

        elif ch == ']' and in_ids:
            bracket_depth -= 1
            if bracket_depth == 0:
                in_ids = False
            out.append(ch)
            i += 1

        elif ch in ('"', "'"):
            q, j = ch, i + 1
            while j < len(line):
                if line[j] == '\\':
                    j += 2
                elif line[j] == q:
                    j += 1
                    break
                else:
                    j += 1
            raw = line[i:j]
            if in_ids:
                out.append(raw)
            else:
                prefix = ''.join(out)
                m = re.search(r'(\w+):\s*$', prefix)
                if m and m.group(1) in PRESERVE_KEYS:
                    out.append(raw)
                else:
                    out.append('«S»')
            i = j

        else:
            out.append(ch)
            i += 1

    return ''.join(out)


def _mask_js_numbers(line):
    """Mask numbers not immediately preceded by x:, y:, w:, or h:."""
    out, pos = [], 0
    for m in re.finditer(r'-?\d+(?:\.\d+)?', line):
        s = m.start()
        before = line[max(0, s - 2):s]
        is_geometry = len(before) == 2 and before in ('x:', 'y:', 'w:', 'h:')
        out.append(line[pos:s])
        out.append(m.group() if is_geometry else '«N»')
        pos = m.end()
    out.append(line[pos:])
    return ''.join(out)


def _process_script_line(line):
    line = _mask_js_strings(line)
    line = _mask_js_numbers(line)
    return line


# ---------------------------------------------------------------------------
# Skeleton: main
# ---------------------------------------------------------------------------

def build_skeleton(text):
    """Return a skeleton of the HTML text with content masked."""
    lines = text.splitlines(keepends=True)
    out = []
    in_script = False
    in_style = False

    for line in lines:
        if not in_script and not in_style:
            if re.search(r'<script\b', line, re.I):
                in_script = True
                out.append(_process_html_line(line))
                if re.search(r'</script>', line, re.I):
                    in_script = False
            elif re.search(r'<style\b', line, re.I):
                in_style = True
                out.append(line)
                if re.search(r'</style>', line, re.I):
                    in_style = False
            else:
                out.append(_process_html_line(line))
        elif in_script:
            out.append(_process_script_line(line))
            if re.search(r'</script>', line, re.I):
                in_script = False
        else:  # in_style
            out.append(line)
            if re.search(r'</style>', line, re.I):
                in_style = False

    return ''.join(out)


def cmd_skeleton(args):
    if not args:
        sys.exit('usage: page_check.py skeleton <file> [out]')
    skel = build_skeleton(_read(args[0]))
    if len(args) >= 2:
        with open(args[1], 'w', encoding='utf-8') as f:
            f.write(skel)
        print(f'skeleton written to {args[1]}')
    else:
        sys.stdout.write(skel)


# ---------------------------------------------------------------------------
# Compare
# ---------------------------------------------------------------------------

def _normalize(line):
    """Replace all masked markers with a uniform placeholder."""
    line = re.sub(r'«S»', '__M__', line)
    line = re.sub(r'«N»', '__M__', line)
    line = re.sub(r'«MASKED»', '__M__', line)
    line = re.sub(r'·+', '__M__', line)
    return line


def _is_masked_only(b, a):
    """Return True if lines differ only in masked content."""
    return _normalize(b) == _normalize(a)


# Nodes whose need field is approved to change from "ess" to "opt".
NEED_CHANGE_NODES = frozenset({'def', 'fw', 'fd'})


def _check_need_change_line(b, a, allows):
    """Return True if lines differ only by need:'ess'→need:'opt' for an approved node."""
    if 'need_changes' not in allows:
        return False
    for nid in NEED_CHANGE_NODES:
        if f'id:"{nid}"' in b:
            b_subst = b.replace('need:"ess"', 'need:"opt"')
            return _is_masked_only(b_subst, a)
    return False


def _check_figures_row_ent(b, a, allows):
    """Return True if the enterprise figures slot changed from computed expression to static."""
    if 'figures_row_ent' not in allows:
        return False
    return 'N.filter(n=>n.need' in b and 'N.filter' not in a


# Approved label substitutions inside JS template literals (applied to 'b').
_TEMPLATE_LABEL_SUBS = [
    ('Enterprise', 'Enterprise Edition'),
    ('Demo', 'Base Edition'),
    ('essentials', 'core'),
    ('optional', 'add-ons'),
    ('Essential', 'Core'),
    ('Optional', 'Add-on'),
]

# Approved text insertions present in 'a' but not 'b' (stripped from 'a' before comparison).
_TEMPLATE_LABEL_INSERTS = [' (lower bound)']


def _check_template_labels(b, a, allows):
    """Return True if lines differ only by approved edition/need label substitutions."""
    if 'template_labels' not in allows:
        return False
    b_subst = b
    for old, new in _TEMPLATE_LABEL_SUBS:
        b_subst = b_subst.replace(old, new)
    a_stripped = a
    for text in _TEMPLATE_LABEL_INSERTS:
        a_stripped = a_stripped.replace(text, '')
    return _is_masked_only(b_subst, a_stripped)


def _check_stor_ids_addition(b, a):
    """Return True if the only difference is adding 'stor' to an ids array."""
    for insert in (',"stor"', '"stor",'):
        if a.replace(insert, '', 1) == b:
            return True
    return False


def _check_storefront_insertion(lines):
    """Return True if lines look like the storefront node (x:960,y:410,w:215)."""
    joined = ''.join(lines)
    return 'x:960' in joined and 'y:410' in joined and 'w:215' in joined


def _check_github_li_insertion(lines):
    """Return True if lines are exactly one <li>...</li> element."""
    joined = ''.join(lines).strip()
    return bool(re.match(r'<li\b.*?>.*?</li>$', joined, re.S | re.I))


def _check_resilience_note_insertion(lines):
    """Return True if lines are the approved design-target <p class="note"> for Resilience D-9.

    In the skeleton, text nodes are masked; check structural markers instead:
    a <p class="note"> with exactly three <span class="mono"> children.
    """
    joined = ''.join(lines).strip()
    return (bool(re.match(r'<p\b[^>]*class="note"[^>]*>.*?</p>$', joined, re.S | re.I))
            and joined.count('<span class="mono">') == 3)


# Meta element patterns approved by --allow og_image_meta.  These are the new
# OG/Twitter image tags added to the Azure project page head block.  In the
# compressed skeleton, multiple tags share one physical line, so the check
# strips these inline sub-strings from the after-line and then verifies the
# result matches the before-line via _is_masked_only.
_OG_IMAGE_META_RE = re.compile(
    r'·?\s*<meta\s+(?:property="og:image:(?:width|height|alt)"|name="twitter:image:alt")[^>]*>',
)


def _check_og_image_meta(b, a, allows):
    """Return True if lines differ only by the approved OG/Twitter image meta insertions."""
    if 'og_image_meta' not in allows:
        return False
    a_stripped = _OG_IMAGE_META_RE.sub('', a)
    return _is_masked_only(b, a_stripped)


def _extract_scripts(text):
    """Yield inline <script> block content (skips src=... scripts)."""
    for m in re.finditer(r'<script(\b[^>]*)>(.*?)</script>', text, re.S | re.I):
        attrs = m.group(1)
        if 'src=' not in attrs:
            yield m.group(2)


def _node_check(script_text):
    """Run `node --check` on script_text. Returns (ok, error_msg)."""
    fd, fname = tempfile.mkstemp(suffix='.js')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write(script_text)
        r = subprocess.run(
            ['node', '--check', fname],
            capture_output=True, text=True,
        )
        return r.returncode == 0, r.stderr.strip()
    finally:
        try:
            os.unlink(fname)
        except OSError:
            pass


def cmd_compare(args):
    allows = set()
    files = []
    i = 0
    while i < len(args):
        if args[i] == '--allow' and i + 1 < len(args):
            allows.add(args[i + 1])
            i += 2
        else:
            files.append(args[i])
            i += 1

    if len(files) < 2:
        sys.exit('usage: page_check.py compare <before> <after> [--allow FLAG ...]')

    before_text = _read(files[0])
    after_text = _read(files[1])

    before_lines = build_skeleton(before_text).splitlines(keepends=True)
    after_lines = build_skeleton(after_text).splitlines(keepends=True)

    errors = []

    sm = difflib.SequenceMatcher(None, before_lines, after_lines, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue

        elif tag == 'replace':
            b_chunk = before_lines[i1:i2]
            a_chunk = after_lines[j1:j2]
            if len(b_chunk) != len(a_chunk):
                # Allow one <li> inserted within a replace block alongside other edits.
                if 'github_li' in allows and len(a_chunk) == len(b_chunk) + 1:
                    def _line_ok(b, a):
                        return (_is_masked_only(b, a)
                                or _check_need_change_line(b, a, allows)
                                or _check_figures_row_ent(b, a, allows)
                                or _check_template_labels(b, a, allows)
                                or ('storefront_node' in allows and _check_stor_ids_addition(b, a)))
                    for insert_at in range(len(b_chunk) + 1):
                        if not _check_github_li_insertion(a_chunk[insert_at:insert_at + 1]):
                            continue
                        a_rest = a_chunk[:insert_at] + a_chunk[insert_at + 1:]
                        if all(_line_ok(b, a) for b, a in zip(b_chunk, a_rest)):
                            break
                    else:
                        errors.append(
                            f'Line-count mismatch (structural) at before:{i1+1}–{i2} '
                            f'→ after:{j1+1}–{j2} '
                            f'({len(b_chunk)} → {len(a_chunk)} lines)'
                        )
                    continue
                errors.append(
                    f'Line-count mismatch (structural) at before:{i1+1}–{i2} '
                    f'→ after:{j1+1}–{j2} '
                    f'({len(b_chunk)} → {len(a_chunk)} lines)'
                )
                continue
            for idx, (b, a) in enumerate(zip(b_chunk, a_chunk)):
                if _is_masked_only(b, a):
                    continue
                if _check_need_change_line(b, a, allows):
                    continue
                if _check_figures_row_ent(b, a, allows):
                    continue
                if _check_template_labels(b, a, allows):
                    continue
                if 'storefront_node' in allows and _check_stor_ids_addition(b, a):
                    continue
                if _check_og_image_meta(b, a, allows):
                    continue
                errors.append(
                    f'Structural change at before line {i1+1+idx}:\n'
                    f'  before: {b.rstrip()}\n'
                    f'  after:  {a.rstrip()}'
                )

        elif tag == 'insert':
            inserted = after_lines[j1:j2]
            ok = False
            if 'storefront_node' in allows and _check_storefront_insertion(inserted):
                ok = True
            if 'github_li' in allows and _check_github_li_insertion(inserted):
                ok = True
            if 'resilience_note' in allows and _check_resilience_note_insertion(inserted):
                ok = True
            if not ok:
                snippet = ''.join(inserted[:5]).rstrip()
                errors.append(
                    f'Unexpected insertion at after line {j1+1}:\n{snippet}'
                )

        elif tag == 'delete':
            deleted = before_lines[i1:i2]
            snippet = ''.join(deleted[:5]).rstrip()
            errors.append(
                f'Unexpected deletion at before line {i1+1}:\n{snippet}'
            )

    # Syntax-check inline scripts in the after file
    for idx, script in enumerate(_extract_scripts(after_text), 1):
        ok, msg = _node_check(script)
        if not ok:
            errors.append(f'node --check failed on script block {idx}:\n{msg}')

    if errors:
        for e in errors:
            print('ERROR:', e, file=sys.stderr)
        sys.exit(1)

    print('OK: no structural changes detected')


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    if len(sys.argv) < 2:
        sys.exit('usage: page_check.py <skeleton|compare> ...')
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == 'skeleton':
        cmd_skeleton(rest)
    elif cmd == 'compare':
        cmd_compare(rest)
    else:
        sys.exit(f'unknown command: {cmd!r}')


if __name__ == '__main__':
    main()
