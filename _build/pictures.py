"""Makes images/ from the pictures in the app's repository, checked out beside
this one as "imbu-mobile". Run `make art` there first: it renders them from a demo.

    python3 _build/pictures.py
"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(os.path.dirname(HERE), "imbu-mobile")
PICTURES = {"home": "one-home", "stats": "one-stats", "dark": "dark-home", "people": "phone-people", "look": "phone-look"}

for lang, folder in (("en", "images"), ("ar", "images/ar")):
    folder = os.path.join(HERE, folder)
    os.makedirs(folder, exist_ok=True)
    for name, src in PICTURES.items():
        im = Image.open(os.path.join(APP, "build/art/%s-%s.png" % (lang, src))).convert("RGB")
        im = im.resize((520, round(im.height * 520 / im.width)), Image.LANCZOS)
        im.save(os.path.join(folder, name + ".webp"), quality=82, method=6)
        print(name, im.size)
    # What messengers show for a link; they don't all read WebP.
    Image.open(os.path.join(APP, "docs/store/feature-%s.png" % lang)).convert("RGB").save(
        os.path.join(folder, "card.jpg"), quality=85, optimize=True, progressive=True)

icon = Image.open(os.path.join(APP, "docs/store/icon-512.png")).convert("RGB")
mask = Image.new("L", (2048, 2048))
ImageDraw.Draw(mask).rounded_rectangle((0, 0, 2047, 2047), 460, 255)
icon.putalpha(mask.resize(icon.size, Image.LANCZOS))
icon.resize((240, 240), Image.LANCZOS).save(os.path.join(HERE, "images/logo.webp"), quality=88, method=6)
icon.resize((96, 96), Image.LANCZOS).save(os.path.join(HERE, "images/favicon.png"), optimize=True)
