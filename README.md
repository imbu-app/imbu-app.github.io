# imbu-app.github.io

The website of Imbu: the home page, the disclaimer and the privacy policy, in English (top folder) and Arabic (`ar/`).

- Don't edit the `.html` files by hand. The words are in `_build/texts.py`; after changing them run
  `python3 _build/pages.py`.
- The site's address and the Google Play link (`PLAY`, empty = "coming soon") are at the top of `_build/pages.py`.
- The disclaimer and the privacy policy must say the same as the app. Change both, with a new date.
- The pictures come from the app's repository (demo data only), checked out beside this one as `imbu-mobile`:
  `make art` there, then `python3 _build/pictures.py` here (needs Pillow).
- No scripts, no cookies, no fonts to download: a page is about 100 kB with its pictures.
