#!/usr/bin/env python3
"""B2 (11 Dec 2026): make img/<id>.webp (quality 80) next to every img/<id>.jpg. The site loads the WebP when the
browser supports it and falls back to the JPG. Run again after replacing a picture."""
import pathlib
from PIL import Image
IMG = pathlib.Path(__file__).resolve().parent.parent / 'img'
for j in sorted(IMG.glob('*.jpg')):
    w = j.with_suffix('.webp')
    if w.exists() and w.stat().st_mtime >= j.stat().st_mtime:
        continue
    Image.open(j).convert('RGB').save(w, 'WEBP', quality=80, method=6)
    print(w.name, w.stat().st_size // 1024, 'KB')
