"""Writes AlignSynch-v2.3-Review-Changes.md (review doc) with the live settings table."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import settings_data as SD
fmt = lambda v: ('On' if v else 'Off') if isinstance(v, bool) else ', '.join(map(str, v)) if isinstance(v, list) else str(v)
ST = {'proposed': '◌ Proposed', 'approved': '✓ Approved', 'locked': '🔒 Locked'}
def table():
    out = []
    for sc, title in [('system', 'System · Admin Only'), ('account', 'Account · The Paying Initiator'), ('user', 'User · Each Person'), ('relationship', 'Relationship · Both People')]:
        rows = [x for x in SD.SETTINGS if x['scope'] == sc]
        out += [f'**{title}** ({len(rows)})', '', '| Setting | Key | Current Value | Range or Options | Status | PM | Changed in 2.3 |', '|---|---|---|---|---|---|---|']
        for x in rows:
            v = fmt(x.get('display', x['value'])) + (' ' + x['unit'] if x.get('unit') and isinstance(x['value'], int) and not isinstance(x['value'], bool) else '')
            rg = f"{x['range'][0]}–{x['range'][1]}" if x.get('range') else (' · '.join(map(str, x['enum'])) if x.get('enum') else '—')
            out.append(f"| {x['label']} | `{x['key']}` | {v} | {rg} | {ST[x['status']]} | {x.get('decision_ref', '')} | {'↻ Yes (was ' + fmt(x['earlier']) + ')' if x.get('changed_in_2_3') else ''} |")
        out.append('')
    return '\n'.join(out)
DOC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'review_doc_template.md')).read().replace('{{SETTINGS_TABLE}}', table())
if __name__ == '__main__':
    for p in sys.argv[1:]: open(p, 'w').write(DOC)
    print(len(DOC))
