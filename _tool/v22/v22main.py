"""v2.2 additions: builds the registry rows (for screens.py) and writes every new static file into the unified folder."""
import os, sys, json, re, shutil
sys.path.insert(0, os.path.dirname(__file__))
import reg
_built = False
def registry():
    global _built
    if not _built:
        import p_auth, p_onb, p_app, p_settings, p_privacy, p_billing, p_system, p_builder, p_studio
        for m in (p_auth, p_onb, p_app, p_settings, p_privacy, p_billing, p_system, p_builder, p_studio): m.build()
        _built = True
    return reg.REG, reg.GROUPS
def write(out):
    registry()
    import tokens, template_schema, emails, flows, config
    here = os.path.dirname(__file__)
    for p, h in reg.PAGES.items():
        os.makedirs(os.path.dirname(f'{out}/{p}'), exist_ok=True); open(f'{out}/{p}', 'w', encoding='utf-8').write(h)
    for f in ('kit.js', 'builder.js'): shutil.copy(f'{here}/{f}', f'{out}/v22/{f}')
    for f in ('studio.css', 'studio.js'): shutil.copy(f'{here}/studio/{f}', f'{out}/studio/{f}')
    nt = tokens.write(out); template_schema.write(out); E = emails.write(out); F = flows.write(out)
    # token usage index (where each {{key}} appears)
    use = {}
    def scan(text, where):
        for k in set(re.findall(r'\{\{\s*([\w.\-]+)', text)): use.setdefault(k, []).append(where)
    for p, h in sorted(reg.PAGES.items()):
        scan(' '.join(re.findall(r'data-t="([^"]*)"', h)), p)
    for e in E: scan(json.dumps(e, ensure_ascii=False), f'emails/{e["id"]}')
    for f in F: scan(json.dumps(f, ensure_ascii=False), f'flows/{f["id"]}')
    for t in tokens.GLOBAL + tokens.SYSTEM + tokens.USER: scan(json.dumps(t['value'], ensure_ascii=False), f'token {t["key"]}')
    json.dump({k: sorted(set(v)) for k, v in sorted(use.items())}, open(f'{out}/studio/token-usage.json', 'w'), ensure_ascii=False, indent=1)
    return dict(pages=len(reg.PAGES), screens=len(reg.REG), tokens=nt, emails=len(E), flows=len(F))
