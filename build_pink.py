"""Pink series: the light boutique layout (E) in three very light pinks. Called from build.py.

M  rose ash: dusty rose with a grey-ash undertone
N  pale rose: the lightest blush with a deeper rose accent
O  powder & champagne: powder pink with champagne gold
Public: docs/pink/<m|n|o>/index.html + docs/pink/index.html (placeholders only).
"""
import pathlib

from build_p import recolour

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "docs" / "pink"
PAL = "Розовата палитра|The pink palette"

PINK = [
    dict(key="m", base="e", old_label="E · Бутиков, светъл", label="M · Пепел от рози", pal_title=PAL,
         desc=("Прашно розово с пепеляв подтон – приглушено и елегантно, върху бутиковия макет E.",
               "Dusty rose with an ash undertone – muted and elegant, on the boutique layout of E."),
         fonts="family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Manrope:wght@400;500;600",
         vars={"--bg": "#F8F3F2", "--surface": "#FFFFFF", "--cream": "#EFE3E1", "--ink": "#3A3033", "--muted": "#7A6A6D",
               "--line": "#E6D9D7", "--accent": "#A8817F", "--accent-d": "#86605E", "--ill": "#C9A3A0", "--star": "#B08886",
               "--nz-bg": "#F1E4E2", "--nz-fg": "#7E5A58", "--ph1": "#F1E8E6", "--ph2": "#F7F1F0"},
         extra_css=".btn{background:#3A3033;border-color:#3A3033}.ticker div{color:#86605E}",
         swatches=[("#F8F3F2", "Фон", "Background"), ("#EFE3E1", "Пепел от рози", "Rose ash"), ("#C9A3A0", "Прашна роза", "Dusty rose"),
                   ("#86605E", "Тъмна роза", "Deep rose"), ("#3A3033", "Текст", "Text")]),
    dict(key="n", base="e", old_label="E · Бутиков, светъл", label="N · Бледа роза", pal_title=PAL,
         desc=("Най-светлото розово с по-наситен розов акцент – меко и свежо, върху бутиковия макет E.",
               "The lightest blush with a deeper rose accent – soft and fresh, on the boutique layout of E."),
         fonts="family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600",
         vars={"--bg": "#FFF8F7", "--surface": "#FFFFFF", "--cream": "#FBE6E6", "--ink": "#3B2A2E", "--muted": "#7D6268",
               "--line": "#F2DCDC", "--accent": "#C46F7E", "--accent-d": "#A4505F", "--ill": "#E8A8B2", "--star": "#C46F7E",
               "--nz-bg": "#FBE6E6", "--nz-fg": "#A4505F", "--ph1": "#FBEDED", "--ph2": "#FEF5F5",
               "--display": '"Playfair Display",Georgia,serif'},
         extra_css=(".hero h1,.word h2{font-weight:500}.btn{background:#C46F7E;border-color:#C46F7E;color:#fff}"
                    ".btn.ghost{background:transparent;color:#A4505F;border-color:#C46F7E}"),
         swatches=[("#FFF8F7", "Фон", "Background"), ("#FBE6E6", "Бледа роза", "Pale rose"), ("#E8A8B2", "Роза", "Rose"),
                   ("#C46F7E", "Акцент", "Accent"), ("#3B2A2E", "Текст", "Text")]),
    dict(key="o", base="e", old_label="E · Бутиков, светъл", label="O · Пудра и шампанско", pal_title=PAL,
         desc=("Пудрено розово със златисто шампанско – по-топло и малко по-луксозно, върху бутиковия макет E.",
               "Powder pink with champagne gold – warmer and a touch more luxurious, on the boutique layout of E."),
         fonts="family=Lora:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600",
         vars={"--bg": "#FCF7F4", "--surface": "#FFFFFF", "--cream": "#F5E3DD", "--ink": "#2F2926", "--muted": "#75685F",
               "--line": "#EBDDD6", "--accent": "#B08D5C", "--accent-d": "#8A6A3E", "--ill": "#D9B8AD", "--star": "#B08D5C",
               "--nz-bg": "#F5E3DD", "--nz-fg": "#8A6A3E", "--ph1": "#F6EAE5", "--ph2": "#FBF3EF",
               "--display": '"Lora",Georgia,serif'},
         extra_css=(".hero h1{font-weight:500}.word h2{font-weight:500}.ticker{background:#2F2926}.ticker div{color:#E3C9A0}"
                    ".ticker span::after{color:#D9B8AD}"),
         swatches=[("#FCF7F4", "Фон", "Background"), ("#F5E3DD", "Пудра", "Powder"), ("#D9B8AD", "Пудрено розово", "Powder pink"),
                   ("#B08D5C", "Шампанско", "Champagne"), ("#2F2926", "Текст", "Text")]),
]


def run(ns):
    OUT.mkdir(parents=True, exist_ok=True)
    for d in PINK:
        html = recolour((ROOT / "docs" / d["base"] / "index.html").read_text(encoding="utf-8"), d)
        (OUT / d["key"]).mkdir(exist_ok=True)
        (OUT / d["key"] / "index.html").write_text(html, encoding="utf-8")
    cards = "".join(
        f'<a class="m" href="{d["key"]}/"><span class="sw">{"".join(f"<i style=background:{h}></i>" for h, _, _ in d["swatches"])}</span>'
        f'<b>{d["label"]}</b><span>{d["desc"][0]}</span><span class="en">{d["desc"][1]}</span></a>' for d in PINK)
    body = f'''<title>Ки-Дент · Розово</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;600;700&display=swap">
<style>:root{{--bg:#FBF6F5;--ink:#3A3033;--muted:#7A6A6D;--line:#EADDDB;--accent:#A4505F;color-scheme:light}}
body{{background:var(--bg);color:var(--ink);font:400 1rem/1.55 "Golos Text",system-ui,sans-serif}}
main{{max-width:46rem;margin:0 auto;padding:3rem max(16px,env(safe-area-inset-right,0px)) 4rem max(16px,env(safe-area-inset-left,0px))}}
h1{{font-size:clamp(1.8rem,5vw,2.4rem);margin:0 0 .4rem}}p{{color:var(--muted)}}a.back{{color:var(--accent)}}
.list{{display:grid;gap:.8rem;margin-top:2rem}}
.m{{display:flex;flex-direction:column;gap:.25rem;padding:1.1rem 1.3rem;background:#fff;border:1px solid var(--line);border-radius:14px;text-decoration:none;color:var(--ink)}}
.m:hover{{border-color:var(--accent)}}.m b{{font-size:1.15rem}}.m span{{color:var(--muted)}}.m .en{{font-size:.88rem}}
.sw{{display:flex;gap:4px;margin-bottom:.4rem}}.sw i{{flex:1;height:22px;border-radius:5px;border:1px solid rgba(0,0,0,.06)}}</style>
<main><p><a class="back" href="../">← Всички макети / All mock-ups</a></p>
<h1>Розово</h1>
<p>Светлият бутиков макет E в три много светли розови варианта.<br>The light boutique layout E in three very light pinks.</p>
<div class="list">{cards}</div></main>'''
    (OUT / "index.html").write_text(ns["site_doc"](body), encoding="utf-8")
    print("pink:", ", ".join(d["label"] for d in PINK))
