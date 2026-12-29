#!/usr/bin/env python3
"""Build a single-file 3D review page from CAD exports and a review config.

Usage:
    python3 build_review.py <review.json> <out.html> [--template FILE] [--three-base URL]

The config (see references/visual-review.md) names one or more models (a 3MF
assembly export, or a list / folder of STL files, one per part) and describes
the review: chapters, steps, annotations, requirements. The script packs the
geometry, checks the config, and writes one HTML page that opens in a browser.

Re-run it after every CAD export. Nothing in the template needs editing.
Standard library only.
"""
import sys, os, re, json, gzip, base64, struct, math, hashlib, zipfile, glob, argparse
import xml.etree.ElementTree as ET

NS = '{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'
UNIT_MM = {'micron': 0.001, 'millimeter': 1.0, 'centimeter': 10.0, 'meter': 1000.0,
           'inch': 25.4, 'foot': 304.8}
EDGE_COS = math.cos(math.radians(28))
PALETTE = ['#a9b3c0', '#e2782f', '#2a9d8f', '#8b6fd0', '#f0bf2c', '#d64545', '#5a9bd4',
           '#c05fa8', '#6aa84f', '#b08968', '#4f6d7a', '#e8a23a']
LOOKS = {'plastic', 'board', 'metal', 'steel', 'brass', 'rubber', 'wrap', 'mesh', 'glass'}
STATUSES = {'verified', 'not checked', 'needs test', 'needs test print', 'failed', 'open'}
NOTE_TYPES = {'callout', 'pin', 'dimension', 'region', 'arrow'}

warnings, errors = [], []


def warn(msg):
    warnings.append(msg)


def fail(msg):
    errors.append(msg)


# ---------- reading geometry ----------

def apply_tf(v, m):
    if m is None:
        return v
    x, y, z = v
    return (x * m[0] + y * m[3] + z * m[6] + m[9],
            x * m[1] + y * m[4] + z * m[7] + m[10],
            x * m[2] + y * m[5] + z * m[8] + m[11])


def mul_tf(a, b):
    """Apply a, then b (3MF row-vector convention)."""
    if a is None:
        return b
    if b is None:
        return a
    out = [0.0] * 12
    for r in range(3):
        for c in range(3):
            out[r * 3 + c] = sum(a[r * 3 + k] * b[k * 3 + c] for k in range(3))
    for c in range(3):
        out[9 + c] = sum(a[9 + k] * b[k * 3 + c] for k in range(3)) + b[9 + c]
    return out


def parse_tf(s):
    if not s:
        return None
    m = [float(x) for x in s.split()]
    return m if len(m) == 12 else None


def read_3mf(path):
    """Return [(name, verts, tris)] in mm, with build and component transforms applied."""
    objects, build = {}, []
    with zipfile.ZipFile(path) as z:
        model_name = next((n for n in z.namelist() if n.lower().endswith('3dmodel.model')), None)
        if model_name is None:
            raise ValueError('no 3dmodel.model inside ' + path)
        unit = 1.0
        cur = None
        for ev, el in ET.iterparse(z.open(model_name), events=('start', 'end')):
            if ev == 'start':
                if el.tag == NS + 'model':
                    unit = UNIT_MM.get(el.get('unit', 'millimeter'), 1.0)
                elif el.tag == NS + 'object':
                    cur = {'id': el.get('id'), 'name': el.get('name'), 'verts': [], 'tris': [], 'comps': []}
            else:
                if el.tag == NS + 'vertex' and cur is not None:
                    cur['verts'].append((float(el.get('x')) * unit, float(el.get('y')) * unit, float(el.get('z')) * unit))
                    el.clear()
                elif el.tag == NS + 'triangle' and cur is not None:
                    cur['tris'].append((int(el.get('v1')), int(el.get('v2')), int(el.get('v3'))))
                    el.clear()
                elif el.tag == NS + 'component' and cur is not None:
                    tf = parse_tf(el.get('transform'))
                    if tf:
                        tf = tf[:9] + [t * unit for t in tf[9:]]
                    cur['comps'].append((el.get('objectid'), tf))
                elif el.tag == NS + 'object' and cur is not None:
                    objects[cur['id']] = cur
                    cur = None
                    el.clear()
                elif el.tag == NS + 'item':
                    tf = parse_tf(el.get('transform'))
                    if tf:
                        tf = tf[:9] + [t * unit for t in tf[9:]]
                    build.append((el.get('objectid'), tf))
    out = []

    def emit(oid, tf, label, depth=0):
        o = objects.get(oid)
        if o is None or depth > 8:
            return
        name = o['name'] or label or ('Object ' + str(oid))
        if o['verts'] and o['tris']:
            out.append((name, [apply_tf(v, tf) for v in o['verts']], o['tris']))
        for cid, ctf in o['comps']:
            emit(cid, mul_tf(ctf, tf), name, depth + 1)

    if build:
        for oid, tf in build:
            emit(oid, tf, None)
    else:
        for oid in objects:
            emit(oid, None, None)
    return out


def read_stl(path):
    name = os.path.splitext(os.path.basename(path))[0]
    data = open(path, 'rb').read()
    verts, tris = [], []
    n = struct.unpack('<I', data[80:84])[0] if len(data) >= 84 else 0
    if len(data) == 84 + n * 50 and n > 0:
        off = 84
        for _ in range(n):
            f = struct.unpack('<12f', data[off:off + 48])
            base = len(verts)
            verts += [f[3:6], f[6:9], f[9:12]]
            tris.append((base, base + 1, base + 2))
            off += 50
    else:
        nums = re.findall(rb'vertex\s+(\S+)\s+(\S+)\s+(\S+)', data)
        for i in range(0, len(nums) - 2, 3):
            base = len(verts)
            verts += [tuple(float(x) for x in nums[i + k]) for k in range(3)]
            tris.append((base, base + 1, base + 2))
    return [(name, verts, tris)]


def read_model(source, base_dir):
    paths = []
    if isinstance(source, dict) and 'dir' in source:
        d = os.path.join(base_dir, source['dir'])
        paths = sorted(glob.glob(os.path.join(d, '*.stl')) + glob.glob(os.path.join(d, '*.STL')) + glob.glob(os.path.join(d, '*.3mf')))
    elif isinstance(source, list):
        paths = [os.path.join(base_dir, p) for p in source]
    else:
        paths = [os.path.join(base_dir, source)]
    parts = []
    for p in paths:
        if not os.path.exists(p):
            fail('model file not found: ' + p)
            continue
        parts += read_3mf(p) if p.lower().endswith('.3mf') else read_stl(p)
    seen = {}
    named = []
    for name, v, t in parts:
        k = seen.get(name, 0) + 1
        seen[name] = k
        named.append((name if k == 1 else '%s (%d)' % (name, k), v, t))
    return named


# ---------- packing ----------

def pad(blob):
    while len(blob) % 4:
        blob.append(0)
    return len(blob)


def pack_part(name, verts, tris, blob, center, scale):
    q, remap, index = [], [], {}
    for v in verts:
        key = tuple(max(-32767, min(32767, round((v[k] - center[k]) / scale))) for k in range(3))
        i = index.get(key)
        if i is None:
            i = index[key] = len(q)
            q.append(key)
        remap.append(i)
    faces, normals = [], []
    for a, b, c in tris:
        a, b, c = remap[a], remap[b], remap[c]
        if a == b or b == c or a == c:
            continue
        pa, pb, pc = q[a], q[b], q[c]
        ux, uy, uz = pb[0] - pa[0], pb[1] - pa[1], pb[2] - pa[2]
        vx, vy, vz = pc[0] - pa[0], pc[1] - pa[1], pc[2] - pa[2]
        nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        ln = math.sqrt(nx * nx + ny * ny + nz * nz)
        if ln == 0:
            continue
        faces.append((a, b, c))
        normals.append((nx / ln, ny / ln, nz / ln))
    edges = {}
    for fi, (a, b, c) in enumerate(faces):
        for e in ((a, b), (b, c), (c, a)):
            edges.setdefault(e if e[0] < e[1] else (e[1], e[0]), []).append(fi)
    sharp = []
    for (a, b), fl in edges.items():
        if len(fl) != 2:
            sharp.append((a, b))
        else:
            n1, n2 = normals[fl[0]], normals[fl[1]]
            if n1[0] * n2[0] + n1[1] * n2[1] + n1[2] * n2[2] < EDGE_COS:
                sharp.append((a, b))
    idx32 = len(q) > 65535
    voff = pad(blob)
    blob += struct.pack('<%dh' % (len(q) * 3), *[c for p in q for c in p])
    ioff = pad(blob)
    flat = [i for f in faces for i in f]
    blob += struct.pack('<%d%s' % (len(flat), 'I' if idx32 else 'H'), *flat)
    eoff = pad(blob)
    ev = [c for a, b in sharp for p in (q[a], q[b]) for c in p]
    blob += struct.pack('<%dh' % len(ev), *ev)
    xs = [[p[k] * scale + center[k] for p in q] for k in range(3)] if q else [[0], [0], [0]]
    digest = hashlib.sha1(struct.pack('<%dh' % (len(q) * 3), *[c for p in sorted(q) for c in p])).hexdigest()[:12]
    return {'name': name, 'voff': voff, 'vcount': len(q), 'ioff': ioff, 'icount': len(flat), 'idx32': idx32,
            'eoff': eoff, 'ecount': len(sharp), 'hash': digest,
            'min': [round(min(x), 3) for x in xs], 'max': [round(max(x), 3) for x in xs]}


# ---------- config checks ----------

def rx(pattern, where):
    try:
        return re.compile(pattern)
    except re.error as e:
        fail('%s: bad pattern %r (%s)' % (where, pattern, e))
        return None


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def check_point(p, where):
    if isinstance(p, dict) and 'part' in p:
        return
    if not (isinstance(p, list) and len(p) == 3 and all(isinstance(c, (int, float)) for c in p)):
        fail('%s: a point is [x, y, z] in mm or {"part": "pattern"}' % where)


def check_config(cfg, model_parts):
    ids = set()
    steps = []
    for ci, ch in enumerate(cfg.get('chapters', [])):
        if not ch.get('title'):
            fail('chapter %d has no title' % (ci + 1))
        for st in ch.get('steps', []):
            steps.append((ch, st))
    if not steps:
        fail('the config has no steps')
    model_ids = [m['id'] for m in cfg['models']]
    for ch, st in steps:
        sid = st.get('id')
        where = 'step %r' % (sid or st.get('title'))
        if not sid:
            fail('a step in chapter %r has no id' % ch.get('title'))
        elif sid in ids:
            fail('step id %r is used twice' % sid)
        ids.add(sid)
        if not st.get('title'):
            fail(where + ' has no title')
        mid = st.get('model', model_ids[0])
        if mid not in model_ids:
            fail('%s: unknown model %r' % (where, mid))
            continue
        names = model_parts[mid]
        for key in ('show', 'hide', 'ghost', 'highlight', 'add'):
            for pat in as_list(st.get(key)):
                r = rx(pat, where + ' ' + key)
                if r and not any(r.search(n) for n in names):
                    warn('%s: %s pattern %r matches no part in model %r' % (where, key, pat, mid))
        sec = st.get('section')
        if sec and (sec.get('axis') not in ('x', 'y', 'z') or not isinstance(sec.get('at'), (int, float))):
            fail('%s: section needs {"axis": "x"|"y"|"z", "at": mm}' % where)
        if st.get('status') and st['status'] not in STATUSES:
            fail('%s: status must be one of %s' % (where, sorted(STATUSES)))
        for note in st.get('notes', []):
            t = note.get('type')
            if t not in NOTE_TYPES:
                fail('%s: note type must be one of %s' % (where, sorted(NOTE_TYPES)))
                continue
            if t in ('callout', 'pin'):
                check_point(note.get('at'), where + ' ' + t)
            elif t in ('dimension', 'arrow'):
                check_point(note.get('from'), where + ' ' + t)
                check_point(note.get('to'), where + ' ' + t)
            elif t == 'region':
                check_point(note.get('min'), where + ' region')
                check_point(note.get('max'), where + ' region')
            if t != 'arrow' and not note.get('text'):
                fail('%s: a %s note needs text' % (where, t))
        if ch.get('type') != 'assembly' and not (st.get('what') or st.get('text')):
            warn('%s has no "what" text' % where)
        if ch.get('type') == 'review' and not st.get('why'):
            warn('%s: a review step should say why this solution was chosen' % where)
    shown = set()
    for ch, st in steps:
        shown.update(as_list(st.get('answers')))
    req_ids = set()
    for r in cfg.get('requirements', []):
        rid = r.get('id')
        if not rid or not r.get('text'):
            fail('every requirement needs an id and text')
            continue
        req_ids.add(rid)
        if r.get('status') and r['status'] not in STATUSES:
            fail('requirement %s: status must be one of %s' % (rid, sorted(STATUSES)))
        if r.get('step') and r['step'] not in ids:
            fail('requirement %s points to unknown step %r' % (rid, r['step']))
        if r.get('kind', 'hard') == 'hard' and rid not in shown and not r.get('step'):
            warn('hard requirement %s is not shown by any step (add it to a step\'s "answers")' % rid)
    for a in shown - req_ids:
        warn('a step answers %r, which is not in the requirements list' % a)
    for rule in cfg.get('parts', []):
        rx(rule.get('match', ''), 'parts rule')
        if rule.get('look') and rule['look'] not in LOOKS:
            fail('parts rule %r: look must be one of %s' % (rule.get('match'), sorted(LOOKS)))


def style_parts(cfg, parts):
    rules = [(re.compile(r['match']), r) for r in cfg.get('parts', []) if r.get('match')]
    n = 0
    for p in parts:
        rule = next((r for pat, r in rules if pat.search(p['name'])), None)
        if rule is None:
            p.update(group='Parts', color=PALETTE[n % len(PALETTE)], look='plastic')
            n += 1
        else:
            if 'color' not in rule:
                n += 1
            p.update(group=rule.get('group', 'Parts'), color=rule.get('color', PALETTE[(n - 1) % len(PALETTE)]),
                     look=rule.get('look', 'plastic'))
            if 'explode' in rule:
                p['explode'] = rule['explode']
            if rule.get('hidden'):
                p['hidden'] = True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('config')
    ap.add_argument('out')
    ap.add_argument('--template', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'review_template.html'))
    ap.add_argument('--three-base', default='https://cdn.jsdelivr.net/npm/three@0.160.0',
                    help='where the page loads three.js from (a local folder URL makes the page work offline)')
    args = ap.parse_args()

    cfg = json.load(open(args.config, encoding='utf-8'))
    base_dir = os.path.dirname(os.path.abspath(args.config))
    if not cfg.get('title'):
        fail('the config needs a title')
    if not cfg.get('models'):
        fail('the config needs at least one model')
        report(1)
    raw = {}
    for m in cfg['models']:
        if not m.get('id') or 'source' not in m:
            fail('every model needs an id and a source')
            continue
        raw[m['id']] = read_model(m['source'], base_dir)
        if not raw[m['id']]:
            fail('model %r has no geometry' % m['id'])
    if errors:
        report(1)

    lo, hi = [1e18] * 3, [-1e18] * 3
    for parts in raw.values():
        for _, verts, _ in parts:
            for v in verts:
                for k in range(3):
                    if v[k] < lo[k]:
                        lo[k] = v[k]
                    if v[k] > hi[k]:
                        hi[k] = v[k]
    center = [(lo[k] + hi[k]) / 2 for k in range(3)]
    scale = max(max(hi[k] - lo[k] for k in range(3)) / 2, 1e-6) / 32000.0

    blob = bytearray()
    models = []
    for m in cfg['models']:
        parts = [pack_part(name, v, t, blob, center, scale) for name, v, t in raw[m['id']]]
        style_parts(cfg, parts)
        models.append({'id': m['id'], 'label': m.get('label', m['id']), 'note': m.get('note', ''), 'parts': parts})

    check_config(cfg, {m['id']: [p['name'] for p in m['parts']] for m in models})
    if errors:
        report(1)

    data = {'config': {k: v for k, v in cfg.items() if k != 'models'}, 'models': models,
            'center': center, 'scale': scale, 'min': lo, 'max': hi}
    html = open(args.template, encoding='utf-8').read()
    payload = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    html = html.replace('/*DATA*/null', payload).replace('__BLOB__', base64.b64encode(gzip.compress(bytes(blob), 9)).decode())
    html = html.replace('__THREE_BASE__', args.three_base.rstrip('/')).replace('__TITLE__', cfg['title'].replace('<', '&lt;'))
    open(args.out, 'w', encoding='utf-8').write(html)
    nsteps = sum(len(c.get('steps', [])) for c in cfg.get('chapters', []))
    print('wrote %s: %d model(s), %d part(s), %d step(s), %d requirement(s), %.1f MB' % (
        args.out, len(models), sum(len(m['parts']) for m in models), nsteps, len(cfg.get('requirements', [])), len(html) / 1e6))
    report(0)


def report(code):
    for w in warnings:
        print('WARNING:', w)
    for e in errors:
        print('ERROR:', e)
    if code or errors:
        sys.exit(1)


if __name__ == '__main__':
    main()
