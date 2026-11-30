#!/usr/bin/env python3
"""Second build step: write the v2.2.0 additions into the unified folder (after tool/build.py)."""
import os, sys, shutil, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v22main, config
ROOT = '/workspace/alignsynch/work/unified'; OUT = ROOT + '/out/spec-prototype-v2-unified'; T = ROOT + '/tool'
counts = v22main.write(OUT)
sys.path.insert(0, T); from screens import SCREENS
config.write(OUT, [{k: v for k, v in s.items() if v not in (None, '')} for s in SCREENS])
for f in ('review-store.js', 'review-panel.js'): shutil.copy(f'{T}/{f}', f'{OUT}/assets/{f}'); shutil.copy(f'{T}/{f}', f'{OUT}/_tool/{f}')
shutil.copytree(f'{T}/v22', f'{OUT}/_tool/v22', ignore=shutil.ignore_patterns('__pycache__', 'docs'), dirs_exist_ok=True)
for f in os.listdir(f'{T}/v22/docs'): shutil.copy(f'{T}/v22/docs/{f}', f'{OUT}/{f}' if not f.startswith('reviews-') else f'{OUT}/reviews/README.md')
print(json.dumps(counts))
