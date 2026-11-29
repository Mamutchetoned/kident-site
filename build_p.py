"""Second category: "По любимите ѝ цветове" – palettes taken from the doctor's own photos (her clothes, the sea and sky).

Each design reuses a layout from the main set (E, H, F) and recolours it, then adds a palette strip that names the source
of every colour. Called from build.py after the main set is built.

Public:  docs/personal/<j|k|l>/index.html + docs/personal/index.html   (placeholders only)
Private: private/personal/...  (gitignored) – same pages with her photos in the photo slots, cropped above the camera stamp.
         Needs the source photos in PHOTO_DIR; skipped when they are missing.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
PUB = ROOT / "docs" / "personal"
PRIV = ROOT / "private" / "personal"
PHOTO_DIR = ROOT / "private" / "source"   # her photos, copied from the shared Google Photos album (gitignored)

FONT_LINK = re.compile(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?[^"]*">')
ROOT_VARS = re.compile(r":root\{([^}]*)\}")

DESIGNS = [
    dict(key="j", base="e", old_label="E · Бутиков, светъл", label="J · Мента и черно",
         en="Mint and black", desc=("Роклята в цвят мента и любимото ѝ черно, върху бутиковия макет E.",
                                    "Her mint dress and her favourite black, on the boutique layout of E."),
         fonts="family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600",
         vars={"--bg": "#F6FAF7", "--surface": "#FFFFFF", "--cream": "#DCEFE5", "--ink": "#151515", "--muted": "#56625C",
               "--line": "#D3E5DB", "--accent": "#3E8F72", "--accent-d": "#2A6A54", "--ill": "#7FBFA4", "--star": "#3E8F72",
               "--nz-bg": "#DCEFE5", "--nz-fg": "#2A6A54", "--ph1": "#E2F1E9", "--ph2": "#EDF7F2",
               "--display": '"Playfair Display",Georgia,serif'},
         extra_css=".hero h1{font-weight:500}.word h2{font-weight:500}.ticker{background:#151515}.ticker div{color:#BFE3D2}.ticker span::after{color:#7FBFA4}",
         swatches=[("#BFE3D2", "Роклята", "The dress"), ("#7FBFA4", "Мента в сянка", "Mint in shade"), ("#151515", "Черното", "Black"),
                   ("#F6FAF7", "Светлина", "Light"), ("#A7D3F5", "Небето над морето", "Sky over the sea")],
         photos={"photo_doctor": ("1098", (0, 0, 1, .86)), "photo_room": ("1312", (0, 0, 1, .82)),
                 "photo_detail": ("1020", (0, .12, 1, .42))}),
    dict(key="k", base="h", old_label="H · Егейско море", label="K · Залез на плажа",
         en="Beach sunset", desc=("Праскова, розово и бледото море от залеза на плажа, върху морския макет H.",
                                  "Peach, rose and the pale sea of a beach sunset, on the sea layout of H."),
         fonts="family=Forum&family=Commissioner:wght@400;500;600;700",
         vars={"--bg": "#FDF8F2", "--surface": "#FFFFFF", "--sand": "#F8E7D8", "--ink": "#3B2E40", "--text": "#5A4A56",
               "--muted": "#85747D", "--line": "#EFE0D4", "--accent": "#D2704F", "--sea": "#9ECFCF", "--sea-soft": "#EAF4F2",
               "--bougain": "#D88CA0", "--ochre": "#E9A949", "--deep": "#4A3A56", "--ill": "#E9A949", "--star": "#E9A949",
               "--nz-bg": "#FBE6DA", "--nz-fg": "#A9533A", "--ph1": "#F8EAE0", "--ph2": "#FCF2EA"},
         extra_css=(".hero{background:linear-gradient(180deg,#E9DCE6 0%,#F6D9CC 38%,#FBE6C9 68%,var(--bg) 100%)}"
                    ".hero .sun{background:radial-gradient(circle,#FFE9A6 0%,#FFE29A 50%,rgba(255,226,154,0) 70%);top:18%}"
                    ".hero .wave{--w1:#CFE4E0;--w2:#9ECFCF}.dome,.dome::before{background:#7D93B8}"
                    ".contact-wave{--w1:#8A7393;--w2:var(--deep)}.cinfo h3,.contact .hours tr.today{color:#F6C9A0}.contact .btn.ghost{border-color:#F6C9A0}"
                    ".key{background-image:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='20' fill='none' stroke='%23D2704F' stroke-width='2'%3E%3Cpath d='M0 1H24M0 19H24M4 19V5H18V15H9V9H14'/%3E%3C/svg%3E\")}"),
         swatches=[("#FFE9A6", "Слънцето", "The sun"), ("#F6C9A0", "Праскова", "Peach"), ("#E9C3C6", "Розово небе", "Rose sky"),
                   ("#DCD6E2", "Мараня", "Haze"), ("#9ECFCF", "Морето", "The sea"), ("#4A3A56", "Здрач", "Dusk")],
         photos={"photo_doctor": ("1008", (.46, 0, .78, .42)), "photo_sea": ("1008", (.06, 0, .80, .42))}),
    dict(key="l", base="f", old_label="F · Скандинавски, мента", label="L · Скали и пудра",
         en="Cliffs and powder blue", desc=("Пудрено синият потник, тюркоазеното море и ръждивите лишеи по скалите, върху макета F.",
                                            "The powder-blue top, the teal sea and rust lichen on the cliffs, on the layout of F."),
         fonts="family=Lora:ital,wght@0,500;0,600;0,700;1,500&family=Manrope:wght@400;500;600;700;800",
         vars={"--bg": "#F3F5F8", "--surface": "#FFFFFF", "--mint": "#DCE4F2", "--mint-d": "#C4D1E8", "--sand": "#F2E1CB",
               "--ink": "#1E2A33", "--muted": "#56636E", "--line": "#D8DEE6", "--accent": "#2E7A78", "--sage": "#A9B8CF",
               "--ill": "#C27A3E", "--star": "#C27A3E", "--nz-bg": "#DCE4F2", "--nz-fg": "#2F5D7A", "--ph1": "#E3E8EF", "--ph2": "#ECF0F5",
               "--display": '"Lora",Georgia,serif'},
         extra_css=(".hero h1,h2,.tile h3,.val h3,.rbig b{letter-spacing:-.01em}.hero h1{font-weight:600}"
                    ".kidsband .ph{--ph1:#CDD8EC;--ph2:#D8E1F0;--line:#B9C7E0}.contact{background:#24434F}.contact .lbl,.cinfo h3,.contact .hours tr.today{color:#E7C29A}"
                    ".contact .btn.ghost{border-color:#E7C29A}.tile.kids .num{color:#2E7A78}"),
         swatches=[("#A9B8D6", "Потникът", "The top"), ("#DCE4F2", "Пудра", "Powder"), ("#2E7A78", "Морето", "The sea"),
                   ("#9FC9C2", "Пяна", "Sea foam"), ("#C27A3E", "Лишеите", "Lichen"), ("#1E2A33", "Скалата", "The rock")]),
]
# photos for L
DESIGNS[2]["photos"] = {"photo_doctor": ("1342", (0, 0, 1, .86))}


def palette_section(d):
    chips = "".join(
        f'<div class="pal-c"><span style="background:{h}"></span><b data-bi="{bg}|{en}"></b><code>{h}</code></div>'
        for h, bg, en in d["swatches"])
    return (f'<section class="pal"><div class="w"><p class="pal-k" data-bi="Палитрата|The palette"></p>'
            f'<h2 data-bi="{d.get("pal_title", "Цветовете идват от нейните снимки|The colours come from her own photos")}"></h2>'
            f'<p class="pal-d" data-bi="{d["desc"][0]}|{d["desc"][1]}"></p><div class="pal-g">{chips}</div></div></section>')


PAL_CSS = (".pal{padding-block:4rem}.pal-k{font-size:.8rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:0}"
           ".pal-d{color:var(--muted);max-width:40rem}.pal-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(9rem,1fr));gap:1rem;margin-top:1.6rem}"
           ".pal-c{display:flex;flex-direction:column;gap:.35rem}.pal-c span{aspect-ratio:3/2;border-radius:14px;border:1px solid rgba(0,0,0,.08)}"
           ".pal-c code{font-size:.8rem;color:var(--muted)}")


def recolour(html, d):
    html = FONT_LINK.sub(f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{d["fonts"]}&display=swap">', html, count=1)

    def fix_root(m):
        parts = [p for p in m.group(1).split(";") if p]
        out = []
        for p in parts:
            k = p.split(":", 1)[0].strip()
            out.append(f'{k}:{d["vars"][k]}' if k in d["vars"] else p)
        return ":root{" + ";".join(out) + "}"
    html = ROOT_VARS.sub(fix_root, html, count=1)
    i = html.rindex("</style>")
    html = html[:i] + d["extra_css"] + PAL_CSS + html[i:]
    html = html.replace(d["old_label"], d["label"])
    html = re.sub(r"<title>[^<]*</title>", f"<title>Ки-Дент · Палитра {d['label'][0]}</title>", html, count=1)
    html = html.replace("</main>", palette_section(d) + "</main>", 1)
    return html


def with_photos(html, d, img_dir):
    from PIL import Image, ImageOps
    for key, (pid, box) in d["photos"].items():
        src = PHOTO_DIR / f"{pid}.jpg"
        src = src if src.exists() else PHOTO_DIR / f"{int(pid):04d}.jpg"
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        W, H = im.size
        im = im.crop((int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)))
        im.thumbnail((1400, 1400))
        name = f"{d['key']}_{key}.jpg"
        im.save(img_dir / name, quality=84)
        html = re.sub(rf'<div class="ph([^"]*)"><div><b data-t="{key}"></b><span data-t="photo_hint"></span></div></div>',
                      rf'<div class="ph\1" style="background:url(../img/{name}) center/cover;border:0"></div>', html)
    return html


def index_page(site_doc, private=False):
    cards = "".join(
        f'<a class="m" href="{d["key"]}/"><span class="sw">{"".join(f"<i style=background:{h}></i>" for h, _, _ in d["swatches"])}</span>'
        f'<b>{d["label"]}</b><span>{d["desc"][0]}</span><span class="en">{d["desc"][1]}</span></a>' for d in DESIGNS)
    note = ("Локален преглед с нейните снимки – не се публикува." if private
            else "Палитрите са взети от нейни снимки; на мястото на снимките засега стоят контейнери.")
    body = f'''<title>Ки-Дент · По любимите ѝ цветове</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;600;700&display=swap">
<style>:root{{--bg:#F5F9FA;--ink:#0F2A3A;--muted:#55707F;--line:#D5E1E6;--accent:#127C8C;color-scheme:light}}
body{{background:var(--bg);color:var(--ink);font:400 1rem/1.55 "Golos Text",system-ui,sans-serif}}
main{{max-width:46rem;margin:0 auto;padding:3rem max(16px,env(safe-area-inset-right,0px)) 4rem max(16px,env(safe-area-inset-left,0px))}}
h1{{font-size:clamp(1.8rem,5vw,2.4rem);margin:0 0 .4rem}}p{{color:var(--muted)}}a.back{{color:var(--accent)}}
.list{{display:grid;gap:.8rem;margin-top:2rem}}
.m{{display:flex;flex-direction:column;gap:.25rem;padding:1.1rem 1.3rem;background:#fff;border:1px solid var(--line);border-radius:14px;text-decoration:none;color:var(--ink)}}
.m:hover{{border-color:var(--accent)}}.m b{{font-size:1.15rem}}.m span{{color:var(--muted)}}.m .en{{font-size:.88rem}}
.sw{{display:flex;gap:4px;margin-bottom:.4rem}}.sw i{{flex:1;height:22px;border-radius:5px;border:1px solid rgba(0,0,0,.06)}}</style>
<main><p>{"" if private else '<a class="back" href="../">← Всички макети / All mock-ups</a>'}</p>
<h1>По любимите ѝ цветове</h1>
<p>Втора серия: цветовете на дрехите ѝ, морето и небето от нейните снимки. {note}<br>
Second series: colours from her clothes, the sea and the sky in her own photos.</p>
<div class="list">{cards}</div></main>'''
    return site_doc(body)


def run(ns):
    site_doc = ns["site_doc"]
    PUB.mkdir(parents=True, exist_ok=True)
    have_photos = PHOTO_DIR.exists()
    if have_photos:
        (PRIV / "img").mkdir(parents=True, exist_ok=True)
    for d in DESIGNS:
        base = (ROOT / "docs" / d["base"] / "index.html").read_text(encoding="utf-8")
        html = recolour(base, d)
        (PUB / d["key"]).mkdir(exist_ok=True)
        (PUB / d["key"] / "index.html").write_text(html, encoding="utf-8")
        if have_photos:
            (PRIV / d["key"]).mkdir(exist_ok=True)
            (PRIV / d["key"] / "index.html").write_text(with_photos(html, d, PRIV / "img"), encoding="utf-8")
    (PUB / "index.html").write_text(index_page(site_doc), encoding="utf-8")
    if have_photos:
        (PRIV / "index.html").write_text(index_page(site_doc, private=True), encoding="utf-8")
    print("personal:", ", ".join(d["label"] for d in DESIGNS), "| private photos:", "yes" if have_photos else "skipped")
