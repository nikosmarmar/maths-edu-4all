# Render one page of every chapter PDF as a sample picture for the home page (assets/img/sample/<key>-<n>.jpg).
# Run from the repository root after adding chapters: python3 tools/make_samples.py
import subprocess, re, os, sys
from PIL import Image
R = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
sys.path.insert(0, os.path.join(R, 'tools'))
os.chdir(R)
import importlib.util
spec = importlib.util.spec_from_file_location('bs', os.path.join(R, 'tools/build_site.py'))
src = open(os.path.join(R, 'tools/build_site.py')).read()
src = src[:src.index('# ---------------------------------------------------------------- frame')]
ns = {}; exec(src, ns)
os.makedirs('assets/img/sample', exist_ok=True)
for m in ns['MODS']:
    for i, e in enumerate(m['ch'], 1):
        pdf = f"{m['folder']}/{e[0]}/{e[0]}.pdf"
        n = int(subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout.split('Pages:')[1].split()[0])
        page = None
        for p in range(2, min(n, 12) + 1):
            t = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout
            if 'Contents' in t[:200]: continue
            if re.search(r'(Definition|Theorem|Proposition|Lemma) %d\.1\b' % i, t) or re.search(r'Definition %d\.\d+:' % i, t):
                page = p; break
        page = page or 3
        subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '110', '-png', pdf, '/tmp/smp'], check=True)
        f = [x for x in os.listdir('/tmp') if x.startswith('smp') and x.endswith('.png')][0]
        im = Image.open('/tmp/' + f).convert('RGB'); os.remove('/tmp/' + f)
        w, h = im.size
        box = (0, int(0.045 * h), w, int(0.045 * h) + int(w * 644 / 737))
        im = im.crop(box).resize((737, 644), Image.LANCZOS)
        out = f"assets/img/sample/{m['key']}-{i}.jpg"
        im.save(out, quality=82, optimize=True)
        print(out, 'page', page)
