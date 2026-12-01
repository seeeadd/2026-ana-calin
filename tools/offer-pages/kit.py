"""Ana's page kit: pulls components out of her approved pages' real CSS (the registration page `index.html` + its
theme, the VIP page `vip/index.html` + its theme) into one file, `assets/ana-kit.css`, so a new page (the offer long
first) looks like them by construction instead of by imitation (Sean, Dec 2: "go to the code, it's in her own repo ...
make it repeatable").

How it works: every rule (top level or inside @media/@supports) whose selector matches a component's pattern is copied
in the source's own cascade order, so later overrides still win exactly as they do on the source page. :root tokens are
merged (later wins) and the @keyframes the copied rules use come along. Run from the repo root:
    python3 tools/offer-pages/kit.py
Add a component: one line in COMPONENTS (source, name, selector regex). Then use the same class names in the page.
"""
import re

SOURCES = {
    'reg': ('index.html', ['assets/wins.css', 'assets/registration-theme.css', 'assets/reg-mobile.css']),
    'vip': ('vip/index.html', ['assets/vip-theme.css', 'assets/vip-mobile.css']),
}
C = r'(^|[\s,>+~(])'          # a class starts the selector or follows a combinator
E = r'(?![\w-])'              # and ends there
# (source, component, regex the selector must match). Keep each pattern tight to its own class names: the two pages
# share some names with different meanings (.qa, .rail, .vh, .btn), so each name comes from one page only.
COMPONENTS = [
    ('reg', 'base type and layout', r'^\s*(html|body|h1|h2|h3|h[123] em|section|\.wrap(\.narrow)?|\.narrow|\.eyebrow|mark\.sk|\.head|\.tip|\.l)(\s*,\s*(html|body|h[123]|h[123] em|section|\.wrap|\.narrow|\.eyebrow|mark\.sk|\.head|\.tip|\.l))*\s*$'),
    ('reg', 'reveal on scroll', r'\[data-r\]'),
    ('reg', 'glass floating header + countdown', C + r'\.(fb|fb-[\w-]+|cdu|pbar|pb-[\w-]+)' + E),
    ('reg', 'buttons with the sunflower', C + r'\.(btn|sf-b|bt|bq|cta2|cta-outline)' + E),
    ('reg', 'phone buy bar', C + r'\.(mbar|mcd|mcd-t|mx)' + E),
    ('reg', 'notebook fit check', C + r'\.nb' + E),
    ('reg', 'closing ask', C + r'\.(recap|recap3|askt|ask-big|ask-b)' + E),
    ('reg', '$100 notes counted out', C + r'\.(trr|trr-[\w-]+)' + E),
    ('reg', 'signature that writes itself', C + r'\.hwg-cap' + E),
    ('reg', 'wins wall', C + r'\.(aw|aw-[\w-]+)' + E),
    ('reg', 'footer with the painted village', r'(^|[\s,])footer(\.has-vil)?' + E + r'|' + C + r'\.ft-vil' + E),
    ('vip', 'item bands + index rail', C + r'\.(vi|it|it\d|art|pa|dev|scrn2|rail-col|rail)' + E),
    ('vip', 'Zoom Q&A window', C + r'\.(qa|qa-[\w-]+)' + E),
    ('vip', 'WhatsApp chat', C + r'\.(wac|wac-[\w-]+)' + E),
    ('vip', 'table built row by row', C + r'\.cmp' + E),
    ('vip', 'order card, letter, price box, badge', C + r'\.(order|vb|lw|letter|bb|bdg-life)' + E),
    ('vip', 'questions', C + r'\.faqs' + E),
    ('vip', 'the week as one road', C + r'\.(vw|trk|stop|road|wko)' + E),
]
# VIP components keep the VIP page's own token values (on that page --pink is its blue, --sand and --psoft differ)
VIP_SCOPE = '.vi,.vw,.vb,.order,.qa,.wac,.cmp,.faqs,.lw'


def css_of(page, extra):
    s = open(page).read()
    c = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', s, re.S))
    if '/' not in page:   # a root-level page: its inline urls are relative to the root; the kit sits in /assets/
        c = re.sub(r'url\((["\']?)(?!\.\./|/|data:|https?:|#)', r'url(\1../', c)
    for e in extra:
        c += '\n' + open(e).read()
    return re.sub(r'/\*.*?\*/', '', c, flags=re.S)


def blocks(css):
    """Yield (wrapper, selector, body) for every rule in order; wrapper is '' or an @media/@supports prelude."""
    i, n = 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            return
        pre = css[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            depth += {'{': 1, '}': -1}.get(css[k], 0)
            k += 1
        body = css[j + 1:k - 1]
        if pre.startswith(('@media', '@supports', '@container')):
            for _, sel, b in blocks(body):
                yield pre, sel, b
        elif pre.startswith('@keyframes'):
            yield 'kf', pre.split()[1], body
        elif pre.startswith('@font-face'):
            yield 'ff', '', body
        elif pre.startswith('@'):
            pass
        else:
            yield '', pre, body
        i = k


out, roots, vroots, kfs, used, faces = [], {}, {}, {}, set(), []
for src, (page, extra) in SOURCES.items():
    css = css_of(page, extra)
    pats = [(name, re.compile(rx)) for s2, name, rx in COMPONENTS if s2 == src]
    for wrap, sel, body in blocks(css):
        if wrap == 'kf':
            kfs.setdefault(src, {})[sel] = body
            continue
        if wrap == 'ff':
            if src == 'reg' and body not in faces:
                faces.append(body)
            continue
        if sel.strip() == ':root' and not wrap:
            for d in body.split(';'):
                if ':' in d:
                    k, v = d.split(':', 1)
                    (roots if src == 'reg' else vroots)[k.strip()] = v.strip()
            continue
        if any(p.search(sel) for _, p in pats):
            out.append((wrap, sel.strip() + '{' + body.strip() + '}'))
            for a in re.findall(r'animation(?:-name)?\s*:([^;]*)', body):
                for w in re.findall(r'[a-zA-Z][\w-]*', a):
                    used.add((src, w))

lines = ['/* Ana\'s page kit, generated by tools/offer-pages/kit.py from index.html and vip/index.html. Do not edit: edit the',
         '   source pages or the COMPONENTS list, then run the script again. */',
         ':root{' + ';'.join(f'{k}:{v}' for k, v in roots.items()) + ';' + ';'.join(f'{k}:{v}' for k, v in vroots.items() if k not in roots) + '}',
         VIP_SCOPE + '{' + ';'.join(f'{k}:{v}' for k, v in vroots.items() if k in roots and roots[k] != v) + '}']
lines[2:2] = ['@font-face{' + f + '}' for f in faces]
for wrap, rule in out:
    lines.append(f'{wrap}{{{rule}}}' if wrap else rule)
seen = set()
for src, k in sorted(used):
    if k in kfs.get(src, {}) and k not in seen:
        seen.add(k); lines.append(f'@keyframes {k}{{{kfs[src][k]}}}')
open('assets/ana-kit.css', 'w').write('\n'.join(lines) + '\n')
print('assets/ana-kit.css:', len(out), 'rules,', len(roots) + len(vroots), 'tokens,', len(seen), 'keyframes,', len(faces), 'font faces')
