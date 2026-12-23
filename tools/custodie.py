"""Esporta custodie e dorsi in vhs/ da tools/custodie.html (serve Google Chrome e Pillow)."""
import subprocess, tempfile, pathlib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
root = pathlib.Path(__file__).resolve().parent.parent
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
N = 23
def shot(query, w, h, scale):
    d = tempfile.mkdtemp(); out = f"{d}/s.png"
    subprocess.run([chrome, "--headless=new", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={d}/p",
        f"--window-size={w},{h}", f"--force-device-scale-factor={scale}", "--virtual-time-budget=5000",
        f"--screenshot={out}", (root / "tools/custodie.html").as_uri() + query], check=True, capture_output=True, timeout=120)
    return Image.open(out).convert("RGB")
with ThreadPoolExecutor(2) as ex:  # custodie e dorsi in parallelo
    fc, fs = ex.submit(shot, "", 2844, 3600, 1.5), ex.submit(shot, "?s=1", N * 142, 840, 1.5)
    c, s = fc.result(), fs.result()
for i in range(N):
    x, y = i % 6 * 711, i // 6 * 1350
    c.crop((x, y, x + 711, y + 1350)).save(root / f"vhs/cover-{i+1:02}.webp", quality=84)
    s.crop((i * 213, 0, i * 213 + 213, 1260)).save(root / f"vhs/dorso-{i+1:02}.webp", quality=84)
