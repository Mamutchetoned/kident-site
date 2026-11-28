"""Mock-ups H and I: themes from the dentist's own loves. Called from build.py.

H  Aegean: whitewash + Greek blue, a Cycladic blue-dome house framing the photo, waves, a Greek-key border,
   a "little sea adventure" kids panel, price cards with category chips.
I  Savanna & jungle: warm sand, sunset sky, the doctor's photo as the sun setting behind acacias,
   a jungle-leaf kids band, tabbed price list, a "trail" of steps, FAQ.
Both stay light and calm: the theme lives in colour, shapes and a few illustrations, not in cartoons.
"""
from build_e import EXTRA_JS, FAQ, FONTS, RQ_CSS, faq, make_page, rq_form  # noqa: F401

NEW_T = {
    "photo_sea": ("Снимка: кабинетът или морски пейзаж", "Photo: the practice or a seascape"),
    "photo_savanna": ("Снимка на д-р Христова", "Photo of Dr Hristova"),
}

# ---------------------------------------------------------------- shared SVG pieces
WAVE = ('<svg class="wave" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">'
        '<path d="M0 50 C180 90 360 10 540 50 C720 90 900 10 1080 50 C1260 90 1350 30 1440 45 L1440 90 L0 90Z" fill="var(--w1)"/>'
        '<path d="M0 66 C200 96 380 36 600 66 C820 96 1000 40 1200 64 C1320 78 1400 60 1440 62 L1440 90 L0 90Z" fill="var(--w2)"/></svg>')

MEANDER = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='20' fill='none' "
           "stroke='%231F5FA6' stroke-width='2'%3E%3Cpath d='M0 1H24M0 19H24M4 19V5H18V15H9V9H14'/%3E%3C/svg%3E\")")

FISH = '''<svg class="sea-deco" viewBox="0 0 600 400" aria-hidden="true">
<g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="3">
<g transform="translate(470 60)" stroke="var(--accent)"><path d="M0 20C12 2 42 2 56 20 42 38 12 38 0 20Z" fill="var(--sea-soft)"/><path d="M0 20-14 8v24Z" fill="var(--sea-soft)"/><circle cx="42" cy="17" r="2.5" fill="var(--accent)"/></g>
<g transform="translate(520 150) scale(.7)" stroke="var(--bougain)"><path d="M0 20C12 2 42 2 56 20 42 38 12 38 0 20Z" fill="#FBE4EE"/><path d="M0 20-14 8v24Z" fill="#FBE4EE"/><circle cx="42" cy="17" r="2.5" fill="var(--bougain)"/></g>
<g transform="translate(500 320)" stroke="var(--ochre)"><path d="M0 30C0 10 14 0 30 0s30 10 30 30Z" fill="#FBF0D9"/><path d="M30 30V2M15 30 20 5M45 30 40 5M5 30 10 14M55 30 50 14"/><path d="M22 30h16l-4 8h-8Z" fill="#FBF0D9"/></g>
<g stroke="var(--sea)"><circle cx="455" cy="130" r="6"/><circle cx="440" cy="105" r="4"/><circle cx="448" cy="86" r="2.5"/><circle cx="575" cy="260" r="5"/><circle cx="560" cy="238" r="3"/></g>
<path d="M430 390c10-30-6-50 6-80M450 390c-8-24 10-40 2-66" stroke="var(--olive)" stroke-width="4"/>
</g></svg>'''

ACACIA_SYMBOL = ('<symbol id="acacia" viewBox="0 0 200 130"><path d="M96 130 99 74 86 54 90 52 101 67 110 50 114 52 104 74 105 130Z"/>'
                 '<ellipse cx="100" cy="50" rx="66" ry="11"/><ellipse cx="74" cy="43" rx="34" ry="8"/><ellipse cx="126" cy="44" rx="36" ry="8"/>'
                 '<ellipse cx="100" cy="38" rx="28" ry="6"/></symbol>')

SAVANNA = f'''<svg class="savanna" viewBox="0 0 1200 320" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs>{ACACIA_SYMBOL}</defs>
<g fill="var(--earth)">
<use href="#acacia" x="40" y="160" width="260" height="170"/>
<use href="#acacia" x="300" y="215" width="130" height="85"/>
<use href="#acacia" x="900" y="150" width="300" height="190"/>
<use href="#acacia" x="790" y="225" width="100" height="66"/>
<path d="M0 278C200 266 420 286 620 276S1000 268 1200 280V320H0Z"/>
<path d="M120 280l6-18 4 18 5-14 3 14M520 280l5-16 4 16 5-12 3 12M700 279l5-15 4 15 4-11 3 11M1080 282l6-17 4 17 5-13 3 13" stroke="var(--earth)" stroke-width="3" fill="none"/>
</g>
<g fill="none" stroke="var(--earth)" stroke-width="2.4" stroke-linecap="round" opacity=".55">
<path d="M560 70q8-7 16 0q8-7 16 0"/><path d="M610 95q6-5 12 0q6-5 12 0"/></g>
</svg>'''

LEAF = "M0 0C34-46 106-46 140 0 106 46 34 46 0 0Z"


def leaves(cls, color, items):
    gs = "".join(f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="{LEAF}" fill="{c}"/>'
                 f'<path d="M6 0H132" stroke="rgba(255,255,255,.35)" stroke-width="3"/></g>'
                 for x, y, r, s, c in items)
    return f'<svg class="{cls}" viewBox="0 0 300 300" aria-hidden="true">{gs}</svg>'


def run(ns):
    T, CLINIC, ICONS = ns["T"], ns["CLINIC"], ns["ICONS"]
    T.update(NEW_T)
    ph, lang_toggle, feedback_form, contact_block, steps, nav_links = (
        ns["ph"], ns["lang_toggle"], ns["feedback_form"], ns["contact_block"], ns["steps"], ns["nav_links"])
    FORM_CSS = ns["FORM_CSS"]
    page = make_page(ns)
    tel = f'<a class="tel" href="tel:{CLINIC["phone_intl"]}">{CLINIC["phone"]}</a>'
    rating = f'★ {CLINIC["rating"]}'
    rv = f'{CLINIC["reviews"]} <span data-t="reviews_word"></span> <span data-t="rating_label"></span>'
    footer = '<footer class="w"><span data-bi="Ки-Дент · д-р Ирена Христова|Ki-Dent · Dr Irena Hristova"></span> · <span data-t="footer"></span></footer>'

    # ------------------------------------------------------------ H: Aegean
    H_CSS = FONTS + """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Forum&family=Commissioner:wght@400;500;600;700&display=swap">
<style>
/* Layout: Cycladic island. Whitewashed page, Greek-blue accents; hero = sky with sun + a blue-dome house whose arched window holds
   the doctor's photo, sea waves below; Greek-key border strips; kids panel as a "little sea adventure"; price cards with chips;
   contact on a deep-sea band with waves on top */
:root{--bg:#FBFAF6;--surface:#FFFFFF;--sand:#F3EBDC;--ink:#0E2F55;--text:#2E4A66;--muted:#5E7690;--line:#DCE5EE;--accent:#1F5FA6;
--sea:#3FA7C4;--sea-soft:#E4F3F8;--bougain:#C23B78;--ochre:#D99A2B;--olive:#7C8C4A;--deep:#0C2D52;
--ill:#3FA7C4;--star:#D99A2B;--err:#B3261E;--nz-bg:#E4F3F8;--nz-fg:#1F5FA6;--ph1:#E8F1F7;--ph2:#F1F6FA;
--display:"Forum","Times New Roman",serif;--body:"Commissioner",system-ui,sans-serif;--r:22px;--r-s:12px;color-scheme:light}
body{background:var(--bg);color:var(--text);font:400 1.02rem/1.65 var(--body)}
.w{max-width:72rem;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);font-weight:400;color:var(--ink);text-wrap:balance;margin:0;letter-spacing:.01em}
h2{font-size:clamp(2.1rem,4.4vw,3.1rem);line-height:1.08}
h3{font-family:var(--body);font-weight:700}
.kick{font-size:.82rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}
.btn{display:inline-flex;align-items:center;gap:.5rem;font:600 1rem var(--body);padding:.85rem 1.45rem;border-radius:99px;border:0;background:var(--accent);color:#fff;text-decoration:none;cursor:pointer}
.btn.ghost{background:transparent;color:var(--accent);border:1.5px solid var(--accent);padding:.6rem 1.1rem;margin-top:.6rem}
.key{height:20px;background:var(--bg) """ + MEANDER + """ repeat-x center;opacity:.85}
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:color-mix(in srgb,var(--bg) 94%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.mockbar{background:var(--accent);color:#fff}
.nav{display:flex;align-items:center;gap:1.3rem;padding-block:.75rem;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:.55rem;font:400 1.6rem var(--display);color:var(--ink);text-decoration:none}
.logo i{display:inline-block;width:30px;height:15px;border-radius:30px 30px 0 0;background:var(--accent);position:relative;top:-2px}
.nav nav{display:flex;gap:1.2rem;margin-left:auto}
.nav nav a{color:var(--ink);text-decoration:none;font-weight:500}
.nav .btn{padding:.6rem 1.1rem;font-size:.92rem}
@media(max-width:900px){.nav nav{display:none}.nav .lang{margin-left:auto}}
@media(max-width:520px){.nav .btn{display:none}}
.hero{position:relative;background:linear-gradient(180deg,#E6F3FA 0%,#F4FAFC 55%,var(--bg) 100%);overflow:hidden}
.hero .sun{position:absolute;width:min(34vw,26rem);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#FCE7A8 0%,#FCE7A8 55%,rgba(252,231,168,0) 70%);right:4%;top:-6%}
.hero .w{position:relative;display:grid;grid-template-columns:1.1fr .9fr;gap:3rem;align-items:end;padding-block:3.5rem 0}
.hero h1{font-size:clamp(2.8rem,6.6vw,5.2rem);line-height:1;margin:.8rem 0 1.1rem}
.hero h1 em{font-style:normal;color:var(--accent)}
.hero p{font-size:1.12rem;max-width:32rem}
.cta{display:flex;gap:1rem;flex-wrap:wrap;align-items:center;margin-top:1.6rem}
.cta .tel{font:400 1.5rem var(--display);color:var(--ink);text-decoration:none}
.badges{display:flex;gap:.5rem;flex-wrap:wrap;margin:1.6rem 0 3.5rem}
.badge{padding:.4rem .85rem;border-radius:99px;background:var(--surface);border:1px solid var(--line);font-size:.9rem;color:var(--ink)}
.badge.k{background:#FBE4EE;border-color:transparent}
.house{width:100%;max-width:25rem;margin:0 auto;position:relative;z-index:1}
.dome{width:62%;margin:0 auto;aspect-ratio:2/1;border-radius:999px 999px 0 0;background:var(--accent);position:relative}
.dome::before{content:"";position:absolute;left:50%;top:-22px;width:4px;height:24px;background:var(--accent);transform:translateX(-50%)}
.wall{background:#fff;border-radius:14px 14px 0 0;padding:1.3rem 1.3rem 0;box-shadow:0 30px 60px -30px rgba(14,47,85,.35)}
.wall .ph{aspect-ratio:4/5;border-radius:999px 999px 0 0;border-color:#C9D9E6}
.wave{display:block;width:100%;height:clamp(40px,7vw,90px);margin-top:-1px;position:relative;z-index:2}
.hero .wave{--w1:#BFE1EE;--w2:var(--sea)}
@media(max-width:860px){.hero .w{grid-template-columns:1fr}.badges{margin-bottom:2rem}.house{max-width:20rem}}
.seaband{background:var(--sea);height:18px}
section.s{padding-block:5rem}
.about{display:grid;grid-template-columns:.85fr 1.15fr;gap:3.5rem;align-items:center}
.about .ph{aspect-ratio:1/1;border-radius:50%;border:10px solid #fff;box-shadow:0 0 0 1px var(--line)}
.about p{font-size:1.06rem;max-width:36rem}
.about p.first{font:400 1.6rem/1.35 var(--display);color:var(--ink)}
@media(max-width:820px){.about{grid-template-columns:1fr}.about .ph{max-width:20rem;width:100%;margin:0 auto}}
.kids{position:relative;overflow:hidden;background:var(--sea-soft);border-radius:var(--r);padding:clamp(1.6rem,5vw,3.6rem)}
.kids>div{position:relative;z-index:1;max-width:36rem}
.kids .lead{font:400 1.5rem/1.35 var(--display);color:var(--ink);margin:.9rem 0}
.kids ul{list-style:none;padding:0;margin:1.2rem 0 0;display:grid;gap:.55rem}
.kids li{display:flex;gap:.65rem}.kids li::before{content:"";flex:none;width:.75rem;height:.75rem;margin-top:.45rem;border-radius:50%;border:2px solid var(--accent);background:#fff}
.sea-deco{position:absolute;right:0;top:0;height:100%;width:auto;max-width:60%;opacity:.95}
@media(max-width:760px){.sea-deco{opacity:.35}}
.sec-head p{max-width:36rem;margin:.5rem 0 0}
.chips{display:flex;gap:.5rem;flex-wrap:wrap;margin:1.6rem 0 1.4rem}
.chip{font:500 .92rem var(--body);padding:.5rem 1rem;border-radius:99px;border:1px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer}
.chip[aria-pressed=true]{background:var(--accent);color:#fff;border-color:var(--accent)}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(15.5rem,1fr));gap:1rem}
.pcard{background:var(--surface);border:1px solid var(--line);border-top:4px solid var(--accent);border-radius:16px;padding:1.3rem;display:flex;flex-direction:column;gap:.5rem}
.pcard.cat-kids{border-top-color:var(--bougain)}
.pcard .pill{width:56px;height:56px;border-radius:50%;background:var(--sea-soft);display:grid;place-items:center;color:var(--ink)}
.pcard .pill svg{width:40px;height:40px}
.pcard h3{font-size:1.08rem;color:var(--ink)}
.pcard p{margin:0;color:var(--muted);font-size:.92rem;flex:1}
.pmeta{display:flex;justify-content:space-between;align-items:center;font-size:.85rem;color:var(--muted)}
.pprice{font:400 1.7rem var(--display);color:var(--accent);border-top:1px dashed var(--line);padding-top:.5rem}
.pprice small{font:400 .78rem var(--body);color:var(--muted);margin-left:.35rem}
.note{font-size:.88rem;color:var(--muted);margin-top:1.2rem;max-width:48rem}
.steps{list-style:none;padding:0;margin:2rem 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:1.4rem;counter-reset:s;position:relative}
.steps::before{content:"";position:absolute;left:1.6rem;right:1.6rem;top:1.6rem;border-top:2px dashed var(--sea)}
.steps li{counter-increment:s;position:relative}
.steps li::before{content:counter(s);display:grid;place-items:center;width:3.2rem;height:3.2rem;border-radius:50%;background:#fff;border:2px solid var(--accent);color:var(--accent);font:400 1.5rem var(--display);margin-bottom:.8rem}
.steps h3{font-size:1.05rem}.steps p{margin:.25rem 0 0;color:var(--muted);font-size:.92rem}
@media(max-width:860px){.steps{grid-template-columns:1fr 1fr}.steps::before{display:none}}@media(max-width:480px){.steps{grid-template-columns:1fr}}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1.8rem}
.rev{margin:0;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:1.5rem;display:flex;flex-direction:column;gap:.6rem}
.rev .stars{color:var(--star);letter-spacing:.12em}.rev blockquote{margin:0;flex:1;font:400 1.2rem/1.4 var(--display);color:var(--ink)}.rev figcaption{font-weight:600;font-size:.9rem}
@media(max-width:860px){.revs{grid-template-columns:1fr}}
.fbwrap{margin-top:3rem;display:grid;grid-template-columns:1fr 1.3fr;gap:2.4rem;background:var(--sand);border-radius:var(--r);padding:clamp(1.2rem,4vw,2.6rem)}
.fbwrap h3{font:400 2rem var(--display)}.fbwrap p{color:var(--muted)}
@media(max-width:860px){.fbwrap{grid-template-columns:1fr}}
.contact{background:var(--deep);color:#DDE8F3;padding-block:1rem 4.5rem;--line:rgba(255,255,255,.16);--muted:#A8BED3}
.contact-wave{--w1:#2F6EA8;--w2:var(--deep);background:var(--bg)}
.contact h2{color:#fff}
.cinfo{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem;margin-top:2rem}
.cinfo h3{font-size:.8rem;letter-spacing:.14em;text-transform:uppercase;color:#8FD0E6;margin-bottom:.6rem}
.cinfo p{margin:.2rem 0}.cinfo .muted{color:var(--muted);font-size:.9rem}
.contact .phone a{font:400 2rem var(--display);color:#fff;text-decoration:none}
.contact .btn.ghost{color:#fff;border-color:#8FD0E6}
.contact .hours tr.today{color:#8FD0E6}
@media(max-width:860px){.cinfo{grid-template-columns:1fr}}
footer{padding-block:2rem 3rem;color:var(--muted);font-size:.86rem}
""" + FORM_CSS + RQ_CSS + "</style>\n"

    H_BODY = f'''<div class="mockbar"><span data-t="mock"></span> H · Егейско море</div>
<header class="top"><div class="w nav"><a class="logo" href="#top"><i></i><span data-bi="Ки-Дент|Ki-Dent"></span></a>
  <nav>{nav_links()}</nav>{lang_toggle()}<a class="btn" href="#contact" data-t="book"></a></div></header>
<main id="top">
<div class="hero"><div class="sun"></div><div class="w">
  <div><div class="kick" data-t="hero_kicker"></div>
    <h1><span data-bi="Спокойно|Calm"></span> <em data-bi="като морето|as the sea"></em></h1>
    <p data-bi="Светъл, тих кабинет, в който д-р Ирена Христова лекува възрастни и деца без бързане – с ясен план и цена, преди да започнем.|A bright, quiet practice where Dr Irena Hristova treats adults and children without rushing – with a clear plan and price before we start."></p>
    <div class="cta"><a class="btn" href="#contact" data-t="book"></a>{tel}</div>
    <div class="badges"><span class="badge">{rating} · {rv}</span><span class="badge" data-t="nzok"></span><span class="badge k" data-t="kids_welcome"></span></div></div>
  <div class="house"><div class="dome"></div><div class="wall">{ph("photo_doctor")}</div></div>
</div>{WAVE}</div>
<div class="key" role="presentation"></div>
<section class="s" id="about"><div class="w about">{ph("photo_sea")}
  <div><div class="kick" data-t="about_title"></div><p class="first" data-t="about_p1"></p><p data-t="about_p2"></p></div></div></section>
<section id="kids"><div class="w"><div class="kids">{FISH}
  <div><div class="kick" data-t="kids_title"></div><h2 data-bi="Малко морско приключение|A little sea adventure"></h2>
    <p class="lead" data-t="kids_lead"></p><p data-t="kids_p"></p>
    <ul><li data-t="kids_b1"></li><li data-t="kids_b2"></li><li data-t="kids_b3"></li><li data-t="kids_b4"></li></ul></div></div></div></section>
<section class="s" id="prices"><div class="w">
  <div class="sec-head"><div class="kick" data-t="nav_prices"></div><h2 data-t="prices_title"></h2><p data-t="prices_lead"></p></div>
  <div class="chips" data-chips></div><div class="pgrid" data-prices="cards"></div><p class="note" data-t="nzok_note"></p>
  <h2 style="margin-top:4.5rem" data-t="steps_title"></h2><ol class="steps">{steps()}</ol></div></section>
<div class="key" role="presentation"></div>
<section class="s" id="reviews"><div class="w"><div class="kick" data-t="nav_reviews"></div><h2 data-t="reviews_title"></h2><p class="note" data-t="reviews_note"></p>
  <div class="revs" data-reviews></div>
  <div class="fbwrap"><div><h3 data-t="fb_title"></h3><p data-t="fb_lead"></p></div>{feedback_form()}</div></div></section>
<div class="contact-wave">{WAVE}</div>
<section class="contact" id="contact"><div class="w"><h2 data-t="contact_title"></h2>{contact_block()}</div></section>
</main>
{footer}
'''

    # ------------------------------------------------------------ I: savanna & jungle
    I_CSS = FONTS + """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,500;0,700;0,800;1,500&family=Alegreya+Sans:wght@400;500;700&display=swap">
<style>
/* Layout: warm savanna. Sand page; hero = sunset sky where the doctor's round photo is the sun sinking behind acacia silhouettes;
   earthy stat strip; jungle-green kids band framed by big leaves; tabbed price list on a sand card; steps as a trail; FAQ;
   contact on a deep-jungle band with leaves */
:root{--bg:#F8F1E4;--surface:#FFFBF4;--sand2:#EFE2C9;--ink:#2B2118;--text:#4A3B2C;--muted:#7A6652;--line:#E4D4B9;--accent:#B4532A;--accent-d:#923F1C;
--ochre:#D9962F;--acacia:#5B7B3A;--jungle:#1F4A33;--jungle-soft:#E3ECDC;--earth:#3A2A1D;--on-accent:#fff;
--ill:#D9962F;--star:#D9962F;--err:#A3362B;--nz-bg:#E3ECDC;--nz-fg:#1F4A33;--ph1:#F1E3CB;--ph2:#F6EBD8;
--display:"Alegreya",Georgia,serif;--body:"Alegreya Sans",system-ui,sans-serif;--r:24px;--r-s:12px;color-scheme:light}
body{background:var(--bg);color:var(--text);font:400 1.1rem/1.6 var(--body)}
.w{max-width:72rem;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);color:var(--ink);text-wrap:balance;margin:0}
h2{font-size:clamp(2rem,4.4vw,3rem);font-weight:800;line-height:1.08}
h3{font-weight:700}
.kick{font-size:.84rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}
.btn{display:inline-flex;align-items:center;gap:.5rem;font:700 1.02rem var(--body);padding:.85rem 1.45rem;border-radius:99px;border:0;background:var(--accent);color:#fff;text-decoration:none;cursor:pointer}
.btn.ghost{background:transparent;color:var(--accent);border:1.5px solid var(--accent);padding:.6rem 1.1rem;margin-top:.6rem}
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:color-mix(in srgb,var(--bg) 94%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.mockbar{background:var(--jungle);color:#F8F1E4}
.nav{display:flex;align-items:center;gap:1.3rem;padding-block:.75rem;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:.6rem;font:800 1.55rem var(--display);color:var(--ink);text-decoration:none}
.logo i{display:inline-block;width:30px;height:30px;border-radius:50%;background:linear-gradient(var(--ochre) 0 58%,var(--earth) 58% 64%,transparent 64%)}
.nav nav{display:flex;gap:1.2rem;margin-left:auto}
.nav nav a{color:var(--ink);text-decoration:none;font-weight:500}
.nav .btn{padding:.6rem 1.1rem;font-size:.95rem}
@media(max-width:900px){.nav nav{display:none}.nav .lang{margin-left:auto}}
@media(max-width:520px){.nav .btn{display:none}}
.hero{position:relative;overflow:hidden;background:linear-gradient(180deg,#FCEFD8 0%,#F9D9A8 52%,#F3BE84 78%,#EDAA70 100%)}
.hero .w{position:relative;z-index:2;display:grid;grid-template-columns:1.1fr .9fr;gap:2rem;align-items:center;padding-block:3.5rem 9rem}
.hero h1{font-size:clamp(2.7rem,6.4vw,5rem);font-weight:800;line-height:1.02;margin:.8rem 0 1.1rem}
.hero h1 em{font-style:italic;font-weight:500;color:var(--accent-d)}
.hero p{font-size:1.18rem;max-width:32rem;color:var(--ink)}
.cta{display:flex;gap:1rem;flex-wrap:wrap;align-items:center;margin-top:1.6rem}
.cta .tel{font:700 1.4rem var(--display);color:var(--ink);text-decoration:none}
.sunphoto{position:relative;justify-self:center;width:min(100%,24rem);aspect-ratio:1;border-radius:50%;box-shadow:0 0 0 14px rgba(255,236,190,.55),0 0 0 34px rgba(255,236,190,.28);transform:translateY(5.5rem)}
.sunphoto .ph{position:absolute;inset:0;border-radius:50%;background:repeating-linear-gradient(135deg,#FBE3B8 0 12px,#F8D9A4 12px 24px);border-color:#E9B776}
.savanna{position:absolute;left:0;right:0;bottom:0;width:100%;height:clamp(150px,24vw,300px);z-index:3;pointer-events:none}
@media(max-width:860px){.hero .w{grid-template-columns:1fr;padding-bottom:8rem}.sunphoto{width:min(80%,18rem);transform:translateY(3.5rem)}}
.stats{background:var(--earth);color:#F3E6CF}
.stats .sg{display:grid;grid-template-columns:repeat(4,1fr)}
.sg>div{padding:1.3rem 1.4rem;border-left:1px solid rgba(255,255,255,.12)}.sg>div:first-child{border:0;padding-left:0}
.stats b{display:block;font:800 1.9rem var(--display);color:var(--ochre)}
.stats span{font-size:.95rem;color:#D9C8AC}
@media(max-width:760px){.stats .sg{grid-template-columns:1fr 1fr}.sg>div:nth-child(3){border-left:0;padding-left:0}.sg>div:nth-child(n+3){border-top:1px solid rgba(255,255,255,.12)}}
section.s{padding-block:5rem}
.about{display:grid;grid-template-columns:1.1fr .9fr;gap:3.5rem;align-items:center}
.about p{font-size:1.12rem;max-width:36rem}
.about p.first{font:500 1.6rem/1.35 var(--display);color:var(--ink)}
.about .ph{aspect-ratio:4/5;border-radius:200px 200px 24px 24px}
.pattern{height:14px;background:repeating-linear-gradient(90deg,var(--accent) 0 18px,transparent 18px 26px,var(--ochre) 26px 30px,transparent 30px 38px);opacity:.55;border-radius:99px;margin:1.4rem 0}
@media(max-width:820px){.about{grid-template-columns:1fr}.about .ph{max-width:20rem;width:100%;margin:0 auto}}
.kids{position:relative;overflow:hidden;background:var(--jungle-soft);border-radius:var(--r);padding:clamp(1.8rem,6vw,4.2rem)}
.kids>div{position:relative;z-index:1;max-width:38rem;margin:0 auto;text-align:center}
.kids .lead{font:500 1.5rem/1.35 var(--display);color:var(--jungle);margin:.9rem 0}
.kids ul{list-style:none;padding:0;margin:1.4rem auto 0;display:grid;gap:.5rem;text-align:left;width:fit-content;max-width:100%}
.kids li{display:flex;gap:.65rem}.kids li::before{content:"";flex:none;width:.9rem;height:.9rem;margin-top:.35rem;border-radius:0 70% 0 70%;background:var(--acacia)}
.lv{position:absolute;width:clamp(150px,26vw,300px);height:auto;pointer-events:none}
.lv.tl{left:-40px;top:-40px}.lv.br{right:-40px;bottom:-50px;transform:rotate(180deg)}
@media(max-width:700px){.lv{opacity:.35}}
.pricebox{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:clamp(1.2rem,4vw,2.6rem);margin-top:2rem}
.tabs{display:flex;gap:.4rem;flex-wrap:wrap}
.tabs button{font:700 .98rem var(--body);border:1px solid var(--line);background:var(--bg);color:var(--text);padding:.5rem 1rem;border-radius:99px;cursor:pointer}
.tabs button[aria-selected=true]{background:var(--jungle);border-color:var(--jungle);color:#fff}
.tabpanel{margin-top:1.2rem}
.trow{display:grid;grid-template-columns:48px 1fr auto auto;gap:1rem;align-items:center;padding:1rem 0;border-top:1px dashed var(--line)}
.ti{width:48px;height:48px;border-radius:50%;background:var(--sand2);display:grid;place-items:center}
.ti svg{width:34px;height:34px;color:var(--earth);--ill:var(--accent)}
.tn b{font:700 1.15rem var(--display);color:var(--ink)}.tn p{margin:.1rem 0 0;color:var(--muted);font-size:.98rem}
.tt{color:var(--muted);font-size:.92rem;white-space:nowrap}
.tp{font:800 1.4rem var(--display);color:var(--accent-d);white-space:nowrap;text-align:right;font-variant-numeric:tabular-nums}
.tp small{display:block;font:400 .78rem var(--body);color:var(--muted)}
@media(max-width:640px){.trow{grid-template-columns:48px 1fr auto}.tt{display:none}}
.note{font-size:.95rem;color:var(--muted);margin-top:1.2rem;max-width:48rem}
.trail{list-style:none;padding:0;margin:2.2rem 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:1.4rem;counter-reset:s;position:relative}
.trail::before{content:"";position:absolute;left:1.8rem;right:1.8rem;top:1.8rem;border-top:3px dotted var(--ochre)}
.trail li{counter-increment:s;position:relative}
.trail li::before{content:counter(s);display:grid;place-items:center;width:3.6rem;height:3.6rem;border-radius:46% 54% 50% 50%/55% 45% 55% 45%;background:var(--earth);color:var(--ochre);font:800 1.5rem var(--display);margin-bottom:.8rem}
.trail h3{font-size:1.2rem}.trail p{margin:.2rem 0 0;color:var(--muted);font-size:.98rem}
@media(max-width:860px){.trail{grid-template-columns:1fr 1fr}.trail::before{display:none}}@media(max-width:480px){.trail{grid-template-columns:1fr}}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1.8rem}
.rev{margin:0;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:1.5rem;display:flex;flex-direction:column;gap:.6rem}
.rev .stars{color:var(--star);letter-spacing:.12em}.rev blockquote{margin:0;flex:1;font:italic 500 1.2rem/1.4 var(--display);color:var(--ink)}.rev figcaption{font-weight:700;font-size:.95rem}
@media(max-width:860px){.revs{grid-template-columns:1fr}}
.fbwrap{margin-top:3rem;display:grid;grid-template-columns:1fr 1.3fr;gap:2.4rem;background:var(--sand2);border-radius:var(--r);padding:clamp(1.2rem,4vw,2.6rem)}
.fbwrap h3{font-size:2rem;font-weight:800}.fbwrap p{color:var(--muted)}
@media(max-width:860px){.fbwrap{grid-template-columns:1fr}}
.faq{max-width:52rem;margin-top:1.4rem}
.contact{position:relative;overflow:hidden;background:var(--jungle);color:#E7EFE2;padding-block:4.5rem;--line:rgba(255,255,255,.16);--muted:#B9CDBE}
.contact .w{position:relative;z-index:1}
.contact h2{color:#fff}
.contact .lv{opacity:.25}
.cinfo{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem;margin-top:2rem}
.cinfo h3{font:700 .85rem var(--body);letter-spacing:.14em;text-transform:uppercase;color:var(--ochre);margin-bottom:.6rem}
.cinfo p{margin:.2rem 0}.cinfo .muted{color:var(--muted);font-size:.95rem}
.contact .phone a{font:800 2rem var(--display);color:#fff;text-decoration:none}
.contact .btn.ghost{color:#fff;border-color:var(--ochre)}
.contact .hours tr.today{color:var(--ochre)}
@media(max-width:860px){.cinfo{grid-template-columns:1fr}}
footer{padding-block:2rem 3rem;color:var(--muted);font-size:.92rem}
""" + FORM_CSS + RQ_CSS + "</style>\n"

    kids_leaves = [(40, 60, 35, 1.0, "#3E6B3F"), (10, 120, 70, .8, "#5B7B3A"), (90, 20, 5, .75, "#2F5A3A"), (60, 150, 100, .6, "#7A9A4A")]
    jungle_l = leaves("lv tl", "", kids_leaves)
    jungle_r = leaves("lv br", "", kids_leaves)
    trail = "".join(f'<li><h3 data-t="s{i}"></h3><p data-t="s{i}d"></p></li>' for i in range(1, 5))

    I_BODY = f'''<div class="mockbar"><span data-t="mock"></span> I · Савана и джунгла</div>
<header class="top"><div class="w nav"><a class="logo" href="#top"><i></i><span data-bi="Ки-Дент|Ki-Dent"></span></a>
  <nav>{nav_links()}</nav>{lang_toggle()}<a class="btn" href="#contact" data-t="book"></a></div></header>
<main id="top">
<div class="hero"><div class="w">
  <div><div class="kick" data-t="hero_kicker"></div>
    <h1><span data-bi="Топла грижа,|Warm care,"></span> <em data-bi="спокойна като залез|calm as a sunset"></em></h1>
    <p data-bi="Д-р Ирена Христова лекува възрастни и деца без бързане, с ясен план и цена предварително. Малък кабинет до бул. „Шипченски проход“.|Dr Irena Hristova treats adults and children without rushing, with a clear plan and price up front. A small practice on Shipchenski Prohod Blvd."></p>
    <div class="cta"><a class="btn" href="#contact" data-t="book"></a>{tel}</div></div>
  <div class="sunphoto">{ph("photo_savanna")}</div>
</div>{SAVANNA}</div>
<div class="stats"><div class="w sg">
  <div><b>{rating}</b><span>{rv}</span></div>
  <div><b data-t="nzok_short"></b><span data-bi="договор за прегледи и лечение|contract for check-ups and treatment"></span></div>
  <div><b>2+</b><span data-bi="години – първи детски преглед|years – first children's check-up"></span></div>
  <div><b>1</b><span data-bi="пациент на час, без бързане|patient per slot, no rush"></span></div></div></div>
<section class="s" id="about"><div class="w about">
  <div><div class="kick" data-t="about_title"></div><p class="first" data-t="about_p1"></p><div class="pattern" role="presentation"></div><p data-t="about_p2"></p></div>
  {ph("photo_room")}</div></section>
<section id="kids"><div class="w"><div class="kids">{jungle_l}{jungle_r}
  <div><div class="kick" data-t="kids_title"></div><h2 data-bi="Малките изследователи|Little explorers"></h2>
    <p class="lead" data-t="kids_lead"></p><p data-t="kids_p"></p>
    <ul><li data-t="kids_b1"></li><li data-t="kids_b2"></li><li data-t="kids_b3"></li><li data-t="kids_b4"></li></ul></div></div></div></section>
<section class="s" id="prices"><div class="w"><div class="kick" data-t="nav_prices"></div><h2 data-t="prices_title"></h2><p class="note" data-t="prices_lead"></p>
  <div class="pricebox"><div data-prices="tabs"></div></div><p class="note" data-t="nzok_note"></p>
  <h2 style="margin-top:4.5rem" data-t="steps_title"></h2><ol class="trail">{trail}</ol></div></section>
<section class="s" id="reviews" style="padding-top:0"><div class="w"><div class="kick" data-t="nav_reviews"></div><h2 data-t="reviews_title"></h2><p class="note" data-t="reviews_note"></p>
  <div class="revs" data-reviews></div>
  <div class="fbwrap"><div><h3 data-t="fb_title"></h3><p data-t="fb_lead"></p></div>{feedback_form()}</div>
  <h2 style="margin-top:4.5rem" data-t="faq_title"></h2><div class="faq">{faq()}</div></div></section>
<section class="contact" id="contact">{leaves("lv br", "", kids_leaves)}<div class="w"><h2 data-t="contact_title"></h2>{contact_block()}</div></section>
</main>
{footer}
'''

    page("kident-h.html", "Ки-Дент · Макет H", H_CSS, H_BODY, "h")
    page("kident-i.html", "Ки-Дент · Макет I", I_CSS, I_BODY, "i")
