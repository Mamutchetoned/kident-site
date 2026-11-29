"""Build the three Ki-Dent mock-up pages into build/.

python3 build.py   (reads content.py + prices.json)
"""
import json
import pathlib

from content import CATEGORIES, CLINIC, HOURS, ICONS, PROCEDURES, REVIEWS, T

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "build"
OUT.mkdir(exist_ok=True)

T.update({
    "more": ("Как протича", "How it works"),
    "when_title": ("Кога е нужно", "When it's needed"),
    "how_title": ("Как протича", "How it works"),
    "after_title": ("След процедурата", "Afterwards"),
    "anatomy_title": ("Как е устроен зъбът", "How a tooth is built"),
    "price": ("Цена", "Price"),
    "duration": ("Продължителност", "Duration"),
    "nzok_yes": ("Може да се поеме от НЗОК", "May be covered by the NHIF (НЗОК)"),
    "disclaimer": ("Информацията е обща и не замества преглед. Точният план и цената се определят след преглед.",
                   "This is general information and does not replace a check-up. The exact plan and price are set after an examination."),
    "home": ("Начало", "Home"),
    "services": ("Услуги", "Treatments"),
    "prev": ("Предишна", "Previous"),
    "next": ("Следваща", "Next"),
    "all_services": ("Всички услуги", "All treatments"),
    "all_mockups": ("Всички макети", "All mock-ups"),
    "diagram_note": ("Схемите са опростени, за да се вижда идеята.", "Diagrams are simplified to show the idea."),
})

prices = json.loads((ROOT / "prices.json").read_text(encoding="utf-8"))

procs = []
for (key, cat, icon, nzok, nbg, nen, dbg, den, tbg, ten) in PROCEDURES:
    p = prices.get(key)
    if p is None or p.get("price") is None:
        continue
    procs.append({"key": key, "cat": cat, "icon": icon, "nzok": nzok,
                  "name": [nbg, nen], "desc": [dbg, den], "time": [tbg, ten],
                  "price": p["price"], "from": p.get("from", False), "unit": p.get("unit")})

DATA = {
    "T": T, "procs": procs, "cats": CATEGORIES, "hours": HOURS, "reviews": REVIEWS,
    "icons": ICONS, "clinic": CLINIC,
}

SHARED_JS = r"""
const D = __DATA__;
let lang = 'bg';
try { lang = localStorage.getItem('kd-lang') || 'bg'; } catch (e) {}
const L = () => (lang === 'bg' ? 0 : 1);
const t = k => (D.T[k] ? D.T[k][L()] : k);
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function money(p) {
  const n = Math.round(p.price);
  const v = lang === 'bg' ? n + ' €' : '€' + n;
  return (p.from ? t('from') + ' ' : '') + v;
}
function unit(p) { return p.unit ? p.unit[L()] : ''; }
let activeCat = 'all';

function renderPrices() {
  const host = document.querySelector('[data-prices]');
  if (!host) return;
  const mode = host.dataset.prices;
  const chips = document.querySelector('[data-chips]');
  if (chips) {
    chips.innerHTML = [['all', t('all'), t('all')], ...D.cats].map(c =>
      `<button type="button" class="chip" aria-pressed="${activeCat === c[0]}" data-cat="${c[0]}">${esc(c[0] === 'all' ? t('all') : c[1 + L()])}</button>`).join('');
    chips.querySelectorAll('button').forEach(b => b.onclick = () => { activeCat = b.dataset.cat; renderPrices(); });
  }
  const nz = p => p.nzok ? `<span class="nz" title="${esc(t('nzok'))}">${esc(t('nzok_short'))}</span>` : '';
  if (mode === 'links') {
    host.innerHTML = D.cats.map(c => {
      const items = D.procs.filter(p => p.cat === c[0]);
      if (!items.length) return '';
      return `<section class="pgroup cat-${c[0]}"><h3 class="pg-h">${esc(c[1 + L()])}</h3><div class="lgrid">${items.map(p => `
        <a class="lcard" href="p/${p.key}.html"><span class="li">${D.icons[p.icon]}</span>
          <span class="lt"><b>${esc(p.name[L()])}${nz(p)}</b><span>${esc(p.desc[L()])}</span></span>
          <span class="lf"><span class="lp">${money(p)}<small>${esc(unit(p))}</small></span><span class="lmore">${esc(t('more'))} →</span></span></a>`).join('')}</div></section>`;
    }).join('');
    return;
  }
  if (mode === 'cards') {
    const list = D.procs.filter(p => activeCat === 'all' || p.cat === activeCat);
    host.innerHTML = list.map(p => `
      <article class="pcard cat-${p.cat}">
        <div class="pill">${D.icons[p.icon]}</div>
        <h3>${esc(p.name[L()])}</h3>
        <p>${esc(p.desc[L()])}</p>
        <div class="pmeta"><span>${esc(p.time[L()])}</span>${nz(p)}</div>
        <div class="pprice">${money(p)}<small>${esc(unit(p))}</small></div>
      </article>`).join('');
    return;
  }
  host.innerHTML = D.cats.map(c => {
    const items = D.procs.filter(p => p.cat === c[0]);
    if (!items.length) return '';
    if (mode === 'rows') {
      return `<section class="pgroup"><h3 class="pg-h">${esc(c[1 + L()])}</h3>${items.map(p => `
        <details class="prow">
          <summary><span class="pi">${D.icons[p.icon]}</span><span class="pn">${esc(p.name[L()])}${nz(p)}</span>
          <span class="pt">${esc(p.time[L()])}</span><span class="pp">${money(p)}<small>${esc(unit(p))}</small></span></summary>
          <p>${esc(p.desc[L()])}</p>
        </details>`).join('')}</section>`;
    }
    return `<section class="pgroup"><h3 class="pg-h">${esc(c[1 + L()])}</h3>${items.map(p => `
      <div class="mrow"><span class="mi">${D.icons[p.icon]}</span>
        <div class="mb"><div class="ml"><span class="mn">${esc(p.name[L()])}${nz(p)}</span><span class="dots"></span>
        <span class="mp">${money(p)}<small>${esc(unit(p))}</small></span></div>
        <p>${esc(p.desc[L()])} <em>${esc(p.time[L()])}</em></p></div></div>`).join('')}</section>`;
  }).join('');
}

function renderHours() {
  const today = (new Date().getDay() + 6) % 7;
  document.querySelectorAll('[data-hours]').forEach(tb => {
    tb.innerHTML = D.hours.map((h, i) => `<tr class="${i === today ? 'today' : ''}${h[2] ? '' : ' off'}">
      <th scope="row">${esc(h[L()])}</th><td>${esc(h[2] || t('closed'))}</td></tr>`).join('');
  });
  const now = new Date(); const h = D.hours[today][2];
  document.querySelectorAll('[data-open-now]').forEach(el => {
    let open = false;
    if (h) { const [a, b] = h.split('–').map(s => s.trim().split(':').map(Number));
      const m = now.getHours() * 60 + now.getMinutes(); open = m >= a[0]*60+a[1] && m < b[0]*60+b[1]; }
    el.dataset.state = open ? 'open' : 'closed';
    el.textContent = open ? (lang === 'bg' ? 'Отворено сега · ' + h : 'Open now · ' + h)
      : (lang === 'bg' ? 'Затворено сега' : 'Closed now') + (h ? ' · ' + (lang === 'bg' ? 'днес ' : 'today ') + h : '');
  });
}

function renderReviews() {
  document.querySelectorAll('[data-reviews]').forEach(host => {
    host.innerHTML = D.reviews.map(r => `<figure class="rev"><div class="stars" aria-label="5/5">★★★★★</div>
      <blockquote>${esc(r[2 + L()])}</blockquote><figcaption>${esc(r[L()])}</figcaption></figure>`).join('');
  });
}

function applyLang() {
  document.documentElement.lang = lang;
  document.querySelectorAll('[data-t]').forEach(el => { el.textContent = t(el.dataset.t); });
  document.querySelectorAll('[data-tl]').forEach(el => { el.setAttribute('aria-label', t(el.dataset.tl)); });
  document.querySelectorAll('[data-bi]').forEach(el => { el.textContent = el.dataset.bi.split('|')[L()]; });
  document.querySelectorAll('[data-lang-btn]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.langBtn === lang)));
  renderPrices(); renderHours(); renderReviews();
}
document.querySelectorAll('[data-lang-btn]').forEach(b => b.addEventListener('click', () => {
  lang = b.dataset.langBtn; try { localStorage.setItem('kd-lang', lang); } catch (e) {} applyLang();
}));
document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', () => {
  const v = b.dataset.copy;
  const done = () => { b.textContent = t('copied'); setTimeout(() => b.textContent = t('copy'), 1500); };
  try { navigator.clipboard.writeText(v).then(done, done); } catch (e) { done(); }
}));
const fb = document.getElementById('fb-form');
if (fb) fb.addEventListener('submit', e => {
  e.preventDefault();
  const msg = document.getElementById('fb-msg');
  const txt = document.getElementById('fb-text').value.trim();
  const rated = fb.querySelector('input[name="fb-rating"]:checked');
  if (!txt || !rated) { msg.textContent = t('fb_err'); msg.dataset.state = 'err'; return; }
  msg.textContent = t('fb_thanks'); msg.dataset.state = 'ok'; fb.reset();
});
applyLang();
"""


SITE = ROOT / "docs"
DOC_HEAD = ('<!doctype html>\n<html lang="bg">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<meta name="robots" content="noindex">\n'
            '<style>*,*::before,*::after{box-sizing:border-box}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n')


def site_doc(head_and_body):
    return DOC_HEAD + head_and_body + "\n</html>\n"


def mockbar_link(body, back="../"):
    return body.replace('<div class="mockbar">',
                        f'<div class="mockbar"><a href="{back}" style="color:inherit" data-t="all_mockups"></a> · ', 1)


def page(fname, title, head_css, body, site_dir=None):
    js = SHARED_JS.replace("__DATA__", json.dumps(DATA, ensure_ascii=False))
    html = (f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            + head_css + body + f"\n<script>{js}</script>\n")
    (OUT / fname).write_text(html, encoding="utf-8")
    print(fname, len(html) // 1024, "KB")
    if site_dir:
        d = SITE / site_dir
        d.mkdir(parents=True, exist_ok=True)
        doc = f'<title>{title}</title>\n' + head_css + mockbar_link(body) + f"\n<script>{js}</script>\n"
        (d / "index.html").write_text(site_doc(doc), encoding="utf-8")


def lang_toggle():
    return ('<div class="lang" role="group" aria-label="Език / Language">'
            '<button type="button" data-lang-btn="bg">БГ</button>'
            '<button type="button" data-lang-btn="en">EN</button></div>')


def feedback_form():
    stars = "".join(
        f'<input type="radio" id="fb-r{i}" name="fb-rating" value="{i}"><label for="fb-r{i}" aria-label="{i}">★</label>'
        for i in range(5, 0, -1))
    return f'''<form id="fb-form" class="fb" novalidate>
  <label for="fb-name" data-t="fb_name"></label><input id="fb-name" type="text" autocomplete="given-name">
  <fieldset class="rating"><legend data-t="fb_rating"></legend><div class="starpick">{stars}</div></fieldset>
  <label for="fb-text" data-t="fb_text"></label><textarea id="fb-text" rows="4"></textarea>
  <label class="consent"><input id="fb-consent" type="checkbox" checked> <span data-t="fb_consent"></span></label>
  <button type="submit" class="btn" data-t="fb_send"></button>
  <p id="fb-msg" role="status"></p>
  <a class="glink" href="{CLINIC["maps_url"]}" target="_blank" rel="noopener" data-t="fb_google"></a>
</form>'''


def contact_block():
    return f'''<div class="cinfo">
  <div><h3 data-t="address"></h3><p data-bi="{CLINIC["address_bg"]}|{CLINIC["address_en"]}"></p>
    <p class="muted" data-bi="{CLINIC["building_bg"]}|{CLINIC["building_en"]}"></p>
    <a class="btn ghost" href="{CLINIC["maps_url"]}" target="_blank" rel="noopener" data-t="directions"></a></div>
  <div><h3 data-t="phone"></h3><p class="phone"><a href="tel:{CLINIC["phone_intl"]}">{CLINIC["phone"]}</a>
    <button type="button" class="copy" data-copy="{CLINIC["phone"]}" data-t="copy"></button></p>
    <p class="muted" data-t="by_appt"></p></div>
  <div><h3 data-t="hours"></h3><table class="hours"><tbody data-hours></tbody></table></div>
</div>'''


def steps():
    return "".join(f'<li><h3 data-t="s{i}"></h3><p data-t="s{i}d"></p></li>' for i in range(1, 5))


FORM_CSS = """
.fb{display:grid;gap:.5rem;max-width:34rem}
.fb input[type=text],.fb textarea{font:inherit;padding:.7rem .8rem;border:1px solid var(--line);border-radius:var(--r-s);background:var(--surface);color:var(--ink)}
.fb fieldset{border:0;padding:0;margin:.4rem 0}
.fb legend{margin-bottom:.2rem}
.starpick{display:inline-flex;flex-direction:row-reverse;gap:.15rem}
.starpick input{position:absolute;opacity:0;width:1px;height:1px}
.starpick label{font-size:1.9rem;line-height:1;color:var(--line);cursor:pointer}
.starpick input:checked~label,.starpick label:hover,.starpick label:hover~label{color:var(--star)}
.starpick input:focus-visible+label{outline:2px solid var(--accent);outline-offset:2px}
.consent{display:flex;gap:.5rem;align-items:flex-start;font-size:.9rem}
#fb-msg{min-height:1.4em;margin:0;font-size:.95rem}
#fb-msg[data-state=err]{color:var(--err)}
.glink{color:inherit;font-size:.95rem}
.copy{font:inherit;font-size:.8rem;margin-left:.6rem;padding:.25rem .6rem;border-radius:99px;border:1px solid var(--line);background:transparent;color:inherit;cursor:pointer}
.hours{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}
.hours th,.hours td{text-align:left;padding:.35rem 0;font-weight:400;border-bottom:1px solid var(--line)}
.hours td{text-align:right}
.hours tr.off{color:var(--muted)}
.hours tr.today th,.hours tr.today td{font-weight:700}
.nz{display:inline-block;margin-left:.45rem;padding:.08rem .4rem;border-radius:4px;font-size:.68rem;font-weight:700;letter-spacing:.04em;vertical-align:middle;background:var(--nz-bg);color:var(--nz-fg)}
.lang{display:inline-flex;border:1px solid var(--line);border-radius:99px;padding:2px}
.lang button{font:inherit;font-size:.8rem;font-weight:700;border:0;background:transparent;color:inherit;padding:.3rem .65rem;border-radius:99px;cursor:pointer}
.lang button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.ph{display:grid;place-items:center;text-align:center;color:var(--muted);font-size:.85rem;background:repeating-linear-gradient(135deg,var(--ph1) 0 12px,var(--ph2) 12px 24px);border:1.5px dashed var(--line)}
.ph b{display:block;color:var(--ink);font-size:.95rem;margin-bottom:.2rem}
.mockbar{font-size:.75rem;letter-spacing:.06em;text-transform:uppercase;text-align:center;padding:.35rem 1rem;background:var(--ink);color:var(--bg)}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""


def ph(key, cls=""):
    return f'<div class="ph {cls}"><div><b data-t="{key}"></b><span data-t="photo_hint"></span></div></div>'


# ---------------------------------------------------------------- A: warm & friendly
A_CSS = """<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@600;800;900&family=Golos+Text:wght@400;500;700&display=swap">
<style>
/* Layout: soft rounded bands; split hero with a blob-framed photo; kids band in sunshine yellow; filterable price cards */
:root{--bg:#F2F7F6;--surface:#FFFFFF;--ink:#13344B;--muted:#58738A;--line:#D3E1E2;--accent:#2B9A8C;--sun:#F7B53B;--sun-soft:#FFF1CF;
--ill:#2B9A8C;--star:#F2A516;--err:#B3261E;--nz-bg:#DDF1EE;--nz-fg:#1C6E64;--ph1:#E6F0EF;--ph2:#EEF5F4;
--display:"Nunito",ui-rounded,system-ui,sans-serif;--body:"Golos Text",system-ui,-apple-system,sans-serif;--r:28px;--r-s:14px;color-scheme:light}
body{background:var(--bg);color:var(--ink);font:400 1.02rem/1.6 var(--body)}
.w{max-width:72rem;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);text-wrap:balance;margin:0}
h2{font-size:clamp(1.9rem,4vw,2.7rem);font-weight:900;letter-spacing:-.01em}
a{color:var(--accent)}
.btn{display:inline-flex;align-items:center;gap:.5rem;font:700 1rem var(--body);padding:.85rem 1.4rem;border-radius:99px;border:0;background:var(--accent);color:#fff;text-decoration:none;cursor:pointer}
.btn.ghost{background:transparent;color:var(--accent);border:2px solid var(--accent);padding:.6rem 1.1rem;margin-top:.6rem}
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.nav{display:flex;align-items:center;gap:1.2rem;padding-block:.8rem;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:.55rem;font:900 1.35rem var(--display);color:var(--ink);text-decoration:none}
.logo svg{width:34px;height:34px;color:var(--accent);--ill:var(--sun)}
.nav nav{display:flex;gap:1.1rem;margin-left:auto;flex-wrap:wrap}
.nav nav a{color:var(--ink);text-decoration:none;font-weight:500}
@media(max-width:760px){.nav nav{display:none}.nav .lang{margin-left:auto}}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:3rem;align-items:center;padding-block:3rem 4rem}
.kicker{font-weight:700;color:var(--accent);letter-spacing:.04em;text-transform:uppercase;font-size:.85rem}
.hero h1{font-size:clamp(2.4rem,5.6vw,4.2rem);font-weight:900;line-height:1.05;margin:.6rem 0 1rem}
.hero h1 span{color:var(--accent)}
.hero p.lead{font-size:1.15rem;color:var(--muted);max-width:34rem}
.cta{display:flex;gap:.8rem;flex-wrap:wrap;margin-top:1.6rem;align-items:center}
.cta .tel{font:800 1.25rem var(--display);color:var(--ink);text-decoration:none}
.badges{display:flex;gap:.6rem;flex-wrap:wrap;margin-top:1.8rem}
.badge{display:inline-flex;align-items:center;gap:.45rem;padding:.45rem .85rem;border-radius:99px;background:var(--surface);font-weight:500;font-size:.92rem;box-shadow:0 1px 0 var(--line)}
.badge b{font-family:var(--display);font-weight:900}
.badge.k{background:var(--sun-soft)}
.blob{position:relative;aspect-ratio:1/1;max-width:100%}
.blob .ph{position:absolute;inset:0;border-radius:58% 42% 47% 53%/45% 52% 48% 55%}
.blob .float{position:absolute;background:var(--surface);border-radius:20px;padding:.7rem .9rem;box-shadow:0 10px 30px -12px rgba(19,52,75,.35);font-size:.9rem;display:flex;gap:.6rem;align-items:center}
.blob .float svg{width:38px;height:38px;color:var(--accent);--ill:var(--sun)}
.blob .f1{left:-6%;bottom:12%}.blob .f2{right:-4%;top:10%}
@media(max-width:860px){.hero{grid-template-columns:1fr}.blob{max-width:26rem;margin:0 auto;width:100%}.blob .f1{left:0}.blob .f2{right:0}}
section.band{padding-block:4.5rem}
.about{display:grid;grid-template-columns:.8fr 1.2fr;gap:3rem;align-items:center}
.about .ph{aspect-ratio:4/5;border-radius:var(--r)}
.about p{max-width:36rem;color:var(--muted);font-size:1.08rem}
.about h2{margin-bottom:1rem}
@media(max-width:760px){.about{grid-template-columns:1fr}}
.kids{background:var(--sun-soft);border-radius:var(--r);padding:3rem clamp(1.2rem,4vw,3.5rem);display:grid;grid-template-columns:1fr 1fr;gap:2.5rem;align-items:center}
.kids .lead{font:800 1.35rem/1.35 var(--display);margin:.8rem 0}
.kids ul{list-style:none;padding:0;margin:1.2rem 0 0;display:grid;gap:.6rem}
.kids li{display:flex;gap:.6rem;align-items:flex-start}
.kids li::before{content:"";flex:none;width:.7rem;height:.7rem;margin-top:.45rem;border-radius:50%;background:var(--sun)}
.wall{position:relative;aspect-ratio:5/4}
.wall .ph{position:absolute;inset:8% 6%;border-radius:20px;background:var(--surface)}
.paper{position:absolute;width:30%;aspect-ratio:3/4;border-radius:6px;box-shadow:0 6px 14px -8px rgba(19,52,75,.4)}
.p1{left:0;top:0;background:#FFD7D7;transform:rotate(-8deg)}.p2{right:4%;top:-2%;background:#CDEBE6;transform:rotate(6deg)}
.p3{right:0;bottom:0;background:#D9E3FF;transform:rotate(-5deg)}.p4{left:6%;bottom:-2%;background:#FFE9A8;transform:rotate(7deg)}
.paper svg{width:70%;margin:15%;color:#13344B;--ill:#F27B5C}
@media(max-width:760px){.kids{grid-template-columns:1fr}}
.sec-head{display:flex;justify-content:space-between;align-items:end;gap:1rem;flex-wrap:wrap;margin-bottom:1.4rem}
.sec-head p{color:var(--muted);max-width:30rem;margin:.5rem 0 0}
.chips{display:flex;gap:.5rem;flex-wrap:wrap;margin-bottom:1.4rem}
.chip{font:500 .92rem var(--body);padding:.5rem 1rem;border-radius:99px;border:1px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer}
.chip[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(15.5rem,1fr));gap:1rem}
.pcard{background:var(--surface);border-radius:22px;padding:1.3rem;display:flex;flex-direction:column;gap:.55rem}
.pcard .pill{width:64px;height:64px;border-radius:18px;background:var(--bg);display:grid;place-items:center;color:var(--ink)}
.pcard .pill svg{width:48px;height:48px}
.pcard.cat-kids .pill{background:var(--sun-soft);--ill:#F27B5C}
.pcard h3{font-size:1.12rem;font-weight:800}
.pcard p{margin:0;color:var(--muted);font-size:.93rem;flex:1}
.pmeta{display:flex;justify-content:space-between;align-items:center;font-size:.85rem;color:var(--muted)}
.pprice{font:900 1.45rem var(--display);color:var(--ink);border-top:1px dashed var(--line);padding-top:.6rem}
.pprice small{font:500 .8rem var(--body);color:var(--muted);margin-left:.35rem}
.note{font-size:.88rem;color:var(--muted);margin-top:1.2rem;max-width:48rem}
.steps{list-style:none;padding:0;margin:2rem 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;counter-reset:s}
.steps li{background:var(--surface);border-radius:22px;padding:1.3rem;counter-increment:s}
.steps li::before{content:counter(s);display:grid;place-items:center;width:2.2rem;height:2.2rem;border-radius:50%;background:var(--accent);color:#fff;font:900 1.1rem var(--display);margin-bottom:.8rem}
.steps h3{font-size:1.1rem}.steps p{margin:.3rem 0 0;color:var(--muted);font-size:.93rem}
@media(max-width:860px){.steps{grid-template-columns:1fr 1fr}}@media(max-width:480px){.steps{grid-template-columns:1fr}}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1.6rem}
.rev{margin:0;background:var(--surface);border-radius:22px;padding:1.4rem;display:flex;flex-direction:column;gap:.6rem}
.rev .stars{color:var(--star);letter-spacing:.1em}
.rev blockquote{margin:0;flex:1}.rev figcaption{font-weight:700;font-size:.92rem}
@media(max-width:860px){.revs{grid-template-columns:1fr}}
.fbwrap{display:grid;grid-template-columns:1fr 1fr;gap:2.5rem;margin-top:3rem;background:var(--surface);border-radius:var(--r);padding:clamp(1.2rem,4vw,2.6rem)}
.fbwrap h3{font-size:1.6rem;font-weight:900}.fbwrap .muted{color:var(--muted)}
@media(max-width:760px){.fbwrap{grid-template-columns:1fr}}
.contact{background:var(--ink);color:#fff;border-radius:var(--r);padding:clamp(1.4rem,4vw,3rem);--line:rgba(255,255,255,.2);--muted:#B6C7D3}
.contact h2{color:#fff;margin-bottom:1.6rem}
.cinfo{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2rem}
.cinfo h3{font-size:1rem;color:var(--sun);text-transform:uppercase;letter-spacing:.06em;margin-bottom:.5rem}
.cinfo p{margin:.2rem 0}.cinfo .muted{color:var(--muted);font-size:.92rem}
.contact .phone a{font:900 1.6rem var(--display);color:#fff;text-decoration:none}
.contact .btn.ghost{color:#fff;border-color:var(--sun)}
.contact .hours tr.today{color:var(--sun)}
@media(max-width:860px){.cinfo{grid-template-columns:1fr}}
footer{padding-block:2rem 3rem;color:var(--muted);font-size:.88rem}
""" + FORM_CSS + "</style>\n"


def nav_links():
    return ''.join(f'<a href="#{h}" data-t="nav_{h}"></a>' for h in ("about", "kids", "prices", "reviews", "contact"))


A_BODY = f'''<div class="mockbar"><span data-t="mock"></span> A · Светло и топло</div>
<header class="top"><div class="w nav">
  <a class="logo" href="#top">{ICONS["child"]}<span data-bi="Ки-Дент|Ki-Dent"></span></a>
  <nav>{nav_links()}</nav>{lang_toggle()}
</div></header>
<main id="top">
<div class="w hero">
  <div>
    <div class="kicker" data-t="hero_kicker"></div>
    <h1 data-bi="Спокойно лечение за цялото семейство|Calm dental care for the whole family"></h1>
    <p class="lead" data-bi="Д-р Ирена Христова приема възрастни и деца в малък, тих кабинет до бул. „Шипченски проход“. Без бързане, с ясен план и цена предварително.|Dr Irena Hristova sees adults and children in a small, quiet practice on Shipchenski Prohod Blvd. Nobody is rushed, and you get a clear plan and price up front."></p>
    <div class="cta"><a class="btn" href="#contact" data-t="book"></a><a class="tel" href="tel:{CLINIC["phone_intl"]}">{CLINIC["phone"]}</a></div>
    <div class="badges">
      <span class="badge"><b>★ {CLINIC["rating"]}</b><span>{CLINIC["reviews"]} <span data-t="reviews_word"></span> <span data-t="rating_label"></span></span></span>
      <span class="badge" data-t="nzok"></span><span class="badge k" data-t="kids_welcome"></span>
    </div>
  </div>
  <div class="blob">{ph("photo_doctor")}
    <div class="float f1">{ICONS["child"]}<span data-bi="Деца от 2–3 години|Children from age 2–3"></span></div>
    <div class="float f2"><b>★★★★★</b>&nbsp;<span>{CLINIC["rating"]}</span></div>
  </div>
</div>
<section class="band" id="about"><div class="w about">{ph("photo_room")}
  <div><h2 data-t="about_title"></h2><p data-t="about_p1"></p><p data-t="about_p2"></p></div></div></section>
<section id="kids"><div class="w"><div class="kids">
  <div><h2 data-t="kids_title"></h2><p class="lead" data-t="kids_lead"></p><p data-t="kids_p"></p>
    <ul><li data-t="kids_b1"></li><li data-t="kids_b2"></li><li data-t="kids_b3"></li><li data-t="kids_b4"></li></ul></div>
  <div class="wall">{ph("photo_wall")}
    <div class="paper p1">{ICONS["child"]}</div><div class="paper p2">{ICONS["kids_exam"]}</div>
    <div class="paper p3">{ICONS["fluoride"]}</div><div class="paper p4">{ICONS["sealant"]}</div></div>
</div></div></section>
<section class="band" id="prices"><div class="w">
  <div class="sec-head"><div><h2 data-t="prices_title"></h2><p data-t="prices_lead"></p></div></div>
  <div class="chips" data-chips></div>
  <div class="pgrid" data-prices="cards"></div>
  <p class="note" data-t="nzok_note"></p>
  <h2 style="margin-top:4rem" data-t="steps_title"></h2><ol class="steps">{steps()}</ol>
</div></section>
<section class="band" id="reviews" style="padding-top:0"><div class="w">
  <h2 data-t="reviews_title"></h2><p class="note" data-t="reviews_note"></p>
  <div class="revs" data-reviews></div>
  <div class="fbwrap"><div><h3 data-t="fb_title"></h3><p class="muted" data-t="fb_lead"></p></div>{feedback_form()}</div>
</div></section>
<section id="contact"><div class="w"><div class="contact"><h2 data-t="contact_title"></h2>{contact_block()}</div></div></section>
</main>
<footer class="w"><b data-bi="Ки-Дент · д-р Ирена Христова|Ki-Dent · Dr Irena Hristova"></b> · <span data-t="footer"></span></footer>
'''

# ---------------------------------------------------------------- B: clean & precise
B_CSS = """<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Layout: white page on a 12-column grid; hero = big statement + live "open now" info panel; prices as an expandable table by category */
:root{--bg:#FFFFFF;--surface:#F3F6F8;--ink:#0D1B26;--muted:#5A6A78;--line:#DCE3E9;--accent:#0A6B95;--accent-soft:#E3F1F7;--kid:#E86F4C;
--ill:#0A6B95;--star:#E9A23B;--err:#B3261E;--nz-bg:#E3F1F7;--nz-fg:#0A6B95;--ph1:#EEF2F5;--ph2:#F6F8FA;
--display:"Onest",system-ui,sans-serif;--body:"Onest",system-ui,-apple-system,sans-serif;--mono:"IBM Plex Mono",ui-monospace,monospace;--r-s:8px;color-scheme:light}
body{background:var(--bg);color:var(--ink);font:400 1rem/1.6 var(--body)}
.w{max-width:76rem;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);text-wrap:balance;margin:0;letter-spacing:-.02em}
h2{font-size:clamp(1.8rem,3.6vw,2.6rem);font-weight:600}
.eyebrow{font:500 .78rem var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}
.btn{display:inline-flex;align-items:center;font:600 .98rem var(--body);padding:.8rem 1.3rem;border-radius:var(--r-s);border:0;background:var(--ink);color:#fff;text-decoration:none;cursor:pointer}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--ink);margin-top:.8rem}
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.nav{display:flex;align-items:center;gap:1.5rem;padding-block:.9rem;flex-wrap:wrap}
.logo{display:flex;align-items:baseline;gap:.5rem;color:var(--ink);text-decoration:none}
.logo b{font:700 1.3rem var(--display);letter-spacing:-.03em}
.logo span{font:400 .75rem var(--mono);color:var(--muted)}
.nav nav{display:flex;gap:1.4rem;margin-left:auto}
.nav nav a{color:var(--muted);text-decoration:none;font-size:.95rem}.nav nav a:hover{color:var(--ink)}
@media(max-width:820px){.nav nav{display:none}.nav .lang{margin-left:auto}}
.hero{display:grid;grid-template-columns:repeat(12,1fr);gap:1.5rem;padding-block:4rem 3rem;align-items:end}
.hero .txt{grid-column:1/8}
.hero h1{font-size:clamp(2.5rem,6vw,4.8rem);font-weight:600;line-height:1.02;margin:.8rem 0 1.2rem}
.hero h1 em{font-style:normal;color:var(--accent)}
.hero p{font-size:1.15rem;color:var(--muted);max-width:33rem;margin:0}
.panel{grid-column:8/13;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.panel .row{display:flex;justify-content:space-between;gap:1rem;padding:.9rem 1.1rem;border-bottom:1px solid var(--line);font-size:.95rem}
.panel .row:last-child{border-bottom:0}
.panel .row span:first-child{color:var(--muted);font:400 .8rem var(--mono);text-transform:uppercase;letter-spacing:.06em;padding-top:.15rem}
.panel .row b{font-weight:600;text-align:right}
.status{display:inline-flex;align-items:center;gap:.45rem;font-weight:600}
.status::before{content:"";width:.55rem;height:.55rem;border-radius:50%;background:var(--muted)}
.status[data-state=open]::before{background:#1E9E5A}
.panel .act{display:flex;gap:.6rem;padding:1rem 1.1rem;background:var(--surface)}
.panel .act .btn{flex:1;justify-content:center}
.panel .act .btn.ghost{margin:0}
@media(max-width:900px){.hero .txt,.panel{grid-column:1/-1}}
.strip{display:grid;grid-template-columns:2fr 1fr 1fr;gap:1rem;padding-bottom:4rem}
.strip .ph{border-radius:12px;min-height:15rem}
@media(max-width:700px){.strip{grid-template-columns:1fr 1fr}.strip .ph:first-child{grid-column:1/-1}}
section.s{padding-block:4.5rem;border-top:1px solid var(--line)}
.two{display:grid;grid-template-columns:repeat(12,1fr);gap:1.5rem}
.two>.l{grid-column:1/5}.two>.r{grid-column:5/13;min-width:0}
@media(max-width:900px){.two>.l,.two>.r{grid-column:1/-1}}
.two .l p{color:var(--muted)}
.about p{font-size:1.2rem;line-height:1.55;max-width:42rem;margin:0 0 1rem}
.kidsbox{background:var(--surface);border-radius:12px;padding:clamp(1.2rem,3vw,2.2rem);display:grid;grid-template-columns:1.3fr 1fr;gap:2rem}
.kidsbox .big{font-size:1.4rem;font-weight:600;line-height:1.35;margin:0 0 .8rem;color:var(--ink)}
.kidsbox p{color:var(--muted)}
.kidsbox ul{list-style:none;margin:0;padding:0;display:grid;gap:0;align-content:start}
.kidsbox li{padding:.75rem 0;border-bottom:1px solid var(--line);display:flex;gap:.7rem}
.kidsbox li::before{content:"+";font-family:var(--mono);color:var(--kid);font-weight:500}
.kidsbox .ph{border-radius:10px;min-height:11rem;margin-top:1rem}
.kidtag{display:inline-flex;align-items:center;gap:.5rem;font:500 .78rem var(--mono);text-transform:uppercase;letter-spacing:.08em;color:var(--kid)}
.kidtag svg{width:28px;height:28px;color:var(--ink);--ill:var(--kid)}
@media(max-width:800px){.kidsbox{grid-template-columns:1fr}}
.pgroup{margin-bottom:2.2rem}
.pg-h{font:500 .8rem var(--mono);text-transform:uppercase;letter-spacing:.08em;color:var(--muted);padding-bottom:.6rem;border-bottom:1px solid var(--ink)}
.prow{border-bottom:1px solid var(--line)}
.prow summary{list-style:none;display:grid;grid-template-columns:44px 1fr auto 7rem;gap:1rem;align-items:center;padding:.75rem 0;cursor:pointer}
.prow summary::-webkit-details-marker{display:none}
.pi svg{width:40px;height:40px;display:block}
.pn{font-weight:500}
.pt{font:400 .82rem var(--mono);color:var(--muted)}
.pp{font:500 1.05rem var(--mono);text-align:right;font-variant-numeric:tabular-nums}
.pp small{display:block;font-size:.72rem;color:var(--muted)}
.prow p{margin:0 0 1rem calc(44px + 1rem);color:var(--muted);max-width:40rem}
.prow[open] summary .pn{color:var(--accent)}
@media(max-width:600px){.prow summary{grid-template-columns:36px 1fr auto}.pt{display:none}.prow p{margin-left:0}.pi svg{width:34px;height:34px}}
.note{font-size:.9rem;color:var(--muted);max-width:46rem}
.steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--ink);counter-reset:s}
.steps li{padding:1.2rem 1.2rem 0 0;counter-increment:s}
.steps li::before{content:"0" counter(s);font:500 .8rem var(--mono);color:var(--accent)}
.steps h3{font-size:1.1rem;font-weight:600;margin:.5rem 0 .3rem}.steps p{margin:0;color:var(--muted);font-size:.95rem}
@media(max-width:800px){.steps{grid-template-columns:1fr 1fr;gap:1rem}}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem}
.rev{margin:0;border-top:2px solid var(--ink);padding-top:1rem;display:flex;flex-direction:column;gap:.6rem}
.rev .stars{color:var(--star);font-size:.9rem;letter-spacing:.12em}
.rev blockquote{margin:0;font-size:1.05rem;flex:1}.rev figcaption{font:500 .8rem var(--mono);color:var(--muted)}
@media(max-width:800px){.revs{grid-template-columns:1fr}}
.fbwrap{margin-top:3rem;display:grid;grid-template-columns:1fr 1.4fr;gap:2rem;padding:clamp(1.2rem,3vw,2rem);background:var(--surface);border-radius:12px}
.fbwrap h3{font-size:1.4rem;font-weight:600}.fbwrap p{color:var(--muted)}
@media(max-width:800px){.fbwrap{grid-template-columns:1fr}}
.cinfo{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem}
.cinfo h3{font:500 .8rem var(--mono);text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin-bottom:.6rem}
.cinfo p{margin:.15rem 0}.cinfo .muted{color:var(--muted);font-size:.9rem}
.phone a{font-size:1.5rem;font-weight:600;color:var(--ink);text-decoration:none;font-variant-numeric:tabular-nums}
@media(max-width:800px){.cinfo{grid-template-columns:1fr}}
.hours tr.today th,.hours tr.today td{color:var(--accent)}
footer{border-top:1px solid var(--line);padding-block:1.5rem 3rem;color:var(--muted);font-size:.85rem;display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap}
""" + FORM_CSS + "</style>\n"

B_BODY = f'''<div class="mockbar"><span data-t="mock"></span> B · Чисто и модерно</div>
<header class="top"><div class="w nav">
  <a class="logo" href="#top"><b data-bi="Ки-Дент|Ki-Dent"></b><span data-bi="д-р Ирена Христова|Dr Irena Hristova"></span></a>
  <nav>{nav_links()}</nav>{lang_toggle()}
</div></header>
<main id="top">
<div class="w hero">
  <div class="txt"><div class="eyebrow" data-t="hero_kicker"></div>
    <h1 data-bi="Внимателна дентална медицина за възрастни и деца.|Careful dentistry for adults and children."></h1>
    <p data-bi="Малка практика с един лекар, ясни цени и време за всеки пациент. Договор с НЗОК.|A small single-dentist practice with clear prices and time for every patient. NHIF (НЗОК) contract."></p></div>
  <div class="panel">
    <div class="row"><span data-bi="Днес|Today"></span><b class="status" data-open-now></b></div>
    <div class="row"><span data-t="phone"></span><b>{CLINIC["phone"]}</b></div>
    <div class="row"><span data-t="address"></span><b data-bi="бул. „Шипченски проход“ 18|18 Shipchenski Prohod Blvd"></b></div>
    <div class="row"><span>Google</span><b>★ {CLINIC["rating"]} · {CLINIC["reviews"]} <span data-t="reviews_word"></span></b></div>
    <div class="act"><a class="btn" href="tel:{CLINIC["phone_intl"]}" data-t="call"></a><a class="btn ghost" href="#contact" data-t="nav_contact"></a></div>
  </div>
</div>
<div class="w strip">{ph("photo_room")}{ph("photo_doctor")}{ph("photo_wall")}</div>
<section class="s" id="about"><div class="w two">
  <div class="l"><div class="eyebrow">01</div><h2 data-t="about_title"></h2></div>
  <div class="r about"><p data-t="about_p1"></p><p data-t="about_p2"></p></div></div></section>
<section class="s" id="kids"><div class="w two">
  <div class="l"><div class="kidtag">{ICONS["child"]}<span data-t="kids_welcome"></span></div><h2 data-t="kids_title"></h2></div>
  <div class="r"><div class="kidsbox"><div><p class="big" data-t="kids_lead"></p><p data-t="kids_p"></p>{ph("photo_wall")}</div>
    <ul><li data-t="kids_b1"></li><li data-t="kids_b2"></li><li data-t="kids_b3"></li><li data-t="kids_b4"></li></ul></div></div></div></section>
<section class="s" id="prices"><div class="w two">
  <div class="l"><h2 data-t="prices_title"></h2><p data-t="prices_lead"></p><p class="note" data-t="nzok_note"></p></div>
  <div class="r" data-prices="rows"></div></div></section>
<section class="s"><div class="w"><h2 style="margin-bottom:1.6rem" data-t="steps_title"></h2><ol class="steps">{steps()}</ol></div></section>
<section class="s" id="reviews"><div class="w">
  <div class="sec"><h2 data-t="reviews_title"></h2><p class="note" data-t="reviews_note"></p></div>
  <div class="revs" data-reviews></div>
  <div class="fbwrap"><div><h3 data-t="fb_title"></h3><p data-t="fb_lead"></p></div>{feedback_form()}</div>
</div></section>
<section class="s" id="contact"><div class="w"><h2 style="margin-bottom:1.6rem" data-t="contact_title"></h2>{contact_block()}</div></section>
</main>
<footer class="w"><span data-bi="Ки-Дент · д-р Ирена Христова|Ki-Dent · Dr Irena Hristova"></span><span data-t="footer"></span></footer>
'''

# ---------------------------------------------------------------- C: boutique, dark
C_CSS = """<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;700&display=swap">
<style>
/* Layout: one deliberately dark, quiet look; arched photo frames; large serif statements; prices set like a menu with dotted leaders */
:root{--bg:#13201D;--surface:#1A2A26;--ink:#ECE6DA;--muted:#A3AFA6;--line:#34463F;--accent:#D4B88A;--ill:#D4B88A;--star:#D4B88A;--err:#F2A08C;
--nz-bg:#2B3D36;--nz-fg:#D4B88A;--ph1:#1A2A26;--ph2:#1E302B;
--display:"Cormorant Garamond","Iowan Old Style",Georgia,serif;--body:"Manrope",system-ui,sans-serif;--r-s:2px;color-scheme:dark}
body{background:var(--bg);color:var(--ink);font:400 1rem/1.65 var(--body)}
.w{max-width:70rem;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);font-weight:500;text-wrap:balance;margin:0}
h2{font-size:clamp(2.2rem,4.6vw,3.4rem);line-height:1.05}
h2 em,h1 em{font-style:italic;color:var(--accent)}
.lbl{font:500 .74rem var(--body);letter-spacing:.2em;text-transform:uppercase;color:var(--accent)}
.btn{display:inline-flex;font:500 .9rem var(--body);letter-spacing:.08em;text-transform:uppercase;padding:.95rem 1.6rem;border:1px solid var(--accent);background:var(--accent);color:var(--bg);text-decoration:none;cursor:pointer;border-radius:0}
.btn.ghost{background:transparent;color:var(--accent);margin-top:.8rem;padding:.7rem 1.2rem}
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.mockbar{background:var(--accent);color:var(--bg)}
.nav{display:flex;align-items:center;gap:1.6rem;padding-block:1rem;flex-wrap:wrap}
.logo{font:600 1.6rem var(--display);color:var(--ink);text-decoration:none;letter-spacing:.02em}
.nav nav{display:flex;gap:1.6rem;margin-left:auto}
.nav nav a{color:var(--muted);text-decoration:none;font-size:.82rem;letter-spacing:.14em;text-transform:uppercase}
@media(max-width:820px){.nav nav{display:none}.nav .lang{margin-left:auto}}
.lang button[aria-pressed=true]{background:var(--accent);color:var(--bg)}
.hero{display:grid;grid-template-columns:1.25fr .75fr;gap:3.5rem;align-items:center;padding-block:4.5rem}
.hero h1{font-size:clamp(2.9rem,7vw,5.6rem);line-height:.98;margin:1.2rem 0 1.4rem}
.hero p{color:var(--muted);font-size:1.08rem;max-width:30rem}
.hero .cta{display:flex;align-items:center;gap:1.4rem;flex-wrap:wrap;margin-top:2rem}
.hero .tel{font:500 1.5rem var(--display);color:var(--ink);text-decoration:none}
.arch{aspect-ratio:3/4;border-radius:999px 999px 0 0;overflow:hidden;max-width:100%}
.arch .ph{height:100%}
.facts{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.facts div{padding:1.4rem 1rem 1.4rem 0}
.facts b{display:block;font:500 2rem var(--display);color:var(--accent)}
.facts span{color:var(--muted);font-size:.9rem}
@media(max-width:820px){.hero{grid-template-columns:1fr}.arch{max-width:22rem;margin:0 auto;width:100%}}
@media(max-width:560px){.facts{grid-template-columns:1fr}.facts div{padding:1rem 0;border-bottom:1px solid var(--line)}.facts div:last-child{border:0}}
section.s{padding-block:5rem}
.about{display:grid;grid-template-columns:.7fr 1.3fr;gap:4rem;align-items:start}
.about .arch{aspect-ratio:4/5}
.about p{color:var(--muted);font-size:1.08rem;max-width:36rem}
.about p.first{font:500 1.6rem/1.35 var(--display);color:var(--ink)}
@media(max-width:820px){.about{grid-template-columns:1fr}}
.kids{border:1px solid var(--line);padding:clamp(1.4rem,4vw,3.4rem);display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center;position:relative}
.kids .icon svg{width:72px;height:72px;color:var(--ink)}
.kids p{color:var(--muted)}
.kids .lead{font:italic 500 1.7rem/1.3 var(--display);color:var(--ink);margin:1rem 0}
.kids ul{list-style:none;margin:1.4rem 0 0;padding:0}
.kids li{padding:.7rem 0;border-top:1px solid var(--line)}
.kids .ph{aspect-ratio:1/1;border-radius:50%}
@media(max-width:820px){.kids{grid-template-columns:1fr}.kids .ph{max-width:18rem;width:100%;margin:0 auto}}
.menu{columns:2;column-gap:4rem;margin-top:2.4rem}
.pgroup{break-inside:avoid;margin-bottom:2.6rem}
.pg-h{font-size:1.7rem;font-style:italic;color:var(--accent);margin-bottom:.8rem}
.mrow{display:grid;grid-template-columns:36px 1fr;gap:.9rem;padding:.7rem 0;border-top:1px solid var(--line)}
.mi svg{width:34px;height:34px;color:var(--muted)}
.mb{min-width:0}
.ml{display:flex;align-items:baseline;gap:.5rem}
.mn{font-weight:500}
.dots{flex:1;border-bottom:1px dotted var(--muted);transform:translateY(-.3rem);min-width:1rem}
.mp{font:600 1.35rem var(--display);color:var(--accent);white-space:nowrap;font-variant-numeric:tabular-nums}
.mp small{font:400 .72rem var(--body);color:var(--muted);margin-left:.3rem}
.mb p{margin:.25rem 0 0;color:var(--muted);font-size:.88rem}
.mb em{font-style:normal;color:var(--ink);opacity:.8;white-space:nowrap}
@media(max-width:820px){.menu{columns:1}}
.note{color:var(--muted);font-size:.88rem;max-width:44rem}
.steps{list-style:none;margin:2.4rem 0 0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:2rem;counter-reset:s}
.steps li{counter-increment:s;border-top:1px solid var(--accent);padding-top:1rem}
.steps li::before{content:counter(s,upper-roman);font:italic 500 1.4rem var(--display);color:var(--accent)}
.steps h3{font-size:1.45rem;margin:.3rem 0}.steps p{margin:0;color:var(--muted);font-size:.92rem}
@media(max-width:820px){.steps{grid-template-columns:1fr 1fr}}@media(max-width:480px){.steps{grid-template-columns:1fr}}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:2.4rem;margin-top:2.4rem}
.rev{margin:0;display:flex;flex-direction:column;gap:.8rem}
.rev .stars{color:var(--accent);letter-spacing:.3em;font-size:.8rem}
.rev blockquote{margin:0;font:italic 500 1.35rem/1.35 var(--display);flex:1}
.rev figcaption{font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
@media(max-width:820px){.revs{grid-template-columns:1fr}}
.fbwrap{margin-top:4rem;border:1px solid var(--line);padding:clamp(1.2rem,4vw,2.6rem);display:grid;grid-template-columns:1fr 1.3fr;gap:2.4rem}
.fbwrap h3{font-size:2rem}.fbwrap p{color:var(--muted)}
.fb input[type=text],.fb textarea{border-radius:0;background:var(--bg)}
@media(max-width:820px){.fbwrap{grid-template-columns:1fr}}
.contact{background:var(--surface);padding-block:5rem}
.cinfo{display:grid;grid-template-columns:repeat(3,1fr);gap:2.6rem;margin-top:2.4rem}
.cinfo h3{font:500 .74rem var(--body);letter-spacing:.2em;text-transform:uppercase;color:var(--accent);margin-bottom:.8rem}
.cinfo p{margin:.2rem 0}.cinfo .muted{color:var(--muted);font-size:.9rem}
.phone a{font:500 2rem var(--display);color:var(--ink);text-decoration:none}
.hours tr.today th,.hours tr.today td{color:var(--accent)}
@media(max-width:820px){.cinfo{grid-template-columns:1fr}}
footer{padding-block:2rem 3rem;color:var(--muted);font-size:.82rem;letter-spacing:.06em}
""" + FORM_CSS + "</style>\n"

C_BODY = f'''<div class="mockbar"><span data-t="mock"></span> C · Бутиков кабинет</div>
<header class="top"><div class="w nav"><a class="logo" href="#top" data-bi="Ки-Дент|Ki-Dent"></a><nav>{nav_links()}</nav>{lang_toggle()}</div></header>
<main id="top">
<div class="w hero">
  <div><div class="lbl" data-bi="Д-р Ирена Христова · София|Dr Irena Hristova · Sofia"></div>
    <h1><span data-bi="Усмивка,|A smile"></span> <em data-bi="изработена с търпение|made with patience"></em></h1>
    <p data-bi="Лекар, който изслушва, обяснява и работи прецизно. За възрастни и деца, с договор с НЗОК.|A dentist who listens, explains and works with precision. For adults and children, with an NHIF (НЗОК) contract."></p>
    <div class="cta"><a class="btn" href="#contact" data-t="book"></a><a class="tel" href="tel:{CLINIC["phone_intl"]}">{CLINIC["phone"]}</a></div></div>
  <div class="arch">{ph("photo_doctor")}</div>
</div>
<div class="w"><div class="facts">
  <div><b>★ {CLINIC["rating"]}</b><span>{CLINIC["reviews"]} <span data-t="reviews_word"></span> <span data-t="rating_label"></span></span></div>
  <div><b data-t="nzok_short"></b><span data-t="nzok"></span></div>
  <div><b data-bi="2+|2+"></b><span data-bi="години – първи детски преглед|years – first children's check-up"></span></div>
</div></div>
<section class="s" id="about"><div class="w about"><div class="arch">{ph("photo_room")}</div>
  <div><div class="lbl" data-t="about_title"></div><p class="first" data-t="about_p1"></p><p data-t="about_p2"></p></div></div></section>
<section id="kids"><div class="w"><div class="kids">
  <div><div class="icon">{ICONS["child"]}</div><h2><em data-t="kids_title"></em></h2><p class="lead" data-t="kids_lead"></p><p data-t="kids_p"></p>
    <ul><li data-t="kids_b1"></li><li data-t="kids_b2"></li><li data-t="kids_b3"></li><li data-t="kids_b4"></li></ul></div>
  {ph("photo_wall")}
</div></div></section>
<section class="s" id="prices"><div class="w">
  <div class="lbl" data-t="nav_prices"></div><h2 data-t="prices_title"></h2><p class="note" data-t="prices_lead"></p>
  <div class="menu" data-prices="menu"></div><p class="note" data-t="nzok_note"></p>
  <h2 style="margin-top:4.5rem" data-t="steps_title"></h2><ol class="steps">{steps()}</ol>
</div></section>
<section class="s" id="reviews" style="padding-top:0"><div class="w">
  <div class="lbl" data-t="nav_reviews"></div><h2 data-t="reviews_title"></h2><p class="note" data-t="reviews_note"></p>
  <div class="revs" data-reviews></div>
  <div class="fbwrap"><div><h3 data-t="fb_title"></h3><p data-t="fb_lead"></p></div>{feedback_form()}</div>
</div></section>
<section class="contact" id="contact"><div class="w"><div class="lbl" data-t="nav_contact"></div><h2 data-t="contact_title"></h2>{contact_block()}</div></section>
</main>
<footer class="w"><span data-bi="Ки-Дент · д-р Ирена Христова|Ki-Dent · Dr Irena Hristova"></span> · <span data-t="footer"></span></footer>
'''

page("kident-a.html", "Ки-Дент · Макет A", A_CSS, A_BODY, "a")
page("kident-b.html", "Ки-Дент · Макет B", B_CSS, B_BODY, "b")
page("kident-c.html", "Ки-Дент · Макет C", C_CSS, C_BODY, "c")

import build_e  # noqa: E402  (versions E, F, G)
build_e.run(globals())
import build_h  # noqa: E402  (versions H, I)
build_h.run(globals())

import build_d  # noqa: E402  (version D + site index; uses the helpers above)
build_d.run(globals())

import build_p  # noqa: E402  (second series: palettes from her photos)
build_p.run(globals())

import build_pink  # noqa: E402  (pink series on layout E)
build_pink.run(globals())
