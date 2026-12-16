# Run from the repo root:  python3 make_favicon.py
# 1) images/logo.webp -> favicon.png (192x192, square, padded)  2) adds <link rel="icon"> to every .html page
import glob, os, re, sys
try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow nahi mila. Pehle chalayen:  pip install pillow   phir script dobara chalayen.")

src = "images/logo.webp"
if not os.path.exists(src):
    sys.exit("images/logo.webp nahi mila. Script repo ke root folder se chalayen.")

im = Image.open(src).convert("RGBA")
side = max(im.size)
canvas = Image.new("RGBA", (side, side), (255, 255, 255, 0))
canvas.paste(im, ((side - im.size[0]) // 2, (side - im.size[1]) // 2), im)
canvas.resize((192, 192), Image.LANCZOS).save("favicon.png")
canvas.resize((48, 48), Image.LANCZOS).save("favicon.ico", sizes=[(48, 48)])
print("favicon.png aur favicon.ico bana di gayi")

TAG = '<link rel="icon" href="/favicon.png" type="image/png" sizes="192x192">\n  <link rel="shortcut icon" href="/favicon.ico">'
done = skipped = 0
for path in glob.glob("**/*.html", recursive=True):
    if "node_modules" in path or path.startswith("."):
        continue
    t = open(path, encoding="utf-8").read()
    if re.search(r'rel=["\'](shortcut )?icon["\']', t):
        skipped += 1
        continue
    m = re.search(r'<meta charset[^>]*>', t, re.I)
    if not m:
        print("skip (charset nahi mila):", path); skipped += 1; continue
    t = t[:m.end()] + "\n  " + TAG + t[m.end():]
    open(path, "w", encoding="utf-8").write(t)
    done += 1
print(f"updated: {done}, skipped: {skipped}")
