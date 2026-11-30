"""Generate the legal pages, 404, robots.txt, sitemap.xml and the web manifest.

Run from the project root:  python -I tools/build_pages.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://stofpadskuur.co.za/"
LASTMOD = "2026-11-26"


def head(title, desc, path, robots="index,follow", prefix=""):
    canonical = f'<link rel="canonical" href="{BASE}{path}">\n' if path else ""
    p = prefix
    return f'''<!doctype html>
<html lang="af-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{canonical}<meta name="robots" content="{robots}">
<meta name="theme-color" content="#131712">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Stofpad Skuur">
<meta property="og:locale" content="af_ZA">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}assets/img/og-share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{p}favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="{p}favicon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="{p}favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="{p}icon-192.png">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="manifest" href="{p}site.webmanifest">
<link rel="preload" href="{p}assets/fonts/Cormorant-roman.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/style.css">
</head>
<body>
<a class="skip" href="#hoof">Slaan oor na inhoud</a>
<header class="site-head site-head--page">
  <div class="wrap">
    <a class="brand" href="{p or './'}" aria-label="Stofpad Skuur, tuisblad">
      <img src="{p}assets/img/logo-120.png" srcset="{p}assets/img/logo-120.png 1x, {p}assets/img/logo-240.png 2x" alt="" width="50" height="50">
      <span>Stofpad Skuur</span>
    </a>
    <a class="btn btn--small btn--ghost" href="{p or './'}">Tuisblad</a>
  </div>
</header>
'''


FOOT = '''<footer class="site-foot">
  <div class="wrap">
    <div class="foot__bottom" style="margin-top:0;border-top:0;padding-top:0">
      <span>© 2026 Stofpad Skuur. Alle regte voorbehou. <a href="privaatheid.html">Privaatheidsbeleid</a> | <a href="bepalings.html">Bepalings en voorwaardes</a></span>
      <span class="credit">Designed by <a href="https://obsidianstudiodesigns.co.za/" target="_blank" rel="noopener">Obsidian Studio Designs</a></span>
    </div>
  </div>
</footer>
</body>
</html>
'''


def legal(title, body):
    return f'''<main id="hoof">
  <section class="legal-hero">
    <div class="wrap" style="max-width:820px">
      <h1 style="font-size:clamp(2.6rem,5vw,4rem)">{title}</h1>
      <p>Laas bygewerk: 26 November 2026</p>
    </div>
  </section>
  <section class="legal">
    <div class="wrap">
{body}
    </div>
  </section>
</main>
'''


PRIVACY = '''      <h2>Wie ons is</h2>
      <p>Stofpad Skuur is ’n plaasvenue vir troues en funksies by Gedeelte 32, Rietfontein (Garsfonteinweg), Pretoria-Oos. In hierdie beleid verwys “ons” na Stofpad Skuur. Ons respekteer jou privaatheid en hanteer jou persoonlike inligting volgens die Wet op die Beskerming van Persoonlike Inligting, 4 van 2013 (POPIA).</p>

      <h2>Watter inligting ons insamel</h2>
      <p>Ons samel net inligting in wat jy self aan ons gee wanneer jy ons kontak, ’n besigtiging bespreek of ’n geleentheid by ons hou. Dit kan insluit:</p>
      <ul>
        <li>jou naam en van;</li>
        <li>jou selfoonnommer en e-posadres;</li>
        <li>die datum, soort geleentheid en aantal gaste;</li>
        <li>enige ander besonderhede wat jy in ’n boodskap met ons deel, soos dieet- of versieringsvoorkeure.</li>
      </ul>
      <p>Die navraagvorm op hierdie webwerf stoor niks nie. Dit stel net ’n WhatsApp-boodskap of e-pos op wat jy self stuur. Die inligting bereik ons eers wanneer jy die boodskap stuur.</p>

      <h2>Hoe ons jou inligting gebruik</h2>
      <ul>
        <li>om jou navrae te beantwoord en besigtigings te reël;</li>
        <li>om jou bespreking, kwotasie en betalings te bestuur;</li>
        <li>om jou geleentheid saam met ons verskaffers (soos die fotograaf, DJ en spyseniers) te beplan;</li>
        <li>om jou op hoogte te hou van jou bespreking.</li>
      </ul>
      <p>Ons stuur nie bemarkingsboodskappe sonder jou toestemming nie, en ons verkoop of verhuur nooit jou inligting nie.</p>

      <h2>Met wie ons dit deel</h2>
      <p>Ons deel net die besonderhede wat nodig is met verskaffers wat aan jou geleentheid werk, en net vir daardie doel. Ons kan inligting bekend maak as die wet dit vereis.</p>

      <h2>Dienste van derde partye</h2>
      <p>Hierdie webwerf gebruik ’n paar eksterne dienste:</p>
      <ul>
        <li><strong>WhatsApp</strong> (Meta) wanneer jy op ’n WhatsApp-knoppie klik. WhatsApp se eie privaatheidsbeleid geld vir boodskappe wat jy daar stuur.</li>
        <li><strong>Google Maps</strong> vir die kaart onderaan die tuisblad. Google kan tegniese inligting soos jou IP-adres insamel wanneer die kaart laai.</li>
        <li><strong>GitHub Pages</strong> wat die webwerf aanbied. Dit kan basiese bedienerlogs hou, soos IP-adresse, vir sekuriteit.</li>
        <li><strong>Facebook</strong> wanneer jy ’n skakel na ons Facebook-blad volg.</li>
      </ul>
      <p>Ons gebruik self geen koekies, ontledingsinstrumente of advertensie-opsporing op hierdie webwerf nie.</p>

      <h2>Hoe lank ons dit hou</h2>
      <p>Ons hou jou inligting net so lank as wat nodig is vir jou bespreking en vir ons rekeningkundige en wetlike verpligtinge. Daarna word dit veilig uitgevee.</p>

      <h2>Hoe ons dit beskerm</h2>
      <p>Ons neem redelike stappe om jou inligting te beskerm teen verlies, misbruik en ongemagtigde toegang. Geen stelsel is egter heeltemal veilig nie.</p>

      <h2>Jou regte</h2>
      <p>Onder POPIA mag jy:</p>
      <ul>
        <li>vra watter inligting ons oor jou hou;</li>
        <li>vra dat ons verkeerde inligting regstel of jou inligting uitvee;</li>
        <li>beswaar maak teen die verwerking van jou inligting;</li>
        <li>’n klagte by die Inligtingsreguleerder indien by <a href="https://inforegulator.org.za/" target="_blank" rel="noopener">inforegulator.org.za</a>.</li>
      </ul>

      <h2>Kontak ons</h2>
      <p>Vir enige vraag oor jou privaatheid, kontak Judy by <a href="mailto:stofpadskuur@gmail.com">stofpadskuur@gmail.com</a> of 081 887 1038.</p>

      <h2>Veranderinge</h2>
      <p>Ons kan hierdie beleid van tyd tot tyd bywerk. Die datum bo-aan wys wanneer dit laas verander is.</p>'''

TERMS = '''      <h2>Oor hierdie bepalings</h2>
      <p>Hierdie bepalings geld vir die gebruik van die Stofpad Skuur-webwerf. Deur die webwerf te gebruik, stem jy daartoe in. Die spesifieke voorwaardes vir ’n bespreking, soos depositos en kansellasies, word in jou skriftelike kwotasie of besprekingsooreenkoms uiteengesit. Waar daar ’n verskil is, geld jou besprekingsooreenkoms.</p>

      <h2>Pryse en pakkette</h2>
      <p>Die pryse en pakkette op hierdie webwerf is vir 2026 en 2027 en dien as riglyn. Dit is nie ’n bindende aanbod nie en kan sonder kennisgewing verander. ’n Bespreking is eers bevestig wanneer jy ’n skriftelike bevestiging van ons ontvang het en aan die betalingsvereistes in jou kwotasie voldoen het.</p>
      <p>Wat in elke pakket ingesluit is, word in jou kwotasie bevestig. Ekstra dienste of gaste bo die pakket se getal kan addisionele koste meebring.</p>

      <h2>Datums en beskikbaarheid</h2>
      <p>Datums word volgens beskikbaarheid toegeken en word nie gehou voordat ’n bespreking bevestig is nie. Die elope-dag op 12 Desember 2026 het ’n beperkte aantal plekke.</p>

      <h2>Op die perseel</h2>
      <ul>
        <li>Gaste besoek die plaas op eie risiko. Ons is nie aanspreeklik vir verlies van of skade aan persoonlike besittings nie, behalwe waar die wet anders bepaal.</li>
        <li>Die kliënt is verantwoordelik vir skade wat gaste aan die venue of toerusting veroorsaak.</li>
        <li>Kinders moet altyd onder toesig van ’n volwassene wees.</li>
        <li>Volg die reëls van die venue oor musiek, kerse, vuur en eindtye soos in jou kwotasie uiteengesit.</li>
      </ul>

      <h2>Foto’s</h2>
      <p>Ons deel soms foto’s van opstellings en geleenthede op ons webwerf en Facebook-blad. Laat weet ons as jy liewer nie wil hê dat foto’s van jou geleentheid gedeel word nie, en ons sal dit respekteer.</p>

      <h2>Inhoud van die webwerf</h2>
      <p>Die teks, foto’s en logo op hierdie webwerf behoort aan Stofpad Skuur of word met toestemming gebruik. Jy mag dit nie sonder ons skriftelike toestemming kopieer of vir kommersiële doeleindes gebruik nie.</p>
      <p>Ons doen moeite om die inligting akkuraat te hou, maar ons waarborg nie dat alles altyd volledig of op datum is nie.</p>

      <h2>Skakels na ander webwerwe</h2>
      <p>Die webwerf bevat skakels na dienste soos WhatsApp, Google Maps en Facebook. Ons is nie verantwoordelik vir die inhoud of privaatheidspraktyke van daardie dienste nie.</p>

      <h2>Toepaslike reg</h2>
      <p>Hierdie bepalings word deur die reg van die Republiek van Suid-Afrika beheer, insluitend die Wet op Verbruikersbeskerming waar dit van toepassing is.</p>

      <h2>Kontak</h2>
      <p>Vrae oor hierdie bepalings? Kontak Judy by <a href="mailto:stofpadskuur@gmail.com">stofpadskuur@gmail.com</a> of 081 887 1038. Lees ook ons <a href="privaatheid.html">privaatheidsbeleid</a>.</p>'''


def write(fn, s):
    with open(os.path.join(ROOT, fn), "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


write("privaatheid.html",
      head("Privaatheidsbeleid | Stofpad Skuur",
           "Hoe Stofpad Skuur jou persoonlike inligting insamel, gebruik en beskerm, in lyn met POPIA.",
           "privaatheid.html") + legal("Privaatheidsbeleid", PRIVACY) + FOOT)

write("bepalings.html",
      head("Bepalings en voorwaardes | Stofpad Skuur",
           "Die bepalings en voorwaardes vir die Stofpad Skuur-webwerf en vir besprekings by die venue in Pretoria-Oos.",
           "bepalings.html") + legal("Bepalings en voorwaardes", TERMS) + FOOT)

P = "/"
write("404.html",
      head("Bladsy nie gevind nie | Stofpad Skuur",
           "Hierdie bladsy bestaan nie. Gaan terug na Stofpad Skuur se tuisblad.",
           "", robots="noindex,follow", prefix=P) + f'''<main id="hoof" class="notfound">
  <img class="bg" src="{P}assets/img/arch-path-864.webp" alt="" width="864" height="1296">
  <div>
    <h1 style="font-size:clamp(2.8rem,6vw,4.6rem)">Hierdie stofpad loop dood</h1>
    <p>Die bladsy wat jy soek, bestaan nie meer nie of het geskuif.</p>
    <a class="btn" href="{P}">Terug na die skuur</a>
  </div>
</main>
</body>
</html>
''')

write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {BASE}sitemap.xml\n")

imgs = ["og-share.jpg", "hero-wide-1600.webp", "hall-1600.webp", "ceremony-960.webp",
        "barn-1400.webp", "couple-1100.webp", "golden-1062.webp", "baby-arch-1600.webp"]
img_xml = "".join(f"\n    <image:image><image:loc>{BASE}assets/img/{i}</image:loc></image:image>" for i in imgs)
write("sitemap.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
  <url>
    <loc>{BASE}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>{img_xml}
  </url>
  <url><loc>{BASE}privaatheid.html</loc><lastmod>{LASTMOD}</lastmod><changefreq>yearly</changefreq><priority>0.3</priority></url>
  <url><loc>{BASE}bepalings.html</loc><lastmod>{LASTMOD}</lastmod><changefreq>yearly</changefreq><priority>0.3</priority></url>
</urlset>
''')

write("site.webmanifest", '''{
  "name": "Stofpad Skuur",
  "short_name": "Stofpad Skuur",
  "description": "Rustieke plaasvenue vir troues en funksies in Pretoria-Oos.",
  "lang": "af-ZA",
  "start_url": "/",
  "scope": "/",
  "display": "standalone",
  "background_color": "#131712",
  "theme_color": "#131712",
  "icons": [
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ]
}
''')

write(".gitignore", "_source/\n2027 Pricing/\n__pycache__/\n*.log\n.DS_Store\n.claude/\nassets/img/_sizes.txt\n")
write(".nojekyll", "")
write("README.md", f'''# Stofpad Skuur

Webwerf vir Stofpad Skuur, ’n rustieke plaasvenue vir troues en funksies in Pretoria-Oos.

Live: {BASE}

- Statiese HTML, CSS en JavaScript sonder build-stap, aangebied op GitHub Pages.
- Foto’s kom van die venue se Facebook-blad. `tools/build_assets.py` maak die WebP-beelde, favicons en die deel-beeld (`og-share.jpg`) uit die rou foto’s in `_source/` (nie in git nie).
- `tools/build_flyer_assets.py` lig die kwashale en rose-hoeke uit Judy se 2027-flyers (`2027 Pricing/`, nie in git nie).
- `tools/build_pages.py` maak die regsbladsye, 404, robots.txt, sitemap.xml en die manifest.
- Pakketpryse vir 2026 en 2027 staan in `assets/js/main.js` (`PRICES`).

Designed by [Obsidian Studio Designs](https://obsidianstudiodesigns.co.za/).
''')
print("ok")
