# Shrinks the rendered headers with pngquant (dithered palette PNG) so each stays under about 300KB for email.
# Run from the repo root after render.js: python3 tools/emails/confirm/shrink.py   (needs pngquant: apt-get install -y pngquant)
import os, glob, subprocess
here = os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(here, '*-confirm.png'))):
    subprocess.run(['pngquant', '--force', '--skip-if-larger', '--quality', '80-98', '--speed', '1', '--output', f, f], check=False)
    print(os.path.relpath(f), round(os.path.getsize(f) / 1024), 'KB')
