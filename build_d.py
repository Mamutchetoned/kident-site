"""Mock-up D (home page + one page per procedure) and the site index. Called from build.py."""
import json

from details import DETAILS
from diagrams import ANATOMY_LEGEND, anatomy, diagram

D_CSS = """/* Mock-up D: a calm "patient guide". The tooth cross-section is the hero image, so no photos are needed.
   Layout: two-column hero with the diagram; treatment index grouped by category; each treatment has a guide page with step diagrams. */
:root{--bg:#F5F9FA;--surface:#FFFFFF;--ink:#0F2A3A;--muted:#55707F;--line:#D5E1E6;--accent:#127C8C;--accent-soft:#E1F1F3;--coral:#E0664F;--coral-soft:#FCE9E4;
--star:#F0A21F;--err:#B3261E;--nz-bg:#E1F1F3;--nz-fg:#0D6370;--ph1:#E8F0F2;--ph2:#F0F5F6;--ill:#127C8C;
--enamel:#FBFDFF;--dentin:#F2DFC0;--pulp:#F0A3A0;--inflamed:#D8453B;--decay:#6B4A2E;--gum:#F3A7A6;--gum-red:#E0635D;--bone:#ECE4D6;
--mat:#8FD3E3;--gp:#E8894A;--metal:#B3BCC6;--metal-d:#6D7884;--porcelain:#FFFFFF;--zr:#F4FAFF;--tartar:#D8BE6E;--stain:#C08F4C;
--gel:#7FD0C8;--light:#3D8BFD;--tray:#3D8BFD;--fluor:#FFC23D;--clot:#B5524A;--putty:#8FD18C;--mirror:#CFE6F2;
--display:"Literata",Georgia,serif;--body:"Golos Text",system-ui,-apple-system,sans-serif;--r:18px;--r-s:10px;color-scheme:light}
body{background:var(--bg);color:var(--ink);font:400 1.02rem/1.62 var(--body)}
.w{max-width:72rem;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);text-wrap:balance;margin:0;font-weight:600;letter-spacing:-.01em}
h2{font-size:clamp(1.8rem,3.6vw,2.5rem)}
a{color:var(--accent)}
.btn{display:inline-flex;align-items:center;gap:.5rem;font:600 1rem var(--body);padding:.8rem 1.3rem;border-radius:99px;border:0;background:var(--accent);color:#fff;text-decoration:none;cursor:pointer}
.btn.ghost{background:transparent;color:var(--accent);border:1.5px solid var(--accent);padding:.6rem 1.1rem;margin-top:.6rem}
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--surface);border-bottom:1px solid var(--line)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--surface)}
.nav{display:flex;align-items:center;gap:1.3rem;padding-block:.75rem;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:.6rem;color:var(--ink);text-decoration:none}
.logo svg{width:30px;height:30px;color:var(--accent);--ill:var(--coral)}
.logo b{font:600 1.3rem var(--display)}
.nav nav{display:flex;gap:1.2rem;margin-left:auto}
.nav nav a{color:var(--ink);text-decoration:none;font-size:.95rem}
.nav .tel{font-weight:600;color:var(--ink);text-decoration:none;font-variant-numeric:tabular-nums}
@media(max-width:860px){.nav nav{display:none}.nav .lang{margin-left:auto}.nav .tel{display:none}}
.hero{display:grid;grid-template-columns:1.15fr .85fr;gap:3rem;align-items:center;padding-block:3.5rem}
.kicker{font-size:.85rem;font-weight:600;color:var(--accent);letter-spacing:.06em;text-transform:uppercase}
.hero h1{font-size:clamp(2.3rem,5vw,3.8rem);line-height:1.08;margin:.6rem 0 1rem}
.hero p{font-size:1.12rem;color:var(--muted);max-width:34rem}
.cta{display:flex;gap:1rem;flex-wrap:wrap;align-items:center;margin-top:1.6rem}
.cta .tel{font:600 1.25rem var(--display);color:var(--ink);text-decoration:none}
.badges{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:1.6rem}
.badge{padding:.4rem .8rem;border-radius:99px;background:var(--surface);border:1px solid var(--line);font-size:.9rem}
.badge.k{background:var(--coral-soft);border-color:transparent}
.fig{background:var(--surface);border-radius:var(--r);padding:1.4rem;border:1px solid var(--line)}
.fig .dg{width:100%;max-width:20rem;display:block;margin:0 auto}
.fig h3{font-size:1.05rem;margin-bottom:.8rem}
.legend{list-style:none;padding:0;margin:1rem 0 0;display:grid;gap:.35rem;font-size:.9rem}
.legend li{display:flex;gap:.6rem;align-items:center}
.legend i{flex:none;width:1rem;height:1rem;border-radius:4px;border:1px solid var(--line)}
@media(max-width:860px){.hero{grid-template-columns:1fr}}
section.s{padding-block:4rem}
.about{display:grid;grid-template-columns:.8fr 1.2fr;gap:3rem;align-items:center}
.about .ph{aspect-ratio:4/5;border-radius:var(--r)}
.about p{color:var(--muted);max-width:36rem;font-size:1.06rem}
@media(max-width:760px){.about{grid-template-columns:1fr}}
.kids{background:var(--coral-soft);border-radius:var(--r);padding:clamp(1.3rem,4vw,3rem);display:grid;grid-template-columns:1.2fr .8fr;gap:2.4rem;align-items:center}
.kids .lead{font:500 1.35rem/1.4 var(--display);margin:.8rem 0}
.kids ul{list-style:none;padding:0;margin:1rem 0 0;display:grid;gap:.5rem}
.kids li{display:flex;gap:.6rem}.kids li::before{content:"";flex:none;width:.6rem;height:.6rem;margin-top:.55rem;border-radius:50%;background:var(--coral)}
.kids .ph{aspect-ratio:1/1;border-radius:var(--r);background:var(--surface)}
.kids .links{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.2rem}
.kids .links a{background:var(--surface);border-radius:99px;padding:.4rem .9rem;text-decoration:none;color:var(--ink);font-size:.92rem}
@media(max-width:760px){.kids{grid-template-columns:1fr}}
.sec-head p{color:var(--muted);max-width:40rem}
.pgroup{margin-top:2.2rem}
.pg-h{font-size:1.25rem;margin-bottom:.9rem;padding-bottom:.5rem;border-bottom:1px solid var(--line)}
.pgroup.cat-kids .pg-h{color:var(--coral)}
.lgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(20rem,1fr));gap:.9rem}
@media(max-width:420px){.lgrid{grid-template-columns:1fr}}
.lcard{display:grid;grid-template-columns:56px 1fr;grid-template-rows:1fr auto;gap:.3rem 1rem;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:1rem 1.1rem;text-decoration:none;color:var(--ink);transition:border-color .15s,transform .15s}
.lcard:hover{border-color:var(--accent);transform:translateY(-2px)}
.li{grid-row:1/3;width:56px;height:56px;border-radius:14px;background:var(--accent-soft);display:grid;place-items:center}
.cat-kids .li{background:var(--coral-soft);--ill:var(--coral)}
.li svg{width:42px;height:42px}
.lt{display:flex;flex-direction:column;gap:.2rem;min-width:0}
.lt b{font-weight:600}.lt span{color:var(--muted);font-size:.9rem}
.lf{display:flex;justify-content:space-between;align-items:baseline;gap:.6rem;margin-top:.4rem;border-top:1px dashed var(--line);padding-top:.5rem}
.lp{font:600 1.2rem var(--display);font-variant-numeric:tabular-nums}.lp small{font:400 .78rem var(--body);color:var(--muted);margin-left:.3rem}
.lmore{color:var(--accent);font-weight:600;font-size:.9rem;white-space:nowrap}
.note{font-size:.88rem;color:var(--muted);max-width:46rem;margin-top:1.4rem}
.steps{list-style:none;padding:0;margin:1.6rem 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;counter-reset:s}
.steps li{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:1.2rem;counter-increment:s}
.steps li::before{content:counter(s);display:grid;place-items:center;width:2rem;height:2rem;border-radius:50%;background:var(--accent);color:#fff;font-weight:700;margin-bottom:.6rem}
.steps h3{font-size:1.08rem}.steps p{margin:.3rem 0 0;color:var(--muted);font-size:.93rem}
@media(max-width:860px){.steps{grid-template-columns:1fr 1fr}}@media(max-width:480px){.steps{grid-template-columns:1fr}}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1.4rem}
.rev{margin:0;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:1.3rem;display:flex;flex-direction:column;gap:.6rem}
.rev .stars{color:var(--star);letter-spacing:.1em}.rev blockquote{margin:0;flex:1}.rev figcaption{font-weight:600;font-size:.9rem}
@media(max-width:860px){.revs{grid-template-columns:1fr}}
.fbwrap{display:grid;grid-template-columns:1fr 1.3fr;gap:2.4rem;margin-top:2.6rem;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:clamp(1.2rem,4vw,2.4rem)}
.fbwrap h3{font-size:1.5rem}.fbwrap p{color:var(--muted)}
@media(max-width:760px){.fbwrap{grid-template-columns:1fr}}
.cinfo{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem;margin-top:1.6rem}
.cinfo h3{font:600 .82rem var(--body);text-transform:uppercase;letter-spacing:.08em;color:var(--accent);margin-bottom:.5rem}
.cinfo p{margin:.15rem 0}.cinfo .muted{color:var(--muted);font-size:.9rem}
.phone a{font:600 1.5rem var(--display);color:var(--ink);text-decoration:none}
.hours tr.today th,.hours tr.today td{color:var(--accent)}
@media(max-width:860px){.cinfo{grid-template-columns:1fr}}
footer{border-top:1px solid var(--line);padding-block:1.5rem 3rem;color:var(--muted);font-size:.88rem;margin-top:2rem}
/* procedure guide pages */
.crumbs{font-size:.88rem;color:var(--muted);padding-top:1.4rem;display:flex;gap:.4rem;flex-wrap:wrap}
.crumbs a{color:var(--muted)}
.phero{display:grid;grid-template-columns:1.3fr .7fr;gap:2.4rem;align-items:start;padding-block:1.4rem 2.4rem}
.phero .icon{width:72px;height:72px;border-radius:18px;background:var(--accent-soft);display:grid;place-items:center;margin-bottom:1rem}
.phero.cat-kids .icon{background:var(--coral-soft);--ill:var(--coral)}
.phero .icon svg{width:54px;height:54px}
.phero h1{font-size:clamp(2rem,4.4vw,3rem);line-height:1.1}
.phero .intro{font-size:1.15rem;color:var(--muted);max-width:40rem;margin-top:1rem}
.facts{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:1.2rem 1.3rem;display:grid;gap:.2rem}
.facts .row{display:flex;justify-content:space-between;gap:1rem;padding:.55rem 0;border-bottom:1px solid var(--line)}
.facts .row span{color:var(--muted)}
.facts .row b{text-align:right}
.facts .big{font:600 1.6rem var(--display)}
.facts .btn{justify-content:center;margin-top:.8rem}
.facts .nzrow{color:var(--nz-fg);background:var(--nz-bg);border-radius:8px;padding:.5rem .7rem;margin-top:.6rem;font-size:.9rem}
@media(max-width:860px){.phero{grid-template-columns:1fr}}
.two{display:grid;grid-template-columns:1.2fr .8fr;gap:2.4rem;align-items:start}
.two ul.when{list-style:none;padding:0;margin:1rem 0 0;display:grid;gap:.6rem}
.two ul.when li{display:flex;gap:.7rem;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:.8rem 1rem}
.two ul.when li::before{content:"✓";color:var(--accent);font-weight:700}
@media(max-width:860px){.two{grid-template-columns:1fr}}
.how{list-style:none;padding:0;margin:1.4rem 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:1rem;counter-reset:h}
.how li{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:1rem;counter-increment:h;display:flex;flex-direction:column;gap:.5rem}
.how .dg{width:100%;max-width:15rem;align-self:center;display:block}
.how h3{font-size:1.08rem;display:flex;gap:.55rem;align-items:center}
.how h3::before{content:counter(h);flex:none;display:grid;place-items:center;width:1.8rem;height:1.8rem;border-radius:50%;background:var(--accent);color:#fff;font:700 .9rem var(--body)}
.how p{margin:0;color:var(--muted);font-size:.94rem}
.after{list-style:none;padding:0;margin:1rem 0 0;display:grid;gap:.5rem;max-width:44rem}
.after li{padding:.7rem 1rem;border-left:3px solid var(--accent);background:var(--surface);border-radius:0 10px 10px 0}
.disc{font-size:.86rem;color:var(--muted);margin-top:2rem}
.pn{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;margin-top:2.6rem;padding-top:1.4rem;border-top:1px solid var(--line)}
.pn a{text-decoration:none;color:var(--ink);display:flex;flex-direction:column;max-width:45%}
.pn a small{color:var(--muted);font-size:.8rem}
.pn a.r{text-align:right;margin-left:auto}
"""


def run(ns):
    SITE, procs = ns["SITE"], ns["DATA"]["procs"]
    T, CLINIC, ICONS = ns["T"], ns["CLINIC"], ns["ICONS"]
    fonts = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
             '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,500;7..72,600&family=Golos+Text:wght@400;500;600;700&display=swap">\n')
    d = SITE / "d"
    (d / "p").mkdir(parents=True, exist_ok=True)
    (d / "style.css").write_text(D_CSS + ns["FORM_CSS"], encoding="utf-8")
    (d / "app.js").write_text(ns["SHARED_JS"].replace("__DATA__", json.dumps(ns["DATA"], ensure_ascii=False)), encoding="utf-8")

    def header(prefix):
        links = "".join(f'<a href="{prefix}index.html#{h}" data-t="nav_{h}"></a>' for h in ("about", "kids", "prices", "reviews", "contact"))
        return (f'<div class="mockbar"><a href="{prefix}../" style="color:inherit" data-t="all_mockups"></a> · <span data-t="mock"></span> D · Наръчник за пациента</div>'
                f'<header class="top"><div class="w nav"><a class="logo" href="{prefix}index.html">{ICONS["child"]}<b data-bi="Ки-Дент|Ki-Dent"></b></a>'
                f'<nav>{links}</nav><a class="tel" href="tel:{CLINIC["phone_intl"]}">{CLINIC["phone"]}</a>{ns["lang_toggle"]()}</div></header>')

    legend = "".join(f'<li><i style="background:var({v})"></i><span data-bi="{t}"></span></li>' for v, t in ANATOMY_LEGEND)
    anat = (f'<div class="fig"><h3 data-t="anatomy_title"></h3>{anatomy()}<ul class="legend">{legend}</ul></div>')
    footer = (f'<footer class="w"><b data-bi="Ки-Дент · д-р Ирена Христова|Ki-Dent · Dr Irena Hristova"></b> · '
              f'<span data-bi="{CLINIC["address_bg"]}|{CLINIC["address_en"]}"></span> · {CLINIC["phone"]}</footer>')

    def doc(title, prefix, body):
        return ns["site_doc"](f'<title>{title}</title>\n{fonts}<link rel="stylesheet" href="{prefix}style.css">\n'
                              + body + f'\n<script src="{prefix}app.js"></script>\n')

    kid_links = "".join(f'<a href="p/{p["key"]}.html" data-bi="{p["name"][0]}|{p["name"][1]}"></a>' for p in procs if p["cat"] == "kids")
    home = f'''{header("")}
<main id="top">
<div class="w hero">
  <div><div class="kicker" data-t="hero_kicker"></div>
    <h1 data-bi="Разбираемо лечение, без изненади|Dental care you can understand, with no surprises"></h1>
    <p data-bi="При д-р Ирена Христова знаете какво ще се случи още преди да седнете на стола. Тук ще намерите всяка процедура обяснена стъпка по стъпка, с цена.|With Dr Irena Hristova you know what will happen before you sit in the chair. Every treatment is explained here step by step, with its price."></p>
    <div class="cta"><a class="btn" href="#prices" data-t="services"></a><a class="tel" href="tel:{CLINIC["phone_intl"]}">{CLINIC["phone"]}</a></div>
    <div class="badges"><span class="badge">★ {CLINIC["rating"]} · {CLINIC["reviews"]} <span data-t="reviews_word"></span> <span data-t="rating_label"></span></span>
      <span class="badge" data-t="nzok"></span><span class="badge k" data-t="kids_welcome"></span></div></div>
  {anat}
</div>
<section class="s" id="about"><div class="w about">{ns["ph"]("photo_doctor")}
  <div><h2 data-t="about_title"></h2><p data-t="about_p1"></p><p data-t="about_p2"></p></div></div></section>
<section id="kids"><div class="w"><div class="kids">
  <div><h2 data-t="kids_title"></h2><p class="lead" data-t="kids_lead"></p><p data-t="kids_p"></p>
    <ul><li data-t="kids_b1"></li><li data-t="kids_b2"></li><li data-t="kids_b3"></li><li data-t="kids_b4"></li></ul>
    <div class="links">{kid_links}</div></div>
  {ns["ph"]("photo_wall")}</div></div></section>
<section class="s" id="prices"><div class="w">
  <div class="sec-head"><h2 data-t="prices_title"></h2><p data-t="prices_lead"></p></div>
  <div data-prices="links"></div><p class="note" data-t="nzok_note"></p>
  <h2 style="margin-top:3.6rem" data-t="steps_title"></h2><ol class="steps">{ns["steps"]()}</ol>
</div></section>
<section class="s" id="reviews" style="padding-top:0"><div class="w">
  <h2 data-t="reviews_title"></h2><p class="note" data-t="reviews_note"></p><div class="revs" data-reviews></div>
  <div class="fbwrap"><div><h3 data-t="fb_title"></h3><p data-t="fb_lead"></p></div>{ns["feedback_form"]()}</div>
</div></section>
<section class="s" id="contact" style="padding-top:0"><div class="w"><h2 data-t="contact_title"></h2>{ns["contact_block"]()}</div></section>
</main>
{footer}'''
    (d / "index.html").write_text(doc("Ки-Дент · Макет D", "", home), encoding="utf-8")

    money = lambda p, li: (("от " if li == 0 else "from ") if p["from"] else "") + (f'{p["price"]} €' if li == 0 else f'€{p["price"]}')
    for i, p in enumerate(procs):
        det = DETAILS[p["key"]]
        prev, nxt = procs[i - 1] if i else None, procs[i + 1] if i + 1 < len(procs) else None
        bi = lambda pair: f'data-bi="{pair[0]}|{pair[1]}"'
        unit = p.get("unit") or ["", ""]
        price_bi = f'{money(p, 0)} {unit[0]}|{money(p, 1)} {unit[1]}'
        nz = '<div class="nzrow" data-t="nzok_yes"></div>' if p["nzok"] else ""
        when = "".join(f"<li {bi(w)}></li>" for w in det["when"])
        how = "".join(f'<li>{diagram(st["layers"], st["t"][0])}<h3 {bi(st["t"])}></h3><p {bi(st["d"])}></p></li>' for st in det["steps"])
        after = "".join(f"<li {bi(a)}></li>" for a in det["after"])
        pn = ""
        if prev:
            pn += f'<a href="{prev["key"]}.html"><small data-t="prev"></small><span {bi(prev["name"])}></span></a>'
        if nxt:
            pn += f'<a class="r" href="{nxt["key"]}.html"><small data-t="next"></small><span {bi(nxt["name"])}></span></a>'
        body = f'''{header("../")}
<main class="w">
  <div class="crumbs"><a href="../index.html" data-t="home"></a> / <a href="../index.html#prices" data-t="services"></a> / <span {bi(p["name"])}></span></div>
  <div class="phero cat-{p["cat"]}">
    <div><div class="icon">{ICONS[p["icon"]]}</div><h1 {bi(p["name"])}></h1><p class="intro" {bi(det["intro"])}></p></div>
    <aside class="facts">
      <div class="row"><span data-t="price"></span><b class="big" data-bi="{price_bi}"></b></div>
      <div class="row"><span data-t="duration"></span><b {bi(p["time"])}></b></div>
      {nz}
      <a class="btn" href="tel:{CLINIC["phone_intl"]}"><span data-t="book"></span> · {CLINIC["phone"]}</a>
    </aside>
  </div>
  <section class="two"><div><h2 data-t="when_title"></h2><ul class="when">{when}</ul></div>{anat}</section>
  <section style="margin-top:3rem"><h2 data-t="how_title"></h2><ol class="how">{how}</ol><p class="note" data-t="diagram_note"></p></section>
  <section style="margin-top:2.6rem"><h2 data-t="after_title"></h2><ul class="after">{after}</ul></section>
  <p class="disc" data-t="disclaimer"></p>
  <nav class="pn">{pn}</nav>
</main>
{footer}'''
        (d / "p" / f'{p["key"]}.html').write_text(doc(f'{p["name"][0]} · Ки-Дент', "../", body), encoding="utf-8")
    print("D:", len(procs), "procedure pages")

    cards = [("a", "A · Светло и топло", "Приветлив, семеен вид с акцент върху децата.", "Warm and family-friendly, with children up front."),
             ("b", "B · Чисто и модерно", "Изчистен и прецизен, с панел „отворено сега“.", "Clean and precise, with an 'open now' panel."),
             ("c", "C · Бутиков кабинет", "Тъмен, спокоен, луксозен вид.", "Dark, quiet and premium."),
             ("d", "D · Наръчник за пациента", "Всяка процедура има своя страница със схеми стъпка по стъпка.", "Every treatment has its own page with step-by-step diagrams."),
             ("e", "E · Бутиков, светъл", "Топъл слонова кост, елегантен шрифт, атмосфера на бутиков хотел. Светлият вариант на C.", "Warm ivory and an elegant serif, like a boutique hotel. The light version of C."),
             ("f", "F · Скандинавски, мента", "Въздушно сиво и мента, номерирани услуги, ценоразпис в раздели, въпроси и отговори.", "Airy grey and mint, numbered services, tabbed price list, FAQ."),
             ("g", "G · Семеен, светлосин", "Светлосин, „отворено сега“ най-горе, акцент върху семейството и НЗОК.", "Pale blue, 'open now' at the top, focused on families and the NHIF."),
             ("h", "H · Егейско море", "Варосано бяло и гръцко синьо, къщичка със син купол, вълни и меандър.", "Whitewash and Greek blue, a blue-dome house, waves and a Greek key."),
             ("i", "I · Савана и джунгла", "Пясък и охра, залез над акации, тропически листа около детския раздел.", "Sand and ochre, a sunset over acacias, jungle leaves around the children's section.")]
    items = "".join(f'<a class="m" href="{k}/"><b>{t}</b><span>{bg}</span><span class="en">{en}</span></a>' for k, t, bg, en in cards)
    # The colour series (J–L from her photos, M–O pink) as option cards too, with their swatches.
    from build_p import DESIGNS
    from build_pink import PINK

    def series(folder, designs):
        return "".join(
            f'<a class="m" href="{folder}/{d["key"]}/"><span class="sw">'
            f'{"".join(f"<i style=background:{h}></i>" for h, _, _ in d["swatches"])}</span>'
            f'<b>{d["label"]}</b><span>{d["desc"][0]}</span><span class="en">{d["desc"][1]}</span></a>' for d in designs)
    index = f'''<title>Ки-Дент · Макети на сайта</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;600;700&display=swap">
<style>:root{{--bg:#F5F9FA;--ink:#0F2A3A;--muted:#55707F;--line:#D5E1E6;--accent:#127C8C;color-scheme:light}}
body{{background:var(--bg);color:var(--ink);font:400 1rem/1.55 "Golos Text",system-ui,sans-serif}}
main{{max-width:46rem;margin:0 auto;padding:3rem max(16px,env(safe-area-inset-right,0px)) 4rem max(16px,env(safe-area-inset-left,0px))}}
h1{{font-size:clamp(1.8rem,5vw,2.4rem);margin:0 0 .4rem}}p{{color:var(--muted)}}
.list{{display:grid;gap:.8rem;margin-top:2rem}}
.m{{display:flex;flex-direction:column;gap:.2rem;padding:1.1rem 1.3rem;background:#fff;border:1px solid var(--line);border-radius:14px;text-decoration:none;color:var(--ink)}}
.m:hover{{border-color:var(--accent)}}.m b{{font-size:1.15rem}}.m span{{color:var(--muted)}}.m .en{{font-size:.88rem}}
h2{{font-size:1.35rem;margin:3rem 0 .2rem;scroll-margin-top:1rem}}
.toc{{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.2rem}}
.toc a{{padding:.4rem .85rem;border-radius:99px;background:#fff;border:1px solid var(--line);color:var(--ink);text-decoration:none;font-weight:600;font-size:.9rem}}
.sw{{display:flex;gap:4px;margin-bottom:.4rem}}.sw i{{flex:1;height:22px;border-radius:5px;border:1px solid rgba(0,0,0,.06)}}</style>
<main><h1>Ки-Дент · д-р Ирена Христова</h1>
<p>Петнадесет варианта на сайта в три групи. Цените са по ценоразписа от 01.01.2027 г.; снимките и текстовете са примерни.<br>Fifteen website mock-ups in three groups. Prices follow the price list valid from 1 Jan 2027; photos and texts are drafts.</p>
<nav class="toc"><a href="#main">A–I · Макети</a><a href="#personal">J–L · Любимите ѝ цветове</a><a href="#pink">M–O · Розово</a></nav>
<h2 id="main">A–I · Макети</h2>
<p>E, F и G са по идеи от популярни сайтове на кабинети в САЩ, Великобритания и Европа; H и I са вдъхновени от морето и Гърция и от Африка.<br>E, F and G draw on popular practice sites in the US, UK and Europe; H and I are inspired by the Greek sea and by Africa.</p>
<div class="list">{items}</div>
<h2 id="personal">J–L · По любимите ѝ цветове</h2>
<p>Цветовете на дрехите ѝ, морето и небето от нейните снимки.<br>Colours from her clothes, the sea and the sky in her own photos.</p>
<div class="list">{series("personal", DESIGNS)}</div>
<h2 id="pink">M–O · Розово</h2>
<p>Светлият бутиков макет E в три много светли розови варианта.<br>The light boutique layout E in three very light pinks.</p>
<div class="list">{series("pink", PINK)}</div></main>'''
    (SITE / "index.html").write_text(ns["site_doc"](index), encoding="utf-8")
    (SITE / ".nojekyll").write_text("")
