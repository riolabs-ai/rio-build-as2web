from PIL import Image, ImageDraw, ImageFont
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); from screens import SCREENS
D = '/workspace/alignsynch/work/unified/out/spec-prototype-v2-unified/shots'
ONLY = sys.argv[1] if len(sys.argv) > 1 else None
ids = [s['id'] for s in SCREENS if os.path.exists(f'{D}/{s["id"]}-1280.png') and (not ONLY or s.get('ver') == ONLY)]
TW, TH, MW = 320, 260, 110
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12); FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
except Exception: F = FB = ImageFont.load_default()
cols = 6; cw = TW + MW + 30; rows = (len(ids) + cols - 1) // cols
img = Image.new('RGB', (cols * cw + 20, rows * (TH + 34) + 60), (247, 249, 250)); d = ImageDraw.Draw(img)
d.text((20, 18), f'AlignSynch v2 Unified Prototype · {"v" + ONLY + " additions · " if ONLY else ""}{len(ids)} screens · 1280 (left) and 390 (right) · 2026-11-30', fill=(55, 71, 79), font=FB)
for i, sid in enumerate(ids):
    x = 20 + (i % cols) * cw; y = 60 + (i // cols) * (TH + 34)
    for j, (vp, w) in enumerate(((1280, TW), (390, MW))):
        p = f'{D}/{sid}-{vp}.png'
        if not os.path.exists(p): continue
        im = Image.open(p).convert('RGB'); sc = w / im.width; im = im.resize((w, int(im.height * sc)))
        im = im.crop((0, 0, w, min(TH, im.height)))
        img.paste(im, (x + (0 if j == 0 else TW + 8), y)); d.rectangle([x + (0 if j == 0 else TW + 8), y, x + (0 if j == 0 else TW + 8) + w - 1, y + im.height - 1], outline=(197, 208, 213))
    d.text((x, y + TH + 6), sid, fill=(39, 106, 128), font=F)
img.save(f'{D}/contact-sheet' + ('-' + ONLY if ONLY else '') + '.png', optimize=True); print(len(ids), img.size)
