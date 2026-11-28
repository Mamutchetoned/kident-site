"""Mock-ups E, F, G: light directions from the 28.11.2026 design research. Called from build.py.

E  Hospitality: warm ivory, editorial serif, one-word sections, ticker band, menu price list, visit request form
   (after sweetmagnoliadentistry.com / santarosadentalsuite.com)
F  Nordic mint: airy cool grey + mint, numbered services, tabbed price list, new-patient checklist, FAQ
   (after lavadental.lv / 32reasons.de)
G  Coastal family: pale blue, utility bar, stat strip, NHIF "accepting" strip, why-us cards, rows price list
   (after eastriverdental.com / greendoordental.com.au)
"""
import json

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'

NEW_T = {
    "w_calm": ("Спокойствие", "Calm"),
    "w_calm_d": ("Малък кабинет и един пациент на час. Никой не бърза – нито вие, нито ние.",
                 "A small practice and one patient per slot. Nobody rushes – not you, not us."),
    "w_clear": ("Яснота", "Clarity"),
    "w_clear_d": ("Преди да започнем, знаете какво ще правим, защо и колко ще струва.",
                  "Before we start, you know what we will do, why, and what it costs."),
    "w_care": ("Прецизност", "Precision"),
    "w_care_d": ("Работим внимателно и без компромиси с детайла – от пломбата до коронката.",
                 "Careful work with no shortcuts on detail – from a filling to a crown."),
    "w_kids": ("Деца", "Children"),
    "w_kids_d": ("Първото посещение е запознанство. Детето решава кога е готово.",
                 "The first visit is just a meeting. Your child decides when they are ready."),
    "photo_detail": ("Детайл от кабинета", "Detail of the practice"),
    "photo_chair": ("Столът и лампата", "The chair and the lamp"),
    "photo_family": ("Родител и дете в кабинета", "Parent and child at the practice"),
    "quote_note": ("примерен текст – д-р Христова ще го напише сама", "sample text – Dr Hristova will write her own"),
    "rq_title": ("Заявка за час", "Request a visit"),
    "rq_lead": ("Оставете телефон и удобни дни – ще ви се обадим, за да потвърдим часа.",
                "Leave your phone number and the days that suit you – we will call to confirm."),
    "rq_name": ("Име", "Name"),
    "rq_phone": ("Телефон", "Phone"),
    "rq_days": ("Удобни дни", "Preferred days"),
    "rq_time": ("Удобно време", "Preferred time"),
    "rq_am": ("Сутрин", "Morning"),
    "rq_pm": ("Следобед", "Afternoon"),
    "rq_any": ("Без значение", "Any time"),
    "rq_child": ("Записвам дете", "This is for a child"),
    "rq_send": ("Изпрати заявката", "Send request"),
    "faq_title": ("Често задавани въпроси", "Frequently asked questions"),
    "np_title": ("Първо посещение", "Your first visit"),
    "np_bring": ("Какво да носите", "What to bring"),
    "np_b1": ("Лична карта", "ID card"),
    "np_b2": ("Здравноосигурителна книжка – за дейностите по НЗОК", "Health insurance booklet – for NHIF (НЗОК) treatments"),
    "np_b3": ("Стари рентгенови снимки, ако имате", "Earlier X-rays, if you have any"),
    "np_b4": ("Списък на лекарствата, които приемате", "A list of medicines you take"),
    "accepting": ("Приемаме нови пациенти – възрастни и деца", "Accepting new patients – adults and children"),
    "why_title": ("Защо при нас", "Why patients choose us"),
}

FAQ = [
    (("Работите ли с НЗОК?", "Do you work with the NHIF (НЗОК)?"),
     ("Да. Част от прегледите и леченията се поемат по договор с НЗОК в рамките на годишния пакет. В ценоразписа са отбелязани с „НЗОК“.",
      "Yes. Some check-ups and treatments are covered under our NHIF contract, within each patient's yearly allowance. They are marked “NHIF” in the price list.")),
    (("От каква възраст преглеждате деца?", "From what age do you see children?"),
     ("Първият преглед е добре да е около 2–3-годишна възраст. Родителят остава с детето през цялото време.",
      "The first check-up is best at about age 2–3. A parent stays with the child the whole time.")),
    (("Боли ли?", "Will it hurt?"),
     ("Работим с упойка винаги, когато е нужна, а при децата – и с повърхностна упойка преди убождането.",
      "We use anaesthetic whenever it's needed, and for children a numbing gel before the injection.")),
    (("Ще знам ли цената предварително?", "Will I know the price in advance?"),
     ("Да. След прегледа получавате план с цена и вие решавате кога и дали да започнем.",
      "Yes. After the check-up you get a plan with a price, and you decide if and when we start.")),
    (("Как да запиша час?", "How do I book?"),
     ("Обадете се на телефона на кабинета. Приемаме само със записан час, затова рядко се чака.",
      "Call the practice. We see patients by appointment only, so there is rarely a wait.")),
]

EXTRA_JS = r"""
function renderTabs(host) {
  const cats = D.cats.filter(c => D.procs.some(p => p.cat === c[0]));
  if (!cats.some(c => c[0] === activeCat)) activeCat = cats[0][0];
  const nz = p => p.nzok ? `<span class="nz" title="${esc(t('nzok'))}">${esc(t('nzok_short'))}</span>` : '';
  host.innerHTML = `<div class="tabs" role="tablist">${cats.map(c =>
    `<button type="button" role="tab" aria-selected="${c[0] === activeCat}" data-tab="${c[0]}">${esc(c[1 + L()])}</button>`).join('')}</div>
    <div class="tabpanel" role="tabpanel">${D.procs.filter(p => p.cat === activeCat).map(p => `
      <div class="trow"><span class="ti">${D.icons[p.icon]}</span>
        <div class="tn"><b>${esc(p.name[L()])}</b>${nz(p)}<p>${esc(p.desc[L()])}</p></div>
        <span class="tt">${esc(p.time[L()])}</span>
        <span class="tp">${money(p)}<small>${esc(unit(p))}</small></span></div>`).join('')}</div>`;
  host.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => { activeCat = b.dataset.tab; renderPrices(); });
}
const rq = document.getElementById('rq-form');
if (rq) rq.addEventListener('submit', e => {
  e.preventDefault();
  const m = document.getElementById('rq-msg');
  const ok = document.getElementById('rq-phone').value.trim() !== '';
  m.textContent = ok
    ? (lang === 'bg' ? 'Благодарим! Ще ви се обадим, за да потвърдим часа. (В макета нищо не се изпраща.)' : 'Thank you! We will call you to confirm. (Nothing is sent in this mock-up.)')
    : (lang === 'bg' ? 'Моля, оставете телефон за връзка.' : 'Please leave a phone number.');
  m.dataset.state = ok ? 'ok' : 'err';
  if (ok) rq.reset();
});
"""

RQ_CSS = """
.rq{display:grid;gap:.55rem}
.rq label{font-size:.9rem}
.rq input[type=text],.rq input[type=tel],.rq textarea{font:inherit;padding:.7rem .8rem;border:1px solid var(--line);border-radius:var(--r-s);background:var(--surface);color:var(--ink);width:100%}
.rq fieldset{border:0;padding:0;margin:.3rem 0;display:flex;flex-wrap:wrap;gap:.4rem}
.rq legend{font-size:.9rem;margin-bottom:.35rem;width:100%}
.rq .opt{position:relative}
.rq .opt input{position:absolute;opacity:0;inset:0;margin:0;cursor:pointer}
.rq .opt span{display:inline-block;padding:.4rem .8rem;border:1px solid var(--line);border-radius:99px;font-size:.88rem;background:var(--surface)}
.rq .opt input:checked+span{background:var(--accent);border-color:var(--accent);color:var(--on-accent,#fff)}
.rq .opt input:focus-visible+span{outline:2px solid var(--accent);outline-offset:2px}
#rq-msg{min-height:1.4em;margin:0;font-size:.95rem}#rq-msg[data-state=err]{color:var(--err)}
.faq details{border-top:1px solid var(--line);padding:1rem 0}
.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:1rem}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-size:1.3rem;line-height:1;color:var(--accent);transition:transform .2s}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq p{margin:.6rem 0 0;color:var(--muted);max-width:44rem}
"""


def make_page(ns):
    def page(fname, title, css, body, site_dir):
        js = ns["SHARED_JS"].replace("__DATA__", json.dumps(ns["DATA"], ensure_ascii=False))
        js = js.replace("  const mode = host.dataset.prices;\n",
                        "  const mode = host.dataset.prices;\n  if (mode === 'tabs') return renderTabs(host);\n", 1)
        js += EXTRA_JS
        html = f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n' + css + body + f"\n<script>{js}</script>\n"
        (ns["OUT"] / fname).write_text(html, encoding="utf-8")
        print(fname, len(html) // 1024, "KB")
        d = ns["SITE"] / site_dir
        d.mkdir(parents=True, exist_ok=True)
        doc = f'<title>{title}</title>\n' + css + ns["mockbar_link"](body) + f"\n<script>{js}</script>\n"
        (d / "index.html").write_text(ns["site_doc"](doc), encoding="utf-8")

    return page

def rq_form():
    days = "".join(f'<label class="opt"><input type="checkbox" name="rq-day" value="{i}"><span data-bi="{bg}|{en}"></span></label>'
                   for i, (bg, en) in enumerate([("Пон", "Mon"), ("Вт", "Tue"), ("Ср", "Wed"), ("Чет", "Thu"), ("Пет", "Fri")]))
    times = "".join(f'<label class="opt"><input type="radio" name="rq-time" value="{k}"><span data-t="{k}"></span></label>'
                    for k in ("rq_am", "rq_pm", "rq_any"))
    return f'''<form id="rq-form" class="rq" novalidate>
  <label for="rq-name" data-t="rq_name"></label><input id="rq-name" type="text" autocomplete="name">
  <label for="rq-phone" data-t="rq_phone"></label><input id="rq-phone" type="tel" autocomplete="tel" inputmode="tel">
  <fieldset><legend data-t="rq_days"></legend>{days}</fieldset>
  <fieldset><legend data-t="rq_time"></legend>{times}</fieldset>
  <fieldset><label class="opt"><input type="checkbox" id="rq-child"><span data-t="rq_child"></span></label></fieldset>
  <button type="submit" class="btn" data-t="rq_send"></button>
  <p id="rq-msg" role="status"></p>
</form>'''


def faq():
    return "".join(f'<details><summary data-bi="{q[0]}|{q[1]}"></summary><p data-bi="{a[0]}|{a[1]}"></p></details>' for q, a in FAQ)



def run(ns):
    T, CLINIC, ICONS = ns["T"], ns["CLINIC"], ns["ICONS"]
    T.update(NEW_T)
    ph, lang_toggle, feedback_form, contact_block, steps, nav_links = (
        ns["ph"], ns["lang_toggle"], ns["feedback_form"], ns["contact_block"], ns["steps"], ns["nav_links"])
    FORM_CSS = ns["FORM_CSS"]
    tel = f'<a class="tel" href="tel:{CLINIC["phone_intl"]}">{CLINIC["phone"]}</a>'
    rating = f'★ {CLINIC["rating"]}'
    rv = f'{CLINIC["reviews"]} <span data-t="reviews_word"></span> <span data-t="rating_label"></span>'

    page = make_page(ns)
    footer = '<footer class="w"><span data-bi="Ки-Дент · д-р Ирена Христова|Ki-Dent · Dr Irena Hristova"></span> · <span data-t="footer"></span></footer>'

    # ------------------------------------------------------------ E: hospitality, ivory
    E_CSS = FONTS + """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Manrope:wght@400;500;600&display=swap">
<style>
/* Layout: boutique-hotel brochure on ivory; tall editorial hero; ticker band; four one-word value sections alternating photo/text;
   doctor quote; prices as a light menu with dotted leaders; visit request form */
:root{--bg:#F9F7EF;--surface:#FFFFFF;--cream:#F1ECDF;--ink:#2E2828;--muted:#6E655D;--line:#E2DACB;--accent:#8A7A64;--accent-d:#6B5D4A;
--on-accent:#fff;--ill:#B49A72;--star:#B49A72;--err:#A3362B;--nz-bg:#EDE6D6;--nz-fg:#5E5140;--ph1:#EFE9DC;--ph2:#F5F1E7;
--display:"Cormorant Garamond","Iowan Old Style",Georgia,serif;--body:"Manrope",system-ui,sans-serif;--r-s:6px;color-scheme:light}
body{background:var(--bg);color:var(--ink);font:400 1rem/1.7 var(--body)}
.w{max-width:72rem;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);font-weight:500;text-wrap:balance;margin:0;letter-spacing:-.005em}
h2{font-size:clamp(2.2rem,4.8vw,3.4rem);line-height:1.05}
em{font-style:italic;color:var(--accent-d)}
.eyebrow{font:italic 500 1.25rem var(--display);color:var(--accent)}
.btn{display:inline-flex;align-items:center;font:600 .86rem var(--body);letter-spacing:.12em;text-transform:uppercase;padding:.95rem 1.6rem;border-radius:99px;border:1px solid var(--ink);background:var(--ink);color:var(--bg);text-decoration:none;cursor:pointer}
.btn.ghost{background:transparent;color:var(--ink);margin-top:.8rem;padding:.7rem 1.2rem}
.tlink{color:var(--ink);font-weight:600;font-size:.88rem;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid var(--accent);padding-bottom:.15rem}
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:color-mix(in srgb,var(--bg) 94%,transparent);backdrop-filter:blur(8px)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.mockbar{background:var(--cream);color:var(--muted)}
.nav{display:flex;align-items:center;gap:1.5rem;padding-block:1rem;flex-wrap:wrap}
.logo{font:600 1.7rem var(--display);color:var(--ink);text-decoration:none}
.logo small{display:block;font:500 .66rem var(--body);letter-spacing:.2em;text-transform:uppercase;color:var(--muted);margin-top:-.2rem}
.nav nav{display:flex;gap:1.5rem;margin-left:auto}
.nav nav a{color:var(--ink);text-decoration:none;font-size:.82rem;letter-spacing:.12em;text-transform:uppercase}
.nav .tel{font-weight:600;color:var(--ink);text-decoration:none;font-variant-numeric:tabular-nums}
@media(max-width:900px){.nav nav{display:none}.nav .lang{margin-left:auto}}
@media(max-width:520px){.nav .tel{display:none}}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:clamp(2rem,5vw,4.5rem);align-items:end;padding-block:3rem 4rem}
.hero h1{font-size:clamp(3rem,7.5vw,6rem);line-height:.95;margin:.6rem 0 1.4rem}
.hero p{color:var(--muted);font-size:1.08rem;max-width:30rem}
.hero .cta{display:flex;gap:1.6rem;align-items:center;flex-wrap:wrap;margin-top:2rem}
.hero .tel,.connect .tel{font:500 1.5rem var(--display);color:var(--ink);text-decoration:none}
.hero .ph{aspect-ratio:4/5;border-radius:220px 220px 6px 6px}
.hero .meta{display:flex;gap:2rem;margin-top:2.6rem;padding-top:1.2rem;border-top:1px solid var(--line);font-size:.9rem;color:var(--muted);flex-wrap:wrap}
.hero .meta b{display:block;font:500 1.7rem var(--display);color:var(--ink)}
@media(max-width:820px){.hero{grid-template-columns:1fr}.hero .ph{max-width:24rem;width:100%;margin:0 auto}}
.ticker{overflow:hidden;border-block:1px solid var(--line);background:var(--cream);padding-block:.9rem;white-space:nowrap}
.ticker div{display:inline-flex;gap:2.4rem;animation:tick 38s linear infinite;font:italic 500 1.5rem var(--display);color:var(--accent-d)}
.ticker span::after{content:"·";margin-left:2.4rem;color:var(--ill)}
@keyframes tick{to{transform:translateX(-50%)}}
section.s{padding-block:5.5rem}
.word{display:grid;grid-template-columns:1fr 1fr;gap:clamp(2rem,6vw,5rem);align-items:center;padding-block:2.6rem}
.word:nth-child(even) .ph{order:2}
.word .ph{aspect-ratio:5/4;border-radius:6px}
.word h2{font-size:clamp(2.6rem,6vw,4.4rem);margin:.2rem 0 .8rem}
.word p{color:var(--muted);font-size:1.1rem;max-width:26rem;margin:0 0 1.4rem}
.word .n{font:500 .78rem var(--body);letter-spacing:.2em;color:var(--accent)}
@media(max-width:760px){.word{grid-template-columns:1fr}.word:nth-child(even) .ph{order:0}}
.quote{background:var(--surface);padding:clamp(2rem,6vw,5rem);text-align:center;border-radius:6px}
.quote blockquote{font:italic 500 clamp(1.6rem,3.6vw,2.4rem)/1.3 var(--display);margin:1rem auto;max-width:46rem}
.quote cite{font-style:normal;font-size:.82rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.quote .qn{display:block;font-size:.78rem;color:var(--muted);margin-top:.6rem;letter-spacing:0;text-transform:none}
.about{display:grid;grid-template-columns:.8fr 1.2fr;gap:4rem;align-items:center}
.about .ph{aspect-ratio:3/4;border-radius:6px}
.about p{color:var(--muted);font-size:1.06rem;max-width:36rem}
.about p.first{font:500 1.55rem/1.35 var(--display);color:var(--ink)}
@media(max-width:820px){.about{grid-template-columns:1fr}}
.kids{background:var(--cream);border-radius:6px;padding:clamp(1.6rem,5vw,4rem);display:grid;grid-template-columns:1.1fr .9fr;gap:3rem;align-items:center}
.kids .lead{font:italic 500 1.6rem/1.3 var(--display);margin:1rem 0}
.kids p{color:var(--muted)}
.kids ul{list-style:none;padding:0;margin:1.2rem 0 0}
.kids li{padding:.65rem 0;border-top:1px solid var(--line)}
.kids .ph{aspect-ratio:1/1;border-radius:50%}
@media(max-width:820px){.kids{grid-template-columns:1fr}.kids .ph{max-width:18rem;width:100%;margin:0 auto}}
.menu{columns:2;column-gap:4.5rem;margin-top:2.6rem}
.pgroup{break-inside:avoid;margin-bottom:2.4rem}
.pg-h{font:italic 500 1.7rem var(--display);color:var(--accent-d);margin-bottom:.6rem}
.mrow{display:grid;grid-template-columns:32px 1fr;gap:.9rem;padding:.75rem 0;border-top:1px solid var(--line)}
.mi svg{width:30px;height:30px;color:var(--muted);--ill:var(--ill)}
.mb{min-width:0}.ml{display:flex;align-items:baseline;gap:.5rem}
.mn{font-weight:600}
.dots{flex:1;border-bottom:1px dotted var(--accent);transform:translateY(-.3rem);min-width:1rem}
.mp{font:600 1.35rem var(--display);white-space:nowrap;font-variant-numeric:tabular-nums}
.mp small{font:400 .72rem var(--body);color:var(--muted);margin-left:.3rem}
.mb p{margin:.25rem 0 0;color:var(--muted);font-size:.88rem}
.mb em{font-style:normal;color:var(--ink);white-space:nowrap}
@media(max-width:820px){.menu{columns:1}}
.note{color:var(--muted);font-size:.88rem;max-width:44rem}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:2.6rem;margin-top:2.4rem}
.rev{margin:0;display:flex;flex-direction:column;gap:.8rem}
.rev .stars{color:var(--star);letter-spacing:.3em;font-size:.8rem}
.rev blockquote{margin:0;font:italic 500 1.35rem/1.35 var(--display);flex:1}
.rev figcaption{font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
@media(max-width:820px){.revs{grid-template-columns:1fr}}
.connect{display:grid;grid-template-columns:1fr 1fr;gap:3rem;background:var(--surface);border-radius:6px;padding:clamp(1.4rem,5vw,3.6rem)}
.connect p{color:var(--muted)}
@media(max-width:820px){.connect{grid-template-columns:1fr}}
.fbwrap{margin-top:4rem;border-top:1px solid var(--line);padding-top:3rem;display:grid;grid-template-columns:1fr 1.3fr;gap:2.4rem}
.fbwrap h3{font-size:2rem}.fbwrap p{color:var(--muted)}
@media(max-width:820px){.fbwrap{grid-template-columns:1fr}}
.cinfo{display:grid;grid-template-columns:repeat(3,1fr);gap:2.6rem;margin-top:2.4rem}
.cinfo h3{font:600 .74rem var(--body);letter-spacing:.2em;text-transform:uppercase;color:var(--accent);margin-bottom:.8rem}
.cinfo p{margin:.2rem 0}.cinfo .muted{color:var(--muted);font-size:.9rem}
.phone a{font:500 2rem var(--display);color:var(--ink);text-decoration:none}
@media(max-width:820px){.cinfo{grid-template-columns:1fr}}
footer{padding-block:2rem 3rem;color:var(--muted);font-size:.82rem}
""" + FORM_CSS + RQ_CSS + "</style>\n"

    words = [("w_calm", "photo_room"), ("w_clear", "photo_detail"), ("w_care", "photo_chair"), ("w_kids", "photo_wall")]
    words_html = "".join(f'''<div class="word">{ph(img)}<div><div class="n">0{i + 1}</div><h2 data-t="{k}"></h2><p data-t="{k}_d"></p>
      <a class="tlink" href="{'#kids' if k == 'w_kids' else '#prices'}" data-bi="{'Повече за децата|More for children' if k == 'w_kids' else 'Услуги и цени|Treatments and prices'}"></a></div></div>'''
                         for i, (k, img) in enumerate(words))
    tick_items = [("спокойно", "calm"), ("без бързане", "unhurried"), ("ясни цени", "clear prices"), ("за възрастни и деца", "adults and children"),
                  ("договор с НЗОК", "NHIF contract"), ("един пациент на час", "one patient per slot")]
    tick = "".join(f'<span data-bi="{a}|{b}"></span>' for a, b in tick_items) * 2

    E_BODY = f'''<div class="mockbar"><span data-t="mock"></span> E · Бутиков, светъл</div>
<header class="top"><div class="w nav"><a class="logo" href="#top"><span data-bi="Ки-Дент|Ki-Dent"></span><small data-bi="д-р Ирена Христова|Dr Irena Hristova"></small></a>
  <nav>{nav_links()}</nav>{tel}{lang_toggle()}</div></header>
<main id="top">
<div class="w hero">
  <div><div class="eyebrow" data-bi="Дентален кабинет в София|A dental practice in Sofia"></div>
    <h1><span data-bi="Грижата|Care"></span> <em data-bi="живее тук|lives here"></em></h1>
    <p data-bi="Малък, тих кабинет, в който имате време да зададете въпросите си. За възрастни и деца, с договор с НЗОК.|A small, quiet practice where you have time to ask your questions. For adults and children, with an NHIF (НЗОК) contract."></p>
    <div class="cta"><a class="btn" href="#request" data-t="book"></a>{tel}</div>
    <div class="meta"><div><b>{rating}</b>{rv}</div><div><b data-t="nzok_short"></b><span data-t="nzok"></span></div></div></div>
  {ph("photo_doctor")}
</div>
<div class="ticker" aria-hidden="true"><div>{tick}</div></div>
<section class="s"><div class="w">{words_html}</div></section>
<section style="padding-bottom:5rem"><div class="w"><div class="quote"><div class="eyebrow" data-bi="От лекаря|From the dentist"></div>
  <blockquote data-bi="„Искам всеки да излиза от кабинета по-спокоен, отколкото е влязъл – и да знае точно какво сме направили и защо.“|“I want everyone to leave calmer than they came in – and to know exactly what we did and why.”"></blockquote>
  <cite data-bi="д-р Ирена Христова|Dr Irena Hristova"></cite><span class="qn" data-t="quote_note"></span></div></div></section>
<section class="s" id="about" style="padding-top:0"><div class="w about">{ph("photo_doctor")}
  <div><div class="eyebrow" data-t="about_title"></div><p class="first" data-t="about_p1"></p><p data-t="about_p2"></p></div></div></section>
<section id="kids"><div class="w"><div class="kids">
  <div><div class="eyebrow" data-t="kids_title"></div><p class="lead" data-t="kids_lead"></p><p data-t="kids_p"></p>
    <ul><li data-t="kids_b1"></li><li data-t="kids_b2"></li><li data-t="kids_b3"></li><li data-t="kids_b4"></li></ul></div>
  {ph("photo_wall")}</div></div></section>
<section class="s" id="prices"><div class="w">
  <div class="eyebrow" data-t="nav_prices"></div><h2 data-t="prices_title"></h2><p class="note" data-t="prices_lead"></p>
  <div class="menu" data-prices="menu"></div><p class="note" data-t="nzok_note"></p></div></section>
<section class="s" id="reviews" style="padding-top:0"><div class="w">
  <div class="eyebrow" data-t="nav_reviews"></div><h2 data-t="reviews_title"></h2><p class="note" data-t="reviews_note"></p>
  <div class="revs" data-reviews></div>
  <div class="fbwrap"><div><h3 data-t="fb_title"></h3><p data-t="fb_lead"></p></div>{feedback_form()}</div></div></section>
<section id="request" style="padding-bottom:5rem"><div class="w"><div class="connect">
  <div><div class="eyebrow" data-bi="Свържете се с нас|Connect"></div><h2 data-t="rq_title"></h2><p data-t="rq_lead"></p>
    <p data-bi="Предпочитате да се обадите?|Prefer to call?"></p><p class="phone">{tel}</p></div>
  {rq_form()}</div></div></section>
<section class="s" id="contact" style="padding-top:0"><div class="w"><div class="eyebrow" data-t="nav_contact"></div><h2 data-t="contact_title"></h2>{contact_block()}</div></section>
</main>
{footer}
'''

    # ------------------------------------------------------------ F: Nordic mint
    F_CSS = FONTS + """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap">
<style>
/* Layout: airy cool-grey page with mint panels; one sans family; hero card with photo; value icons; numbered category tiles 01–06;
   tabbed price list; new-patient checklist; FAQ accordion; contact with hours */
:root{--bg:#F0F4F7;--surface:#FFFFFF;--mint:#DDEFDE;--mint-d:#C6E2C8;--sand:#EFE3CB;--ink:#0B2A1F;--muted:#4F6359;--line:#D6E0E3;
--accent:#1F6B4F;--on-accent:#fff;--sage:#AABEAF;--ill:#5E9C7C;--star:#C9A45C;--err:#A3362B;--nz-bg:#DDEFDE;--nz-fg:#1F5B43;--ph1:#E2EAEE;--ph2:#EAF0F3;
--display:"Manrope",system-ui,sans-serif;--body:"Manrope",system-ui,sans-serif;--r:28px;--r-s:14px;color-scheme:light}
body{background:var(--bg);color:var(--ink);font:400 1rem/1.65 var(--body)}
.w{max-width:74rem;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);text-wrap:balance;margin:0;letter-spacing:-.025em}
h2{font-size:clamp(1.9rem,4vw,2.9rem);font-weight:700;line-height:1.1}
.lbl{display:inline-block;font-size:.78rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--accent)}
.btn{display:inline-flex;align-items:center;gap:.5rem;font:700 .98rem var(--body);padding:.85rem 1.4rem;border-radius:99px;border:0;background:var(--ink);color:#fff;text-decoration:none;cursor:pointer}
.btn.mint{background:var(--mint);color:var(--ink)}
.btn.ghost{background:transparent;color:var(--ink);border:1.5px solid var(--ink);padding:.6rem 1.1rem;margin-top:.6rem}
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;padding-top:.6rem}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.nav{display:flex;align-items:center;gap:1.2rem;padding:.55rem .6rem .55rem 1.2rem;background:color-mix(in srgb,var(--surface) 90%,transparent);backdrop-filter:blur(10px);border-radius:99px;box-shadow:0 6px 24px -14px rgba(11,42,31,.35)}
.logo{display:flex;align-items:center;gap:.5rem;font:800 1.2rem var(--display);color:var(--ink);text-decoration:none;letter-spacing:-.02em}
.logo svg{width:28px;height:28px;color:var(--accent);--ill:var(--star)}
.nav nav{display:flex;gap:1.3rem;margin-left:auto}
.nav nav a{color:var(--ink);text-decoration:none;font-weight:500;font-size:.94rem}
.nav .btn{padding:.6rem 1.1rem;font-size:.9rem}
@media(max-width:900px){.nav nav{display:none}.nav .lang{margin-left:auto}}
@media(max-width:520px){.nav .btn{display:none}}
.hero{margin-top:1.4rem;display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.hero .card{background:var(--surface);border-radius:var(--r);padding:clamp(1.6rem,4vw,3.4rem);display:flex;flex-direction:column;justify-content:space-between;gap:2rem}
.hero h1{font-size:clamp(2.5rem,5.6vw,4.4rem);font-weight:800;line-height:1.02;margin:.8rem 0 1rem}
.hero h1 span+span{color:var(--accent)}
.hero p{color:var(--muted);font-size:1.1rem;max-width:30rem}
.cta{display:flex;gap:.8rem;flex-wrap:wrap;align-items:center;margin-top:1.4rem}
.cta .tel{font-weight:700;color:var(--ink);text-decoration:none;font-size:1.1rem}
.hero .ph{border-radius:var(--r);min-height:26rem}
.chips2{display:flex;gap:.5rem;flex-wrap:wrap}
.chip2{display:inline-flex;align-items:center;gap:.4rem;padding:.45rem .9rem;border-radius:99px;background:var(--bg);font-size:.88rem;font-weight:600}
.chip2.m{background:var(--mint)}
@media(max-width:860px){.hero{grid-template-columns:1fr}.hero .ph{min-height:18rem}}
section.s{padding-block:5rem}
.manifest{display:grid;grid-template-columns:.9fr 1.1fr;gap:3rem;align-items:start}
.manifest p.big{font-size:clamp(1.3rem,2.4vw,1.7rem);line-height:1.4;font-weight:600;letter-spacing:-.015em;margin:0}
.manifest p{color:var(--muted)}
.values{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;margin-top:3rem}
.val{background:var(--surface);border-radius:20px;padding:1.3rem}
.val svg{width:40px;height:40px;color:var(--accent);--ill:var(--star)}
.val h3{font-size:1.05rem;font-weight:700;margin:.7rem 0 .3rem}.val p{margin:0;color:var(--muted);font-size:.92rem}
@media(max-width:860px){.manifest{grid-template-columns:1fr}.values{grid-template-columns:1fr 1fr}}
@media(max-width:480px){.values{grid-template-columns:1fr}}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:2rem}
.tile{background:var(--surface);border-radius:22px;padding:1.4rem;display:flex;flex-direction:column;gap:1.6rem;min-height:12rem;text-decoration:none;color:var(--ink);border:1px solid transparent}
.tile:hover{border-color:var(--sage)}
.tile .num{font-size:3rem;font-weight:800;letter-spacing:-.04em;color:var(--sage);line-height:1}
.tile h3{font-size:1.2rem;font-weight:700;margin-top:auto}
.tile span{color:var(--muted);font-size:.9rem}
.tile.kids{background:var(--mint)}.tile.kids .num{color:var(--accent)}
@media(max-width:860px){.tiles{grid-template-columns:1fr 1fr}}@media(max-width:480px){.tiles{grid-template-columns:1fr}}
.kidsband{background:var(--mint);border-radius:var(--r);padding:clamp(1.4rem,4vw,3.4rem);display:grid;grid-template-columns:1fr 1fr;gap:2.5rem;align-items:center}
.kidsband .lead{font-size:1.3rem;font-weight:600;line-height:1.4;margin:.8rem 0}
.kidsband p{color:var(--muted)}
.kidsband ul{list-style:none;padding:0;margin:1rem 0 0;display:grid;gap:.5rem}
.kidsband li{display:flex;gap:.6rem}.kidsband li::before{content:"✓";color:var(--accent);font-weight:800}
.kidsband .ph{aspect-ratio:4/3;border-radius:22px;--ph1:#CFE6D1;--ph2:#D8EBD9;--line:#B7D6BA}
@media(max-width:860px){.kidsband{grid-template-columns:1fr}}
.pricebox{background:var(--surface);border-radius:var(--r);padding:clamp(1.2rem,4vw,2.8rem);margin-top:2rem}
.tabs{display:flex;gap:.4rem;flex-wrap:wrap;padding:.35rem;background:var(--bg);border-radius:99px;width:fit-content;max-width:100%}
.tabs button{font:600 .92rem var(--body);border:0;background:transparent;color:var(--muted);padding:.55rem 1rem;border-radius:99px;cursor:pointer}
.tabs button[aria-selected=true]{background:var(--ink);color:#fff}
@media(max-width:600px){.tabs{border-radius:18px}}
.tabpanel{margin-top:1.4rem}
.trow{display:grid;grid-template-columns:44px 1fr auto auto;gap:1rem;align-items:center;padding:1rem 0;border-top:1px solid var(--line)}
.ti{width:44px;height:44px;border-radius:12px;background:var(--mint);display:grid;place-items:center}
.ti svg{width:32px;height:32px;color:var(--ink);--ill:var(--accent)}
.tn b{font-weight:700}.tn p{margin:.15rem 0 0;color:var(--muted);font-size:.9rem}
.tt{color:var(--muted);font-size:.86rem;white-space:nowrap}
.tp{font-weight:800;font-size:1.25rem;white-space:nowrap;text-align:right;font-variant-numeric:tabular-nums}
.tp small{display:block;font-weight:500;font-size:.75rem;color:var(--muted)}
@media(max-width:640px){.trow{grid-template-columns:44px 1fr auto}.tt{display:none}}
.note{color:var(--muted);font-size:.88rem;max-width:48rem;margin-top:1.2rem}
.np{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.np>div{background:var(--surface);border-radius:var(--r);padding:clamp(1.3rem,4vw,2.6rem)}
.np .sand{background:var(--sand)}
.steps{list-style:none;padding:0;margin:1.2rem 0 0;display:grid;gap:1rem;counter-reset:s}
.steps li{counter-increment:s;display:grid;grid-template-columns:2.4rem 1fr;column-gap:.9rem}
.steps li::before{content:counter(s,decimal-leading-zero);grid-row:span 2;font-weight:800;font-size:1.2rem;color:var(--sage)}
.steps h3{font-size:1.05rem;font-weight:700}.steps p{margin:0;color:var(--muted);font-size:.92rem}
.check{list-style:none;padding:0;margin:1.2rem 0 0;display:grid;gap:.7rem}
.check li{display:flex;gap:.7rem;align-items:flex-start}
.check li::before{content:"";flex:none;width:1.2rem;height:1.2rem;margin-top:.2rem;border-radius:6px;border:2px solid var(--ink)}
@media(max-width:860px){.np{grid-template-columns:1fr}}
.faq{max-width:52rem;margin-top:1.6rem}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1.8rem}
.rev{margin:0;background:var(--surface);border-radius:22px;padding:1.5rem;display:flex;flex-direction:column;gap:.7rem}
.rev .stars{color:var(--star);letter-spacing:.12em}.rev blockquote{margin:0;flex:1}.rev figcaption{font-weight:700;font-size:.9rem}
@media(max-width:860px){.revs{grid-template-columns:1fr}}
.rbig{display:flex;align-items:center;gap:1rem;flex-wrap:wrap}
.rbig b{font-size:3.2rem;font-weight:800;letter-spacing:-.04em;line-height:1}
.rbig span{color:var(--muted)}
.fbwrap{margin-top:1rem;background:var(--surface);border-radius:var(--r);padding:clamp(1.2rem,4vw,2.6rem);display:grid;grid-template-columns:1fr 1.3fr;gap:2.4rem}
.fbwrap h3{font-size:1.5rem;font-weight:700}.fbwrap p{color:var(--muted)}
@media(max-width:860px){.fbwrap{grid-template-columns:1fr}}
.contact{background:var(--ink);color:#fff;border-radius:var(--r);padding:clamp(1.4rem,4vw,3rem);--line:rgba(255,255,255,.18);--muted:#B4C7BD}
.contact .lbl{color:var(--mint)}
.cinfo{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem;margin-top:1.8rem}
.cinfo h3{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:var(--mint);margin-bottom:.6rem}
.cinfo p{margin:.2rem 0}.cinfo .muted{color:var(--muted);font-size:.9rem}
.contact .phone a{font-weight:800;font-size:1.6rem;color:#fff;text-decoration:none}
.contact .btn.ghost{color:#fff;border-color:var(--mint)}
.contact .hours tr.today{color:var(--mint)}
@media(max-width:860px){.cinfo{grid-template-columns:1fr}}
footer{padding-block:2rem 3rem;color:var(--muted);font-size:.86rem}
""" + FORM_CSS + RQ_CSS + "</style>\n"

    cats = ns["CATEGORIES"]
    cat_sub = {"kids": ("от 2–3 години", "from age 2–3"), "prevent": ("прегледи и почистване", "check-ups and cleaning"),
               "treat": ("пломби, коренови канали", "fillings, root canals"), "surgery": ("екстракции, мъдреци", "extractions, wisdom teeth"),
               "prosth": ("коронки и протези", "crowns and dentures"), "aesth": ("в кабинета и у дома", "in the chair and at home")}
    tiles = "".join(f'<a class="tile{" kids" if k == "kids" else ""}" href="#prices"><span class="num">0{i + 1}</span>'
                    f'<div><h3 data-bi="{bg}|{en}"></h3><span data-bi="{cat_sub[k][0]}|{cat_sub[k][1]}"></span></div></a>'
                    for i, (k, bg, en) in enumerate(cats))
    vals = [("exam", "Един пациент на час", "One patient per slot", "Без чакалня, пълна с хора, и без бързане.", "No crowded waiting room and no rush."),
            ("filling", "План и цена предварително", "Plan and price up front", "Знаете сумата, преди да започнем.", "You know the amount before we start."),
            ("child", "Деца без страх", "Children without fear", "Запознанство преди лечение.", "Getting to know us comes before treatment."),
            ("kids_exam", "Договор с НЗОК", "NHIF contract", "Прегледите и част от леченията се поемат.", "Check-ups and some treatments are covered.")]
    vals_html = "".join(f'<div class="val">{ICONS[ic]}<h3 data-bi="{a}|{b}"></h3><p data-bi="{c}|{d}"></p></div>' for ic, a, b, c, d in vals)

    F_BODY = f'''<div class="mockbar"><span data-t="mock"></span> F · Скандинавски, мента</div>
<header class="top"><div class="w"><div class="nav"><a class="logo" href="#top">{ICONS["child"]}<span data-bi="Ки-Дент|Ki-Dent"></span></a>
  <nav>{nav_links()}</nav>{lang_toggle()}<a class="btn" href="tel:{CLINIC["phone_intl"]}" data-t="book"></a></div></div></header>
<main id="top">
<div class="w hero">
  <div class="card"><div><span class="lbl" data-t="hero_kicker"></span>
    <h1><span data-bi="Дентална грижа,|Dental care"></span> <span data-bi="след която се усмихвате|that makes you smile"></span></h1>
    <p data-bi="Д-р Ирена Христова приема възрастни и деца в спокоен кабинет до бул. „Шипченски проход“. Ясен план, ясна цена, без бързане.|Dr Irena Hristova sees adults and children in a calm practice on Shipchenski Prohod Blvd. A clear plan, a clear price, no rush."></p>
    <div class="cta"><a class="btn" href="#prices" data-bi="Вижте цените|See prices"></a>{tel}</div></div>
    <div class="chips2"><span class="chip2">{rating} · {rv}</span><span class="chip2 m" data-t="nzok"></span><span class="chip2" data-t="kids_welcome"></span></div></div>
  {ph("photo_doctor")}
</div>
<section class="s" id="about"><div class="w"><div class="manifest">
  <div><span class="lbl" data-t="about_title"></span><h2 data-bi="Малък кабинет. Голямо внимание.|A small practice. Big attention."></h2></div>
  <div><p class="big" data-t="about_p1"></p><p data-t="about_p2"></p></div></div>
  <div class="values">{vals_html}</div></div></section>
<section style="padding-bottom:5rem"><div class="w"><span class="lbl" data-t="services"></span><h2 data-bi="С какво помагаме|What we help with"></h2>
  <div class="tiles">{tiles}</div></div></section>
<section id="kids"><div class="w"><div class="kidsband">
  <div><span class="lbl" data-t="kids_title"></span><h2 data-bi="Първата среща е само запознанство|The first visit is just a meeting"></h2>
    <p class="lead" data-t="kids_lead"></p><p data-t="kids_p"></p>
    <ul><li data-t="kids_b1"></li><li data-t="kids_b2"></li><li data-t="kids_b3"></li><li data-t="kids_b4"></li></ul></div>
  {ph("photo_wall")}</div></div></section>
<section class="s" id="prices"><div class="w"><span class="lbl" data-t="nav_prices"></span><h2 data-t="prices_title"></h2>
  <p class="note" style="margin-top:.6rem" data-t="prices_lead"></p>
  <div class="pricebox"><div data-prices="tabs"></div></div><p class="note" data-t="nzok_note"></p></div></section>
<section style="padding-bottom:5rem"><div class="w np">
  <div><span class="lbl" data-t="np_title"></span><h2 data-t="steps_title"></h2><ol class="steps">{steps()}</ol></div>
  <div class="sand"><span class="lbl" data-t="np_bring"></span><h2 data-bi="Преди да дойдете|Before you come"></h2>
    <ul class="check"><li data-t="np_b1"></li><li data-t="np_b2"></li><li data-t="np_b3"></li><li data-t="np_b4"></li></ul></div></div></section>
<section style="padding-bottom:5rem" id="reviews"><div class="w">
  <div class="rbig"><b>{CLINIC["rating"]}</b><div><div style="color:var(--star);letter-spacing:.12em">★★★★★</div><span>{rv}</span></div></div>
  <h2 style="margin-top:1rem" data-t="reviews_title"></h2><p class="note" data-t="reviews_note"></p>
  <div class="revs" data-reviews></div>
  <div class="fbwrap"><div><h3 data-t="fb_title"></h3><p data-t="fb_lead"></p></div>{feedback_form()}</div></div></section>
<section style="padding-bottom:5rem"><div class="w"><span class="lbl">FAQ</span><h2 data-t="faq_title"></h2><div class="faq">{faq()}</div></div></section>
<section id="contact"><div class="w"><div class="contact"><span class="lbl" data-t="nav_contact"></span><h2 data-t="contact_title"></h2>{contact_block()}</div></div></section>
</main>
{footer}
'''

    # ------------------------------------------------------------ G: coastal family
    G_CSS = FONTS + """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Prata&family=Onest:wght@400;500;600;700&display=swap">
<style>
/* Layout: pale-blue family practice; utility bar (open now, rating, phone); split hero with stat strip; "accepting" NHIF strip;
   why-us cards; kids band; prices as an expandable table by category; doctor card; reviews with big score; request form */
:root{--bg:#F5F9FC;--surface:#FFFFFF;--sky:#EAF3F9;--ink:#0C1A27;--text:#3D5066;--muted:#5A6E82;--line:#CDDCE9;--accent:#2178A6;--accent2:#4AAFD4;
--on-accent:#fff;--pink:#F6E3EE;--ill:#4AAFD4;--star:#E8A33A;--err:#B3261E;--nz-bg:#DDEEF7;--nz-fg:#175C82;--ph1:#E4EEF5;--ph2:#EDF4F9;
--display:"Prata",Georgia,serif;--body:"Onest",system-ui,sans-serif;--r:20px;--r-s:12px;color-scheme:light}
body{background:var(--bg);color:var(--text);font:400 1.02rem/1.65 var(--body)}
.w{max-width:74rem;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);font-weight:400;color:var(--ink);text-wrap:balance;margin:0}
h2{font-size:clamp(1.9rem,4vw,2.8rem);line-height:1.15}
h3{font-family:var(--body);font-weight:700}
.eb{font-size:.86rem;font-weight:600;color:var(--accent);letter-spacing:.04em}
.btn{display:inline-flex;align-items:center;gap:.5rem;font:600 1rem var(--body);padding:.85rem 1.4rem;border-radius:10px;border:0;background:var(--accent);color:#fff;text-decoration:none;cursor:pointer}
.btn.light{background:var(--surface);color:var(--ink);border:1px solid var(--line)}
.btn.ghost{background:transparent;color:var(--accent);border:1.5px solid var(--accent);padding:.6rem 1.1rem;margin-top:.6rem}
.util{background:var(--ink);color:#DCE8F1;font-size:.86rem}
.util .w{display:flex;gap:1.4rem;align-items:center;padding-block:.45rem;flex-wrap:wrap}
.util a{color:#fff;text-decoration:none;font-weight:600;margin-left:auto}
.util [data-open-now]::before{content:"";display:inline-block;width:.5rem;height:.5rem;border-radius:50%;margin-right:.45rem;background:#9AA9B6}
.util [data-open-now][data-state=open]::before{background:#5BD08A}
@media(max-width:560px){.util .hide-s{display:none}}
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--surface);border-bottom:1px solid var(--line)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--surface)}
.nav{display:flex;align-items:center;gap:1.3rem;padding-block:.8rem;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:.55rem;font:400 1.45rem var(--display);color:var(--ink);text-decoration:none}
.logo svg{width:32px;height:32px;color:var(--accent);--ill:var(--star)}
.nav nav{display:flex;gap:1.2rem;margin-left:auto}
.nav nav a{color:var(--ink);text-decoration:none;font-weight:500}
.nav .btn{padding:.6rem 1.1rem;font-size:.92rem}
@media(max-width:900px){.nav nav{display:none}.nav .lang{margin-left:auto}}
@media(max-width:520px){.nav .btn{display:none}}
.hero{display:grid;grid-template-columns:1.05fr .95fr;gap:3rem;align-items:center;padding-block:3.5rem 2.5rem}
.hero h1{font-size:clamp(2.3rem,5vw,3.8rem);line-height:1.1;margin:.7rem 0 1rem}
.hero p{font-size:1.12rem;max-width:33rem}
.cta{display:flex;gap:.8rem;flex-wrap:wrap;margin-top:1.6rem}
.hero .ph{aspect-ratio:5/4;border-radius:var(--r) var(--r) var(--r) 90px}
@media(max-width:860px){.hero{grid-template-columns:1fr}}
.stats{display:grid;grid-template-columns:repeat(4,1fr);background:var(--surface);border:1px solid var(--line);border-radius:var(--r)}
.stats div{padding:1.2rem 1.4rem;border-left:1px solid var(--line)}.stats div:first-child{border:0}
.stats b{display:block;font:400 1.9rem var(--display);color:var(--ink)}
.stats span{font-size:.9rem;color:var(--muted)}
@media(max-width:760px){.stats{grid-template-columns:1fr 1fr}.stats div:nth-child(3){border-left:0}.stats div:nth-child(n+3){border-top:1px solid var(--line)}}
.accept{margin-top:2.5rem;background:var(--sky);border-radius:var(--r);padding:1.1rem 1.4rem;display:flex;gap:1rem 2rem;align-items:center;flex-wrap:wrap}
.accept b{color:var(--ink)}
.accept .tag{display:inline-flex;align-items:center;gap:.4rem;padding:.35rem .8rem;border-radius:8px;background:var(--surface);border:1px solid var(--line);font-weight:600;font-size:.9rem;color:var(--ink)}
section.s{padding-block:4.5rem}
.why{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;margin-top:1.8rem}
.why div{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:1.4rem}
.why svg{width:42px;height:42px;color:var(--accent);--ill:var(--accent2)}
.why h3{font-size:1.05rem;margin:.6rem 0 .3rem}.why p{margin:0;font-size:.93rem;color:var(--muted)}
@media(max-width:860px){.why{grid-template-columns:1fr 1fr}}@media(max-width:480px){.why{grid-template-columns:1fr}}
.kids{display:grid;grid-template-columns:.95fr 1.05fr;gap:3rem;align-items:center;background:linear-gradient(135deg,var(--sky),var(--pink));border-radius:var(--r);padding:clamp(1.4rem,4vw,3.2rem)}
.kids .ph{aspect-ratio:1/1;border-radius:50%;max-width:24rem;width:100%;margin:0 auto;--ph1:#F1E6F0;--ph2:#F7EEF5}
.kids .lead{font:400 1.3rem/1.45 var(--display);color:var(--ink);margin:.9rem 0}
.kids ul{list-style:none;padding:0;margin:1.2rem 0 0;display:grid;gap:.55rem}
.kids li{display:flex;gap:.6rem}.kids li::before{content:"✓";color:var(--accent);font-weight:700}
@media(max-width:860px){.kids{grid-template-columns:1fr}}
.prices{display:grid;grid-template-columns:.8fr 1.2fr;gap:3rem;align-items:start}
.prices .side{position:sticky;top:6rem}
.pgroup{margin-bottom:1.6rem}
.pg-h{font:700 .82rem var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--accent);padding-bottom:.5rem;border-bottom:2px solid var(--ink)}
.prow{border-bottom:1px solid var(--line)}
.prow summary{display:grid;grid-template-columns:36px 1fr auto auto;gap:.9rem;align-items:center;padding:.8rem 0;cursor:pointer;list-style:none}
.prow summary::-webkit-details-marker{display:none}
.pi svg{width:32px;height:32px;color:var(--ink);--ill:var(--accent2)}
.pn{font-weight:600;color:var(--ink)}.pt{color:var(--muted);font-size:.86rem;white-space:nowrap}
.pp{font-weight:700;font-size:1.1rem;color:var(--ink);white-space:nowrap;text-align:right;font-variant-numeric:tabular-nums}
.pp small{font-weight:400;font-size:.75rem;color:var(--muted);margin-left:.3rem}
.prow p{margin:0 0 .9rem 52px;color:var(--muted);font-size:.93rem}
@media(max-width:860px){.prices{grid-template-columns:1fr}.prices .side{position:static}}
@media(max-width:560px){.prow summary{grid-template-columns:32px 1fr auto}.pt{display:none}.prow p{margin-left:0}}
.note{font-size:.88rem;color:var(--muted);margin-top:1rem}
.doc{display:grid;grid-template-columns:auto 1fr;gap:2rem;align-items:center;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:clamp(1.2rem,4vw,2.4rem)}
.doc .ph{width:clamp(9rem,22vw,14rem);aspect-ratio:1/1;border-radius:50%}
.doc .tags{display:flex;gap:.4rem;flex-wrap:wrap;margin-top:.8rem}
.doc .tags span{padding:.3rem .7rem;border-radius:8px;background:var(--sky);font-size:.85rem;font-weight:600;color:var(--ink)}
.doc p{margin:.5rem 0 0}
@media(max-width:640px){.doc{grid-template-columns:1fr}.doc .ph{margin:0 auto}}
.revhead{display:flex;align-items:end;justify-content:space-between;gap:1rem;flex-wrap:wrap}
.score{display:flex;align-items:center;gap:.9rem;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:.7rem 1.1rem}
.score b{font:400 2.2rem var(--display);color:var(--ink)}
.score .stars{color:var(--star);letter-spacing:.1em}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1.6rem}
.rev{margin:0;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:1.4rem;display:flex;flex-direction:column;gap:.6rem}
.rev .stars{color:var(--star);letter-spacing:.1em}.rev blockquote{margin:0;flex:1;color:var(--ink)}.rev figcaption{font-weight:700;font-size:.9rem}
@media(max-width:860px){.revs{grid-template-columns:1fr}}
.twocol{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-top:3rem}
.twocol>div{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:clamp(1.2rem,4vw,2.4rem)}
.twocol h3{font:400 1.6rem var(--display);margin-bottom:.4rem}.twocol p{color:var(--muted)}
@media(max-width:860px){.twocol{grid-template-columns:1fr}}
.contact{background:var(--ink);color:#E4EDF4;padding-block:4.5rem;--line:rgba(255,255,255,.16);--muted:#A9BCCB}
.contact h2{color:#fff}
.cinfo{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem;margin-top:2rem}
.cinfo h3{font-size:.8rem;letter-spacing:.1em;text-transform:uppercase;color:var(--accent2);margin-bottom:.6rem}
.cinfo p{margin:.2rem 0}.cinfo .muted{color:var(--muted);font-size:.9rem}
.contact .phone a{font:400 1.8rem var(--display);color:#fff;text-decoration:none}
.contact .btn.ghost{color:#fff;border-color:var(--accent2)}
.contact .hours tr.today{color:var(--accent2)}
@media(max-width:860px){.cinfo{grid-template-columns:1fr}}
footer{padding-block:2rem 3rem;color:var(--muted);font-size:.86rem}
""" + FORM_CSS + RQ_CSS + "</style>\n"

    why = [("exam", "Време за вас", "Time for you", "Един пациент на час – обясняваме всичко спокойно.", "One patient per slot, so we explain everything calmly."),
           ("child", "Цялото семейство", "The whole family", "Възрастни и деца от 2–3 години при един лекар.", "Adults and children from age 2–3 with one dentist."),
           ("filling", "Ясни цени", "Clear prices", "Публичен ценоразпис и план с цена преди лечение.", "A public price list and a priced plan before treatment."),
           ("kids_exam", "НЗОК", "NHIF (НЗОК)", "Договор с НЗОК за прегледи и част от леченията.", "NHIF contract for check-ups and some treatments.")]
    why_html = "".join(f'<div>{ICONS[ic]}<h3 data-bi="{a}|{b}"></h3><p data-bi="{c}|{d}"></p></div>' for ic, a, b, c, d in why)

    G_BODY = f'''<div class="mockbar"><span data-t="mock"></span> G · Семеен, светлосин</div>
<div class="util"><div class="w"><span data-open-now></span><span class="hide-s">{rating} · {rv}</span><a href="tel:{CLINIC["phone_intl"]}">{CLINIC["phone"]}</a></div></div>
<header class="top"><div class="w nav"><a class="logo" href="#top">{ICONS["child"]}<span data-bi="Ки-Дент|Ki-Dent"></span></a>
  <nav>{nav_links()}</nav>{lang_toggle()}<a class="btn" href="#request" data-t="book"></a></div></header>
<main id="top">
<div class="w hero">
  <div><div class="eb" data-t="accepting"></div>
    <h1 data-bi="Семеен зъболекар до бул. „Шипченски проход“|Your family dentist on Shipchenski Prohod"></h1>
    <p data-bi="Д-р Ирена Христова лекува възрастни и деца в спокоен кабинет, с ясен план и цена преди всяко лечение.|Dr Irena Hristova treats adults and children in a calm practice, with a clear plan and price before any treatment."></p>
    <div class="cta"><a class="btn" href="#request" data-t="book"></a><a class="btn light" href="#prices" data-bi="Услуги и цени|Treatments and prices"></a></div></div>
  {ph("photo_family")}
</div>
<div class="w"><div class="stats">
  <div><b>{CLINIC["rating"]}</b><span>{rv}</span></div>
  <div><b data-t="nzok_short"></b><span data-bi="договор за прегледи и лечение|contract for check-ups and treatment"></span></div>
  <div><b>2+</b><span data-bi="години – първи детски преглед|years – first children's check-up"></span></div>
  <div><b>1</b><span data-bi="пациент на час, без бързане|patient per slot, no rush"></span></div></div>
  <div class="accept"><b data-t="accepting"></b><span class="tag">✓ <span data-t="nzok"></span></span><span class="tag">✓ <span data-t="kids_welcome"></span></span>
    <span class="tag">✓ <span data-bi="Цени в евро, публичен ценоразпис|Prices in euro, public price list"></span></span></div></div>
<section class="s"><div class="w"><div class="eb" data-t="why_title"></div><h2 data-bi="Малък кабинет с време за всеки|A small practice with time for everyone"></h2>
  <div class="why">{why_html}</div></div></section>
<section id="kids"><div class="w"><div class="kids">{ph("photo_wall")}
  <div><div class="eb" data-t="kids_title"></div><h2 data-bi="Първото посещение на вашето дете|Your child's first visit"></h2>
    <p class="lead" data-t="kids_lead"></p><p data-t="kids_p"></p>
    <ul><li data-t="kids_b1"></li><li data-t="kids_b2"></li><li data-t="kids_b3"></li><li data-t="kids_b4"></li></ul></div></div></div></section>
<section class="s" id="prices"><div class="w prices">
  <div class="side"><div class="eb" data-t="nav_prices"></div><h2 data-t="prices_title"></h2><p data-t="prices_lead"></p><p class="note" data-t="nzok_note"></p>
    <a class="btn" href="#request" data-t="book"></a></div>
  <div data-prices="rows"></div></div></section>
<section style="padding-bottom:4.5rem" id="about"><div class="w"><div class="doc">{ph("photo_doctor")}
  <div><div class="eb" data-t="about_title"></div><h2 data-bi="д-р Ирена Христова|Dr Irena Hristova"></h2>
    <div class="tags"><span data-bi="Дентален лекар|Dentist"></span><span data-bi="Възрастни и деца|Adults and children"></span><span data-t="nzok"></span></div>
    <p data-t="about_p1"></p><p data-t="about_p2"></p></div></div></div></section>
<section style="padding-bottom:4.5rem" id="reviews"><div class="w">
  <div class="revhead"><div><div class="eb" data-t="nav_reviews"></div><h2 data-t="reviews_title"></h2><p class="note" data-t="reviews_note"></p></div>
    <div class="score"><b>{CLINIC["rating"]}</b><div><div class="stars">★★★★★</div><span>{rv}</span></div></div></div>
  <div class="revs" data-reviews></div>
  <div class="twocol" id="request">
    <div><h3 data-t="rq_title"></h3><p data-t="rq_lead"></p>{rq_form()}</div>
    <div><h3 data-t="fb_title"></h3><p data-t="fb_lead"></p>{feedback_form()}</div></div></div></section>
<section class="contact" id="contact"><div class="w"><h2 data-t="contact_title"></h2>{contact_block()}</div></section>
</main>
{footer}
'''

    page("kident-e.html", "Ки-Дент · Макет E", E_CSS, E_BODY, "e")
    page("kident-f.html", "Ки-Дент · Макет F", F_CSS, F_BODY, "f")
    page("kident-g.html", "Ки-Дент · Макет G", G_CSS, G_BODY, "g")
