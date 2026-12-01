import json, os
VERSION = {'product': 'AlignSynch', 'org': 'alignsynch', 'project': 'alignsynch-web', 'version': '2.3.0', 'baseline': '2.0.0', 'previous': '2.2.0', 'channel': 'stakeholder-review', 'date': '2026-11-30',
           'next_patch': '2.3.1', 'next_minor': '2.4.0', 'deploy': {'repo': 'riolabs-ai/rio-build-as2web', 'url': 'https://rio-build-as2web.vercel.app', 'host': 'Vercel', 'mode': 'static, served from repo root, Vercel deployment protection off (public)', 'protection': 'off', 'status': 'live (auto-deploys on push to main)'}, 'release_gate': 'config/release-gate.json',
           'notes': 'The UI reads this file. Bump "version" (patch) after applying an approved review round; see RELEASE-LOOP.md.'}
REVIEWERS = {'description': 'PIN entry is a convenience gate for the review layer, not security: this repo is public, and anyone can read this file or edit localStorage. Hashes are salted SHA-256 of "<salt>:<pin>". PINs are shared with reviewers out of band and never written in this repo.',
             'reviewers': [{'id': 'jaden', 'name': 'Jaden Black', 'role': 'Owner', 'salt': 'ff3ac675faed', 'pin_sha256': '1931446186dc23200f9c77e85347560f8c0d85975806d05296fd03190ecd1d4c'},
                           {'id': 'walt', 'name': 'Walt Johnson', 'role': 'Stakeholder', 'salt': 'b42604c015aa', 'pin_sha256': '8e4cc9eab128e5a377ef7e5a818291b8e9c3f4c0405ed98ed84d06bd26ab1ae2'}]}
WORKSPACE = {'description': 'Client → project → version switcher. AlignSynch is the working org; RioLabs is a mocked placeholder.', 'default': {'org': 'alignsynch', 'project': 'alignsynch-web', 'version': '2.3.0'},
  'orgs': [{'id': 'alignsynch', 'name': 'AlignSynch', 'status': 'active', 'projects': [{'id': 'alignsynch-web', 'name': 'alignsynch-web', 'versions': [
              {'id': '2.0.0', 'label': '2.0.0 · Spec Baseline', 'includes': ['2.0.0'], 'note': 'The v2 Design Specification as consolidated on 2026-11-29.'},
              {'id': '2.2.0', 'label': '2.2.0 · Baseline Plus New Work', 'includes': ['2.0.0', '2.2.0'], 'note': 'Adds lifecycle, settings, privacy, template builder, tokens, flows, emails and review.'},
              {'id': '2.3.0', 'label': '2.3.0 · Nav, Settings and Docs', 'includes': ['2.0.0', '2.2.0', '2.3.0'], 'note': 'One app nav, journey IA, scoped settings registry, docs folded in, doc follow-ups and release gate, 11 decisions proposed.'}]}]},
           {'id': 'riolabs', 'name': 'RioLabs', 'status': 'mocked', 'projects': [{'id': p, 'name': p, 'versions': [{'id': '1.0', 'label': '1.0', 'includes': []}]} for p in ['rio.build', 'rio.stack', 'rio.vault', 'rio.flow']]}]}
REVIEW_SCHEMA = {'$schema': 'https://json-schema.org/draft/2020-12/schema', '$id': 'reviews/review.schema.json', 'title': 'AlignSynch Review Export', 'type': 'object', 'required': ['format', 'schema', 'scope', 'version', 'exported_at', 'items'], 'description': 'Schema 2 (2.3.0) adds gate, followups and setting:<key> items with proposed values. Schema 1 files still import.',
  'properties': {'format': {'const': 'alignsynch-review'}, 'schema': {'enum': [1, 2]}, 'gate': {'type': 'object', 'properties': {'approved_changes': {'type': 'integer'}, 'open_followups': {'type': 'integer'}, 'bump_allowed': {'type': 'boolean'}}}, 'scope': {'type': 'string', 'description': 'org/project@version'}, 'version': {'type': 'string'}, 'exported_at': {'type': 'string', 'format': 'date-time'}, 'exported_by': {'type': ['string', 'null']},
   'items': {'type': 'object', 'description': 'Keyed by screen review id (config/screens.json) or setting:<key> (config/settings.json).', 'additionalProperties': {'type': 'object', 'properties': {
     'decisions': {'type': 'object', 'additionalProperties': {'type': 'object', 'properties': {'status': {'enum': ['approved', 'changes']}, 'at': {'type': 'string'}}}},
     'followups': {'type': 'object', 'description': 'Doc follow-ups for an approved change: decision, requirement, help, changelog, dev.', 'additionalProperties': {'type': 'object', 'properties': {'by': {'type': 'string'}, 'at': {'type': 'string'}}}},
     'comments': {'type': 'array', 'items': {'type': 'object', 'required': ['id', 'by', 'at', 'kind', 'text'], 'properties': {'kind': {'enum': ['comment', 'change-request', 'approval']}, 'value': {'description': 'Proposed setting value'}, 'resolved': {'type': 'string'}}}}}}}}}
def write(out, screens):
    os.makedirs(out + '/config', exist_ok=True)
    for n, o in (('version', VERSION), ('reviewers', REVIEWERS), ('workspace', WORKSPACE)): json.dump(o, open(f'{out}/config/{n}.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({'version': VERSION['version'], 'description': 'Screen registry: stable review ids. ver = first version the screen appears in.', 'screens': screens}, open(out + '/config/screens.json', 'w'), ensure_ascii=False, indent=1)
    for v in ('2.0.0', '2.2.0', '2.3.0'):
        os.makedirs(f'{out}/reviews/{v}', exist_ok=True)
        json.dump({'version': v, 'files': [], 'note': 'List committed review exports here (file names). The Review Hub pools them on load.'}, open(f'{out}/reviews/{v}/index.json', 'w'), indent=1)
    json.dump(REVIEW_SCHEMA, open(out + '/reviews/review.schema.json', 'w'), indent=1)
