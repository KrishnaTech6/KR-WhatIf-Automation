"""Turn Noto SVG renders into printed-paper stickers: warm ink, halftone in the shadows, fine paper grain."""
import glob, os, sys
import numpy as np
from PIL import Image
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
yy, xx = np.mgrid[0:1000, 0:1000].astype(float)
a = np.radians(30); s = 13.0
u, v = (xx * np.cos(a) + yy * np.sin(a)) / s, (-xx * np.sin(a) + yy * np.cos(a)) / s
dots = (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)) / 4 + 0.5            # 0..1 dot screen
rng = np.random.default_rng(3); grain = rng.normal(0, 4.0, (1000, 1000, 1))
for f in sorted(glob.glob("png/*.png")):
    n = os.path.basename(f)[:-4]
    im = np.asarray(Image.open(f).convert("RGBA")).astype(float); rgb, al = im[..., :3], im[..., 3:]
    if al.max() == 0: print("empty", n); continue
    lum = rgb @ [0.3, 0.59, 0.11]
    rgb = rgb * 0.88 + lum[..., None] * 0.12                                  # less screen-bright
    rgb = rgb * [1.0, 0.965, 0.90]                                             # warm ink
    if n in ("foot", "leg", "palm", "splay", "back", "hand_r", "palm_down", "palms_up", "nose"):
        rgb = rgb * [1.0, 0.90, 0.80]                                          # match the characters' skin
    ys, xs = np.where(al[..., 0] > 20); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    d = ((xx - x0) / (x1 - x0) * 0.6 + (yy - y0) / (y1 - y0) * 0.7).clip(0, 1.3)  # light from top-left
    size = (0.10 + 0.42 * d) * 0.8
    ink = np.clip((size - (1 - dots)) * 9 + 0.5, 0, 1)[..., None]
    rgb = rgb * (1 - 0.20 * ink) + grain
    out = np.concatenate([rgb.clip(0, 255), al], -1).astype("uint8")[y0:y1, x0:x1]
    Image.fromarray(out, "RGBA").quantize(200, method=Image.Quantize.FASTOCTREE).save(f"{OUT}/{n}.png", optimize=True)
