"""Figura de los README: los cuatro sitios que pidió mirar Cyphersolver. Necesita las fotos de datos/raw/ (no van a git).
Uso: python3 -I analisis/figura_signos_v3.py .  -> docs/img/cuatro_signos.png"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = Path(sys.argv[1]).resolve(); W, H = 1400, 190
F = lambda n, b=False: ImageFont.truetype(f"/System/Library/Fonts/Supplemental/Arial{' Bold' if b else ''}.ttf", n)
CASOS = [("Línea 5 · Line 5", "47 (ni), no 37 (fi)", (2, 318, 362, 905, 1062)), ("Línea 9 · Line 9", "«y», no «yi»", (2, 528, 575, 655, 875)),
         ("Línea 12 · Line 12: fin · end", "«ol» (on), probable", (2, 678, 735, 925, 1055)), ("Línea 12 · Line 12: principio · start", "«el» (en), para comparar · to compare", (2, 716, 760, 100, 215)),
         ("Línea 17 · Line 17", "«li ve. el er. θ»: di-ce-en-el", (2, 960, 1012, 640, 880)), ("Descifrado · Decipherment", "«dizen en el»", (3, 650, 705, 215, 420))]
s = Image.new("RGB", (W, 3 * (H + 84) + 10), "white"); d = ImageDraw.Draw(s)
for i, (tit, lee, (n, y0, y1, x0, x1)) in enumerate(CASOS):
    x, y = (i % 2) * 700 + 20, (i // 2) * (H + 84) + 10
    im = Image.open(ROOT / f"datos/raw/pares_3939447/{n:03d}.jpg").convert("L").crop((x0, y0, x1, y1))
    f = min(660 / im.width, H / im.height); im = ImageOps.autocontrast(im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS), cutoff=1)
    d.text((x, y), tit, font=F(22, True), fill="#222222"); s.paste(im.convert("RGB"), (x, y + 30)); d.text((x, y + 34 + H), lee, font=F(22), fill="#1f5f8b")
s.save(ROOT / "docs/img/cuatro_signos.png", optimize=True); print(s.size)
