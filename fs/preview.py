"""Stills for a layout check: python -m fs.preview ID [times...] -> out/preview/ID-<t>.jpg (stand-in voice)."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from fs.items import get
from fs.make import timeline, rough_voices, track_for, STAGE, W, H, ROOT, SAFE

it = get(sys.argv[1])
tl = timeline(it, rough_voices(it), track_for(it))
times = [float(x) for x in sys.argv[2:]] or [b["end"] - 0.05 for b in tl["beats"]]
out = ROOT / "out" / "preview"
out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": W, "height": H})
    pg.goto(STAGE.as_uri()); pg.evaluate("document.fonts.ready"); pg.evaluate("tl => setup(tl)", tl)
    for t in times:
        pg.evaluate(f"render({t})")
        pg.screenshot(path=str(out / f"{it['id']}-{t:05.1f}.jpg"), type="jpeg", quality=80)
        bad = pg.evaluate("L => unsafe(L)", SAFE)
        print(f"{t:.1f}", bad)
    b.close()
