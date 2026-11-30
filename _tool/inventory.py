import csv, os, re, sys, json, hashlib, collections
sys.path.insert(0, os.path.dirname(__file__)); from screens import SCREENS; from norm import norm
U = '/workspace/alignsynch/work/unified'; SRC = U + '/src'
OUT = U + '/out/spec-prototype-v2-unified'
rows = [l.rstrip('\n').split('\t') for l in open(SRC + '/as_html.tsv')]
md5 = {p: m for m, p in (l.rstrip('\n').split('\t') for l in open(SRC + '/as_md5.tsv'))}
fixes = json.load(open(U + '/fixes.json')); qa = json.load(open(U + '/qa.json'))
by_src = collections.defaultdict(list)
for s in SCREENS: by_src['project-spec/' + s['src']].append(s)
unified_of = {}
for s in SCREENS: unified_of.setdefault('project-spec/' + s['src'], s['path'].split('?')[0].split('#')[0])
fix_by_out = collections.defaultdict(set)
for f, rule, a, b, n in fixes: fix_by_out[f].add(rule)
qa_issue = collections.defaultdict(set)
for r in qa:
    if r['overflow'] > 1: qa_issue[r['id']].add(f"overflow at {r['vp']}")
    if r['red']: qa_issue[r['id']].add('red tone')
P = 'project-spec/spec-design-v2-prototype/'
def nh(p):
    f = SRC + '/' + p
    return hashlib.md5(norm(open(f, errors='ignore').read()).encode()).hexdigest()[:10] if os.path.exists(f) else None
canon_nh = {nh(k): k for k in by_src if nh(k)}
out = []
for mt, size, path in rows:
    disp = path.replace('/home/jadenblack/', '~/') if path.startswith('/') else '~/local/alignsynch/' + path
    kind, canon, sup, issues, ids = 'ui-mockup', 'N', '', [], []
    base = os.path.basename(path)
    if path in by_src:
        canon = 'Y'; ids = [s['id'] for s in by_src[path]]
        u = unified_of[path]; sup = ''
        issues += sorted(fix_by_out.get(u, set()))
        if base == 'pricing.html' or 'relationship-template' in base: issues += sorted(fix_by_out.get('app/assets/proto.js', set()) & {'One plan (PM 2026-11-19, #1241)'})
        for i in ids: issues += sorted(qa_issue.get(i, set()))
        issues = ['fixed: ' + x for x in dict.fromkeys(issues)]
        if path.endswith('03-pricing/wireframe.html'): issues.append('wireframe; copy source for app/pricing.html (hi-fi)')
        if 'Family' in open(SRC + '/' + path, errors='ignore').read() and '13-admin' in path: issues.append('checked: Family / Single Annual appear only as history in the APP-43 offset row (correct)')
    elif path.startswith('quizhub/quizhub/prototypes/'):
        twin = path.replace('quizhub/quizhub/prototypes/', '')
        kind = 'repo-mirror'
        same = md5.get(twin) == md5.get(path)
        sup = '~/local/alignsynch/' + twin
        issues.append('byte-identical committed mirror of project-spec (#1405/#1437), deploys to app-as2protos' if same else 'DIFFERS from project-spec twin')
        if twin in by_src: ids = [s['id'] for s in by_src[twin]]
    elif '/_preview/' in path or 'alignsynch-docs-preview-deploy' in path:
        kind = 'docs-build'; canon = 'n/a'; issues.append('generated docs page (as2designui / spec-docs-v2), not a UI mockup')
    elif path.startswith('inbox/as-bundles-push/'):
        kind = 'stale-copy'; sup = 'unified app/' + base
        issues.append('11-16/11-17 bundle push copy in inbox; superseded by spec-design-v2-prototype')
    elif path.startswith('project-spec/spec-design-v2-prototype.bak-2026-11-18/'):
        kind = 'backup'; sup = '~/local/alignsynch/' + P + base; issues.append('pre-pass backup from 2026-11-18')
    elif path.startswith('project-spec/spec-design-v2-bundles/') or path.startswith('project-spec/spec-design-v2-rc1.3-bundle/'):
        kind = 'bundle-copy'; h = nh(path)
        twin = canon_nh.get(h)
        pt = P + ('index.html' if base == 'index.html' else base)
        if twin:
            sup = '~/local/alignsynch/' + twin; issues.append('same content as canonical (asset paths rewritten for the bundle)'); ids = [s['id'] for s in by_src[twin]]
        elif os.path.exists(SRC + '/' + pt):
            sup = '~/local/alignsynch/' + pt; ids = [s['id'] for s in by_src.get(pt, [])]
            issues.append('stub that redirects to templates.html' if size.isdigit() and int(size) < 500 else 'STALE: older content than the prototype (prototype updated after the bundle froze)')
        if 'rc1.3' in path and 'wizard-stage5-family-full' in path: issues.append('Family-full state is moot: Family plan removed 2026-11-19 (#1241)')
    elif path.startswith(P) and base in ('library.html', 'my-templates.html'):
        kind = 'ui-mockup'; sup = 'unified app/templates.html'; issues.append('redirect stub to templates.html?tab=library|mine (kept in app/ so old links resolve)')
    elif path.startswith('project-spec/spec-website-v2/'):
        kind = 'ui-mockup'; sup = '~/local/alignsynch/project-spec/spec-website-v2/01-home/index.html'; issues.append('low-fi wireframe of the hi-fi Home')
    elif 'spec-scope-v2' in path or path.startswith('project-reqs/'):
        kind = 'scope-doc'; canon = 'n/a'
        if base.startswith('FEAT_admin-start-page'): issues.append('byte-identical duplicate of spec-scope-v2/AlignSynch-Delivery-Exhibit.html')
        else: issues.append('contract/scope or planning document, not an app screen; public per Jaden 2026-11-29')
    elif path.startswith('project-spec/reference/mockups/'):
        kind = 'reference'; sup = '~/local/alignsynch/' + P + 'relationship-detail.html'; issues.append('one-card-one-detail (#795) exploration, superseded by v2 Relationship Detail')
    elif 'homepage-redesign' in path:
        kind = 'reference'; sup = '~/local/alignsynch/project-spec/spec-website-v2/01-home/index.html'; issues.append('earlier home direction (11-12/11-14), superseded by website v2 Home')
    elif 'brand-profile' in path:
        kind = 'reference'; canon = 'n/a'; issues.append('brand and audience profile document, not a screen')
    elif 'spec-design-page-relationship-detail' in path:
        kind = 'reference'; sup = '~/local/alignsynch/' + P + 'relationship-detail.html'; issues.append('11-16 early Relationship Detail UI spec, superseded by the prototype')
    elif path.startswith('_archive/') or 'bookmarks' in path:
        kind = 'unrelated'; canon = 'n/a'; issues.append('not AlignSynch v2 UI')
    out.append(dict(path=disp, mtime_brt=mt, bytes=size, md5=md5.get(path, '')[:12], kind=kind, screen_ids=' '.join(ids), canonical=canon, superseded_by=sup, issues='; '.join(issues)))
out.sort(key=lambda r: (r['kind'] != 'ui-mockup', r['canonical'] != 'Y', r['path']))
with open(OUT + '/INVENTORY.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
c = collections.Counter((r['kind'], r['canonical']) for r in out); print(len(out), c)
print('stale:', [r['path'] for r in out if 'STALE' in r['issues']])
json.dump({'total': len(out), 'by': {f'{k[0]}|{k[1]}': v for k, v in c.items()}}, open(U + '/inv_counts.json', 'w'))
