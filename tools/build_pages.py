# Vytvori krupina/index.html a zvolen/index.html z index.html (samostatne URL pre lokalne SEO).
# Spustit po kazdej zmene index.html:  python3 tools/build_pages.py
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
SITE = re.search(r'<link rel="canonical" href="([^"]+)">', (root/'index.html').read_text('utf-8')).group(1)
src = (root/'index.html').read_text('utf-8')
pages = {
 'krupina': ('Rehabilitácia Krupina – Unireha | ordinačné hodiny, kontakt',
             'Rehabilitačná ambulancia Unireha v Krupine, Štefánikova 1 (budova Poliinvest). Fyzioterapia, liečebný telocvik, elektroliečba, laser. Tel. 0948 124 617.'),
 'zvolen':  ('Rehabilitácia Zvolen – Unireha | ordinačné hodiny, kontakt',
             'Rehabilitačná ambulancia Unireha vo Zvolene, Tulská 6A (parkovací dom Západ). Fyzioterapia, rázová vlna ShockWave, Limfa Therapy. Tel. 0902 424 620.'),
}
for slug, (title, desc) in pages.items():
    s = src.replace('<html lang="sk">', f'<html lang="sk" data-start="{slug}">', 1)
    s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../">', 1)
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{SITE}{slug}/">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{SITE}{slug}/">', s, count=1)
    (root/slug).mkdir(exist_ok=True)
    (root/slug/'index.html').write_text(s, 'utf-8')
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{SITE}{p}</loc></url>\n' for p in ['', 'krupina/', 'zvolen/']) + '</urlset>\n', 'utf-8')
(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n', 'utf-8')
print('OK', SITE)
