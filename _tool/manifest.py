import hashlib, os
O = '/workspace/alignsynch/work/unified/out/spec-prototype-v2-unified'
rows = []
for dp, dn, fn in os.walk(O):
    dn.sort()
    for f in sorted(fn):
        p = os.path.join(dp, f); r = os.path.relpath(p, O)
        if r == 'MANIFEST.md': continue
        b = open(p, 'rb').read(); rows.append((r, len(b), hashlib.sha256(b).hexdigest()))
rows.sort()
L = ['# MANIFEST · spec-prototype-v2-unified', '', f'{len(rows)} files, not counting this one. Generated 2026-11-30 (São Paulo, UTC-3). Verify from this folder:', '', '```sh', "python3 - <<'PY'", 'import hashlib, re', 'bad = 0', "for line in open('MANIFEST.md', encoding='utf-8'):", "    m = re.match(r'^\\| `(.+?)` \\| (\\d+) \\| `([0-9a-f]{64})` \\|$', line)", '    if not m: continue', '    p, n, h = m.group(1), int(m.group(2)), m.group(3)', '    try: b = open(p, "rb").read()', "    except OSError: print('MISSING', p); bad += 1; continue", "    if len(b) != n or hashlib.sha256(b).hexdigest() != h: print('DIFFERS', p); bad += 1", "print('OK' if bad == 0 else f'{bad} problem(s)')", 'PY', '```', '', '| File | Bytes | SHA-256 |', '|---|---|---|']
L += [f'| `{r}` | {n} | `{h}` |' for r, n, h in rows]
open(O + '/MANIFEST.md', 'w').write('\n'.join(L) + '\n'); print(len(rows))
