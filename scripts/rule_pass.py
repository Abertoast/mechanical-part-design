#!/usr/bin/env python3
"""Turn the skill's design rules into a checklist for one stage gate, and check a filled one.

    python3 rule_pass.py sets
    python3 rule_pass.py start <stage> --sets <name>[,<name>...] [--extra FILE ...] --out FILE
    python3 rule_pass.py check FILE

Stages: concept, structure, detail, release.

Rules live in references/rules/*.md (and in any project rule file given with --extra) as lines of
the form:

    - **ST17** {detail} Every inside corner on a load path is blended.

`start` collects every rule of the stage from the general sets (always included), the named sets
and the extra files, and writes a table to fill in. `check` fails while any row is unanswered, any
rule has been dropped from the table, or any row is still "fail".

Status values:  ok | n/a | fail | accepted | test
  ok        true of the design; the evidence column says how it was shown (measurement, check, view)
  n/a       the rule's subject does not exist in this design; say what is absent
  fail      not true; fix the design and re-check. A gate cannot pass with a fail.
  accepted  not true, and the user agreed to keep it; say who agreed, when and why
  test      cannot be shown in CAD; it is on the physical test list in the project record
Standard library only.
"""
import sys, os, re, argparse, glob

STAGES = ['concept', 'structure', 'detail', 'release']
STATUS = {'ok', 'n/a', 'fail', 'accepted', 'test'}
RULE = re.compile(r'^\s*[-*] \*\*([A-Z]+\d+[a-z]?)\*\* \{(\w+)\} (.+?)\s*$')
HEAD = re.compile(r'^#{2,4} (.+?)\s*$')
RULES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references', 'rules')


def read_rules(path):
    out, area = [], ''
    for line in open(path, encoding='utf-8'):
        h = HEAD.match(line)
        if h:
            area = h.group(1)
            continue
        m = RULE.match(line)
        if m:
            if m.group(2) not in STAGES:
                sys.exit('%s: rule %s has unknown stage {%s}' % (path, m.group(1), m.group(2)))
            out.append({'id': m.group(1), 'stage': m.group(2), 'text': m.group(3), 'area': area,
                        'set': os.path.splitext(os.path.basename(path))[0]})
    return out


def available():
    names = (os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(RULES_DIR, '*.md')))
    return sorted(n for n in names if n.split('-')[0] in ('general', 'type', 'process'))


def collect(stage, sets, extra):
    names = [n for n in available() if n.startswith('general-')]
    for s in sets:
        if s not in available():
            sys.exit('no rule set named %r. Available: %s' % (s, ', '.join(available())))
        if s not in names:
            names.append(s)
    rules, seen = [], {}
    for path in [os.path.join(RULES_DIR, n + '.md') for n in names] + list(extra):
        if not os.path.exists(path):
            sys.exit('rule file not found: ' + path)
        for r in read_rules(path):
            if r['id'] in seen:
                sys.exit('rule id %s appears in both %s and %s' % (r['id'], seen[r['id']], path))
            seen[r['id']] = path
            if r['stage'] == stage:
                rules.append(r)
    return rules, names


def cmd_sets(_):
    for n in available():
        rules = read_rules(os.path.join(RULES_DIR, n + '.md'))
        counts = ', '.join('%s %d' % (s, sum(r['stage'] == s for r in rules)) for s in STAGES)
        print('%-28s %s%s' % (n, counts, '   (always included)' if n.startswith('general-') else ''))


def cmd_start(a):
    sets = [s for s in (a.sets or '').split(',') if s]
    rules, names = collect(a.stage, sets, a.extra)
    if os.path.exists(a.out) and not a.force:
        sys.exit('%s exists. A rule pass is redone by re-checking its rows, not by starting over; use --force to replace it.' % a.out)
    lines = ['<!-- rule-pass stage=%s sets=%s extra=%s -->' % (a.stage, ','.join(sets), '|'.join(os.path.abspath(e) for e in a.extra)),
             '# Rule pass: %s' % a.stage, '',
             'Rule sets: %s%s' % (', '.join(names), (' + ' + ', '.join(os.path.basename(e) for e in a.extra)) if a.extra else ''), '',
             'Status is one of: ok, n/a, fail, accepted, test. Every row needs a status and a few words of evidence or reason.',
             'Go through the rows against the model as it is now, not against what was intended.', '',
             '| Id | Area | Rule | Status | Evidence or reason |', '|---|---|---|---|---|']
    for r in rules:
        lines.append('| %s | %s | %s |  |  |' % (r['id'], r['area'].replace('|', '/'), r['text'].replace('|', '/')))
    open(a.out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('wrote %s: %d rules for the %s gate' % (a.out, len(rules), a.stage))


def cmd_check(a):
    text = open(a.file, encoding='utf-8').read()
    m = re.search(r'<!-- rule-pass stage=(\w+) sets=([^ ]*) extra=(.*?) -->', text)
    if not m:
        sys.exit('%s is not a rule pass file (header line missing)' % a.file)
    stage, sets, extra = m.group(1), [s for s in m.group(2).split(',') if s], [e for e in m.group(3).split('|') if e]
    rules, _ = collect(stage, sets, extra)
    rows = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 5 and re.fullmatch(r'[A-Z]+\d+[a-z]?', cells[0]):
            rows[cells[0]] = (cells[-2].lower(), cells[-1])
    problems, counts = [], dict.fromkeys(STATUS, 0)
    for r in rules:
        if r['id'] not in rows:
            problems.append('%s: row missing from the file' % r['id'])
            continue
        status, why = rows[r['id']]
        if status not in STATUS:
            problems.append('%s: no status yet' % r['id'] if not status else '%s: status %r is not one of %s' % (r['id'], status, ', '.join(sorted(STATUS))))
            continue
        counts[status] += 1
        if len(why) < 3:
            problems.append('%s: status %s needs evidence or a reason' % (r['id'], status))
        if status == 'fail':
            problems.append('%s: fail. Fix the design and re-check this row. %s' % (r['id'], r['text']))
    print('%s gate: %d rules: %s' % (stage, len(rules), ', '.join('%s %d' % (k, counts[k]) for k in ['ok', 'n/a', 'accepted', 'test', 'fail'])))
    if counts['n/a'] > len(rules) * 0.6 and len(rules) > 8:
        print('NOTE: most rows are n/a. Confirm each names what is absent from the design.')
    for p in problems:
        print('OPEN:', p)
    if problems:
        sys.exit(1)
    print('PASSED. Record this pass in the project record; "test" and "accepted" rows go under open items.')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('sets').set_defaults(fn=cmd_sets)
    s = sub.add_parser('start')
    s.add_argument('stage', choices=STAGES)
    s.add_argument('--sets', default='')
    s.add_argument('--extra', action='append', default=[])
    s.add_argument('--out', required=True)
    s.add_argument('--force', action='store_true')
    s.set_defaults(fn=cmd_start)
    c = sub.add_parser('check')
    c.add_argument('file')
    c.set_defaults(fn=cmd_check)
    a = ap.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
