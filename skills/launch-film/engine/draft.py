"""From a web page to a complete first brief, without a language model: photographs of the page, its texts by section,
and a film in chapters laid out from them. Every word in the draft is the page's own."""
import io, json, re
from itertools import islice
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image
from playwright.sync_api import Error as BrowserError

HERE = Path(__file__).resolve().parent

GRAB = r"""() => {
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 4 && r.height > 4 && s.visibility !== 'hidden' && +s.opacity > .2 && s.display !== 'none' };
  const tidy = s => (s || '').replace(/\s+/g, ' ').trim(), seen = new Set(), texts = [];
  /* two lines of a headline that are two sentences get a full stop: "Build in a weekend / Scale to millions" */
  const lead = e => (e.innerText || '').split(/\n+/).map(tidy).filter(Boolean).reduce((a, b) => a + (/[a-z0-9]$/i.test(a) && /^[A-Z]/.test(b) && a.split(' ').length > 2 && b.split(' ').length > 2 ? '. ' : ' ') + b, '').trim();
  for (const e of document.querySelectorAll('h1,h2,h3,h4,a,button,[role=button],label,li,p,summary,td,th,strong,code,input[placeholder]')) {
    if (!vis(e)) continue; const t = e.tagName === 'H1' ? lead(e) : tidy(e.innerText || e.placeholder); if (!t || t.length > 90) continue; const g = document.createRange(); g.selectNodeContents(e); let r = g.getBoundingClientRect(); if (/^(BUTTON|INPUT)$/.test(e.tagName) || r.width < 2 || (e.tagName === 'A' && getComputedStyle(e).backgroundColor !== 'rgba(0, 0, 0, 0)')) r = e.getBoundingClientRect(); const k = t + Math.round(r.top); if (seen.has(k)) continue; seen.add(k);
    texts.push({ t, k: e.tagName.toLowerCase(), x: Math.round(r.left + scrollX), y: Math.round(r.top + scrollY), w: Math.round(r.width), h: Math.round(r.height) }); }
  /* any colour that CSS can write (rgb, oklch, lab ...) as [r, g, b], or null if it can be seen through */
  const px = document.createElement('canvas').getContext('2d', { willReadFrequently: true }), known = {}, col = c => { if (!(c in known)) { px.clearRect(0, 0, 1, 1); px.fillStyle = '#000'; px.fillStyle = c; px.fillRect(0, 0, 1, 1); const q = [...px.getImageData(0, 0, 1, 1).data]; known[c] = q[3] > 150 ? q.slice(0, 3) : null; } return known[c]; }, score = {};
  for (const e of document.querySelectorAll('a,button,[role=button],svg path,span,mark,h1 *')) { if (!vis(e)) continue; const s = getComputedStyle(e), r = e.getBoundingClientRect(), btn = /^(A|BUTTON)$/.test(e.tagName);
    for (const [c, k] of [[s.backgroundColor, btn ? 3 : 1], [s.fill, .6], [s.color, .5]]) { const q = col(c); if (!q) continue; const mx = Math.max(...q), mn = Math.min(...q), sat = (mx - mn) / 255; if (sat < .25 || mx < 70) continue; const h = '#' + q.map(v => v.toString(16).padStart(2, '0')).join(''); score[h] = (score[h] || 0) + sat * k * Math.sqrt(Math.min(r.width * r.height, 40000)); } }
  /* what the page says, section by section */
  const root = document.querySelector('article.markdown-body') || document.querySelector('main') || document.body, off = e => e.closest('footer,nav,[role=navigation],[role=dialog],[role=tablist],[aria-hidden=true],[inert],[role=img],[class*="mock" i],[class*="preview" i],form'), sections = [], quotes = [], stats = []; let cur = { h: '', y: 0, p: [], items: [], li: [], pics: [], code: null }; sections.push(cur);
  for (const e of root.querySelectorAll('h1,h2,h3,h4,h5,p,li,blockquote,pre,tbody tr,img[alt]')) {
    if (!vis(e) || off(e)) continue; const n = e.tagName, t = n === 'IMG' ? tidy(e.alt) : n === 'PRE' ? e.innerText.trim() : tidy(e.innerText); if (!t || t.length > 900) continue; const y = Math.round(e.getBoundingClientRect().top + scrollY);
    if (n === 'H1' || n === 'H2') { cur = { h: t, y, p: [], items: [], li: [], pics: [], code: null }; sections.push(cur); }
    else if (/^H[345]$/.test(n)) { if (!cur.items.some(q => q.t === t)) cur.items.push({ t, d: '' }); }
    else if (n === 'BLOCKQUOTE') {                                         // a name counts only if it belongs to this quote alone
      const lines = q => (q.innerText || '').split(/\n+/).map(tidy).filter(Boolean), tag = 'cite,footer,figcaption'; let c = e.querySelector(tag), p = e, L = lines(e), by = [];
      for (let i = 0; i < 2 && !c; i++) { p = p.parentElement; if (!p || p.querySelectorAll('blockquote').length > 1) break; c = p.querySelector(tag); }
      if (c) { by = lines(c); if (e.contains(c)) L = L.filter(x => !by.includes(x)); } else while (L.length > 1 && L.at(-1).split(' ').length < 9 && !/[.!?”"…]$/.test(L.at(-1))) by.unshift(L.pop());
      quotes.push({ t: L.join(' '), by: by.join(', ') }); }
    else if (n === 'PRE') cur.code ||= t.split('\n').slice(0, 8);
    else if (n === 'TR') { const q = [...e.querySelectorAll('td')].map(x => tidy(x.innerText)); if (q.length > 1 && q[0].length < 36 && !q[0].includes(',') && q[1].split(' ').length > 3) cur.items.push({ t: q[0], d: q[1] }); }
    else if (n === 'LI') { if (t.length < 80 && !e.querySelector('li,h2,h3,h4')) cur.li.push(t); }
    else if (n === 'IMG') { if (t.length < 24) cur.pics.push(t); }
    else if (n === 'P' && !e.closest('blockquote,li')) { const it = cur.items[cur.items.length - 1]; if (it && !it.d) it.d = t; else cur.p.push(t); } }
  for (const e of root.querySelectorAll('p,span,div,strong,h2,h3,dt,dd')) { if (e.children.length > 2 || !vis(e) || off(e)) continue; const t = tidy(e.innerText); if (!/^[<~]?[$€£₹]?\d[\d,.]*\s?(%|\+|x|×|k|K|M|B|ms|s)?\+?$/.test(t) || parseFloat(getComputedStyle(e).fontSize) < 28) continue; let p = e, l = ''; for (let i = 0; i < 3 && !l; i++) { p = p.parentElement; if (!p) break; l = tidy(p.innerText).replace(t, '').trim(); } if (l && l.length < 70 && !/\d/.test(l) && !stats.some(q => q.v === t)) stats.push({ v: t, l }); }
  const meta = n => document.querySelector(`meta[property="${n}"],meta[name="${n}"]`)?.content?.trim() || '', best = Object.entries(score).sort((a, b) => b[1] - a[1])[0];
  /* a heading whose letters are a gradient: its first and last colour */
  const hexOf = c => { const v = col(c); return v && Math.max(...v) - Math.min(...v) > 60 ? '#' + v.map(x => x.toString(16).padStart(2, '0')).join('') : null; };
  const grad = [...document.querySelectorAll('h1,h1 *,h2,h2 *')].filter(vis).map(e => getComputedStyle(e)).filter(s => (s.webkitBackgroundClip || s.backgroundClip) === 'text' && s.backgroundImage.includes('gradient(')).map(s => (s.backgroundImage.match(/(?:rgba?|hsla?|oklch|oklab|lch|lab|color)\([^()]*\)|#[0-9a-f]{3,8}\b/gi) || []).map(hexOf).filter(Boolean)).find(q => q.length > 1 && q[0] !== q.at(-1));
  const ic = [...document.querySelectorAll('link[rel~="icon"],link[rel="apple-touch-icon"]')].map(l => ({ href: l.href, s: /svg/.test(l.type + l.href) ? 900 : l.rel.includes('apple') ? 500 : parseInt(l.sizes?.value) || 16 })).sort((a, b) => b.s - a.s)[0];
  return { title: document.title, site: meta('og:site_name'), about: meta('description') || meta('og:description'), theme: meta('theme-color'), accent: best && best[0], grad: grad && [grad[0], grad.at(-1)], icon: ic && ic.href, dark: (c => c && c[0] + c[1] + c[2] < 200)(col(getComputedStyle(document.body).backgroundColor)), texts, height: document.documentElement.scrollHeight, sections, quotes, stats, links: [...document.links].filter(a => a.host === location.host && a.pathname.length > 1).map(a => ({ t: tidy(a.innerText), u: a.href.split('#')[0], nav: !!a.closest('header,nav') })).filter(a => a.t && a.t.length < 40) };
}"""
TIDY = r"""() => { for (const e of document.querySelectorAll('body *')) { const s = getComputedStyle(e); if ((s.position === 'fixed' || s.position === 'sticky') && /cookie|consent|gdpr|we value your privacy/i.test(e.innerText || '') && (e.innerText || '').length < 1500) e.style.setProperty('display', 'none', 'important'); }
  for (const e of document.querySelectorAll('iframe[title*="chat" i],iframe[id*="intercom" i],#intercom-container,.intercom-lightweight-app')) e.remove(); }"""


MORE = re.compile(r"feature|product|how.?it.?works|platform|overview|tour|solution|use.?cases?|why|templates?|integrations?|showcase|gallery|examples?|customers?|components?", re.I)

LESS = re.compile(r"pric|log.?in|sign|contact|blog|news|legal|privacy|terms|career|jobs|about|change.?log|release|status|sponsor|download|account|cart|search|press|\.(pdf|zip|xml|json)$", re.I)

STORY = re.compile(r"(customers?|stories|case-?stud(y|ies)|success)/[\w-]", re.I)      # the page of one customer


def capture(launch, pw, d, url):
    """home (first screen), page (the long page), phone, and the first screen of up to three product pages, each with the place of every text on it"""
    o = d / "site"; o.mkdir(exist_ok=True); shots = {}; b = launch(pw, ["--hide-scrollbars"])
    for name, vw, vh, k, mob in (("home", 1440, 900, 2, False), ("phone", 390, 844, 3, True)):
        c = b.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=k, is_mobile=mob, reduced_motion="reduce"); p = c.new_page()
        try: r = p.goto(url, wait_until="load", timeout=45000)
        except BrowserError as e: raise SystemExit(f"launch.py: cannot open {url}: {str(e).splitlines()[0]}")
        if r and r.status >= 400: raise SystemExit(f"launch.py: {url} answers with the error {r.status}")
        try: p.wait_for_load_state("networkidle", timeout=6000)
        except BrowserError: pass
        hh = min(p.evaluate("document.documentElement.scrollHeight"), 6400 if not mob else 3400)
        for y in range(0, hh, vh // 2): p.evaluate(f"scrollTo(0,{y})"); p.wait_for_timeout(110)
        p.evaluate("scrollTo(0,0)"); p.wait_for_timeout(500); p.evaluate(TIDY); info = p.evaluate(GRAB); p.screenshot(path=o / f"{name}.jpg", type="jpeg", quality=93); host = urlparse(url).netloc.removeprefix("www.")
        shots[name] = {"file": f"{name}.jpg", "w": vw, "h": vh, "url": host, "texts": [q for q in info["texts"] if q["y"] + q["h"] < vh]}
        if not mob:
            S = info; seen = set()
            for good, l in [*[(1, l) for l in info["links"] if MORE.search(urlparse(l["u"]).path) and not STORY.search(l["u"])], *[(0, l) for l in info["links"] if l["nav"] and not LESS.search(l["u"] + " " + l["t"]) and not STORY.search(l["u"])], *[(1, l) for l in info["links"] if STORY.search(l["u"])][:1]] if "github.com" not in host else []:
                slug = re.sub(r"[^a-z0-9]+", "-", urlparse(l["u"]).path.lower()).strip("-")[-24:].strip("-")
                if len(seen) == 3 or not slug or slug in seen or slug in ("home", "page", "phone") or l["u"].rstrip("/") == url.rstrip("/") or urlparse(l["u"]).path.count("/") > 3: continue
                q = c.new_page()
                try:
                    q.goto(l["u"], wait_until="load", timeout=20000); q.wait_for_timeout(1500); q.evaluate(TIDY); m = q.evaluate(GRAB)
                    if len(m["texts"]) < 8: continue
                    q.screenshot(path=o / f"{slug}.jpg", type="jpeg", quality=93); shots[slug] = {"file": f"{slug}.jpg", "w": vw, "h": vh, "url": host, "texts": [x for x in m["texts"] if x["y"] + x["h"] < vh]}; seen.add(slug)
                    if good: S["sections"] += [{**x, "shot": slug} for x in m["sections"] if x["h"] and not STORY.search(l["u"])]; S["stats"] += m["stats"]; S["quotes"] += m["quotes"]           # other pages of the menu give only a picture
                except BrowserError: pass
                finally: q.close()
            if hh > vh * 1.2: p.screenshot(path=o / "page.jpg", type="jpeg", quality=90, clip={"x": 0, "y": 0, "width": vw, "height": hh}, full_page=True); shots["page"] = {"file": "page.jpg", "w": vw, "h": hh, "url": host, "texts": [q for q in info["texts"] if q["y"] + q["h"] < hh]}
            if info["icon"]:
                try:
                    r = p.request.get(info["icon"], timeout=15000); ext = {"image/svg+xml": "svg", "image/png": "png", "image/webp": "webp", "image/jpeg": "jpg"}.get(r.headers.get("content-type", "").split(";")[0])
                    if r.ok and ext and len(r.body()) > 100: (o / f"logo.{ext}").write_bytes(r.body()); S["logo"] = f"logo.{ext}" if ext == "svg" or Image.open(io.BytesIO(r.body())).width >= 96 else None
                except (BrowserError, OSError): pass
        c.close()
    b.close(); S["shots"] = shots; (o / "site.json").write_text(json.dumps(S, ensure_ascii=False)); return S


# ---------- the film from the page ----------
ICONOF = [(r"secur|privac|safe|protect|complian", "shield-check"), (r"fast|speed|instant|quick|perform|latenc", "zap"), (r"team|collab|togeth|people|customer", "users"), (r"\bai\b|smart|magic|agent|assistant", "sparkles"), (r"integrat|connect|\bapi|plug|webhook", "plug"), (r"analy|insight|report|metric|chart|track", "chart-line"), (r"code|develop|\bcli\b|sdk|open.?source|terminal|install", "terminal"),
          (r"video|film|record|animat", "clapperboard"), (r"doc|write|text|content|markdown|note", "file-text"), (r"search|find|discover", "search"), (r"pay|price|money|cost|billing|invoice", "wallet"), (r"deploy|launch|ship|release", "rocket"), (r"automat|workflow|pipeline", "workflow"), (r"design|theme|custom|style|brand|colou?r", "palette"), (r"data|storage|sync|backup", "database"),
          (r"time|schedul|calendar|plan", "calendar"), (r"message|chat|support|mail|notif", "message-circle"), (r"global|world|language|region|edge", "globe"), (r"test|check|verif|quality|debug", "circle-check"), (r"mobile|phone|device|app\b", "smartphone"), (r"image|photo|screens?hot|picture", "image"), (r"sound|audio|music|voice", "audio-lines"), (r"learn|guide|tutorial|course", "graduation-cap"), (r"share|publish|invite", "share-2")]
TAGS = json.loads((HERE / "icon-tags.json").read_text())
PLAIN = ["layers", "box", "compass", "target", "star", "puzzle", "gem", "blocks"]
CMD = r"\s*\$?\s*(npm|npx|pnpm|yarn|bunx?|pip3?|pipx|uvx?|brew|curl|docker|git clone|cargo|go|claude|apt|\./)\b"
DULL = re.compile(r"^(licen[sc]|contribut|table of|contents|change ?log|(the )?latest\b|credits?$|acknowledg|sponsor|faq|frequently|footer|newsletter|subscribe|(from )?(the|our) blog|blog|latest|related|resources|legal|cookie|sign|log ?in|contact|career|pricing|plans|to.?do|roadmap|star history|disclaimer|authors?|community|navigation|requirements|prerequisites|limits?$|limitations|known issues|change things|development$|building|troubleshoot|testing$|loved by|trusted by|testimonial|what .* say|join (the|our|us)|release|security policy|support$|citation|links|documentation$|docs$|on this page|(any |more |common |got )?questions?\b|try another|already\b|still have|ready to\b|get started\W*(for )?(free|today|now)?$|how do i\b|you may also|more from|keep reading|what.s new$|all (posts|articles|features)$)|[$€£₹]\s?\d|/ ?mo\b|per month", re.I)
# buttons and widgets that say nothing about the product
NOISE = re.compile(r"^(continue with|open (in|with)\b|sign (up|in)\b|log ?in|copy (as|link|page|code|to)\b|share (on|via|this)\b|ask (chatgpt|claude|ai)\b|follow (us|on)\b|edit (this|on)\b|skip to|back to|(view|see|show) (on|in|all|more)\b|case stud(y|ies)$|(filter|sort|search) (by|the)\b|(load|show) more|(book|request|get) a demo|talk to (sales|us)|get in touch|cookie|accept|reject)|\b\d{1,2}:\d{2}\b|^already\b|^(mon|tue|wed|thu|fri|sat|sun)(day|sday|nesday|rsday|urday)?\b[ ,]*\d", re.I)
SECS = {"feature": 3.7, "say": 2.4, "beat": 2.5, "chapter": 2.7, "screen": 3.4, "cards": 3.9, "list": 4.2, "flow": 6.0, "layers": 5.0, "hub": 3.8, "quote": 4.4, "code": 3.4, "count": 2.8, "wall": 3.0, "recap": 3.9, "logo": 5.1}      # measured on finished films
size = lambda s: len(s.split())
clean = lambda s: re.sub(r"\s+", " ", re.sub(r"[*_~=\[\]{}`#\u200b\ufe0f\u2190-\u21ff\u2600-\u27bf\U0001F000-\U0001FAFF]", "", re.sub("(?<=\\w )[\u2764\u2665\U0001F49A-\U0001F49C]\ufe0f?(?= \\w)", "love", s or ""))).strip(" :–—-·•|/")
sentences = lambda s: re.split(r"(?<=[.!?])\s+(?=[A-Z0-9“\"])", clean(s))
first = lambda s: sentences(s)[0].strip('"“”')


def shorter(s, most=13):
    """a long sentence cut where a thought ends; never after "a" and one word ("Zed is a high-performance")"""
    cuts = [s[:m.start()] for m in re.finditer(r"[:;,]\s|\s[–—-]\s|\s(?=(?:from|that|which|while|where|for|with|without|so)\b)", s)]
    return max((c for c in cuts if 2 < size(c) <= most and not re.search(r"\b(an?|the|your|and|or|of|to|in)(\s+\w+ly)?(\s+[\w-]+)?$", c)), key=lambda c: size(c) - 3 * c.count(","), default="")


LITTLE = set("a an the in on at of to for from with by as and or but so than then up out off down over away back it its is are be was were am do does did can will this that these those here there too not no all any each every you your yours we our ours us i me my mine they them their he she his her".split())
def mark(s):
    """the last word with a meaning carries the accent: "nothing to *fill* in\""""
    w = s.split(); k = next((i for i in range(len(w) - 1, -1, -1) if w[i].lower().strip(".!?,;:…'’") not in LITTLE), len(w) - 1); m = re.fullmatch(r"(.*?)([.!?,;:…]*)", w[k]); return " ".join(w[:k] + [f"*{m[1]}*{m[2]}"] + w[k + 1:]) if m[1] else s


def icon_of(t, used):
    k = next((i for r, i in ICONOF if i not in used and re.search(r, t, re.I)), None)
    if not k:                                                                     # no rule: the icon whose name or tags share a word with the title
        w = {x[:-1] if x.endswith("s") else x for x in re.findall(r"[a-z]{4,}", t.lower())}; q = max(((2 * len(w & set(i.split("-"))) + len(w & set(g)) - .1 * i.count("-"), i) for i, g in TAGS.items() if i not in used), default=(0, ""))
        k = q[1] if q[0] >= .9 else next((i for i in PLAIN if i not in used), PLAIN[len(used) % len(PLAIN)])
    used.add(k); return k


LINK = re.compile(r"(see|read|view|learn|explore|browse|watch|check)\b.{0,24}\b(all|more|docs?|documentation|how|why|our|examples?|full|installation|guides?)\b", re.I)      # "See all 217" is a link, not a claim
ROLE = re.compile(r"\b(CEO|CTO|CPO|COO|CFO|VP|(co-?)?founder|president|head of|director|manager|lead|engineer|designer|developer)( at| of|,|$)", re.I)      # the line under a testimonial, not a claim
STAT = re.compile(r"[<~]?[$€£₹]?\d[\d,.]*\s?(%|\+|x|×|k|K|m|M|B|ms|s)?\+?")


UNIT = {"%": "percent", "x": "times", "×": "times", "k": "thousand", "m": "million", "b": "billion", "ms": "milliseconds", "s": "seconds"}; COIN = {"$": "dollars", "€": "euros", "£": "pounds", "₹": "rupees"}


def number(v):
    """"80k+" -> "more than 80 thousand": a number as a person says it"""
    m = re.fullmatch(r"([<~]?)([$€£₹]?)(\d[\d,.]*)\s?(%|x|×|k|m|b|ms|s)?(\+?)", v.strip(), re.I)
    return v if not m else " ".join(q for q in ({"<": "less than", "~": "about"}.get(m[1]) or ("more than" if m[5] else ""), m[3], UNIT.get((m[4] or "").lower()), COIN.get(m[2])) if q)


def spoken(q, name, about, told):
    """what a voice says in this scene: the page's own words, each thing one time; None: only music"""
    k = next(iter(q)); tidy = lambda s: re.sub(r"\s*&\s*", " and ", re.sub(r"\b[\w-]+:(?=\S)", "", clean(s))); end = lambda s: s if s[-1:] in ".!?" else s + "."; of = lambda x: tidy(x["title"] if isinstance(x, dict) else x)
    def new(s):
        """not said yet, also not as the first half of a longer sentence"""
        h = re.sub(r"[\W_]+", "", s.lower()); old = any(h == o or min(len(h), len(o)) > 18 and (h.startswith(o) or o.startswith(h)) for o in told); told.add(h); return h and not old
    if k == "chapter": t = ["Meet " + end(name) if q[k] == name else end(tidy(q[k])), end(tidy(q.get("sub") or "."))]
    elif k == "screen": t = [end(tidy(q["say"] if "say" in q else about if not q.get("zoom") and size(about) <= 26 else "."))]
    elif k in ("say", "feature"): t = [end(tidy(q[k])), end(tidy(q.get("sub") or q.get("text") or "."))]
    elif k in ("cards", "flow", "layers", "hub", "list", "beat"): x = [of(i).rstrip(".") for i in q[k]]; return ", ".join("^" + ("and " if i == len(x) - 1 else "") + w for i, w in enumerate(x)) + "."
    elif k == "quote": t = [end(tidy(q[k]))]
    elif k == "count": t = [end(number(q[k]) + " " + tidy(q["label"]))]
    elif k == "logo": return " ".join([end(name), end(tidy(q[k])), *([end(tidy(q["cta"]))] if "cta" in q else [])])
    else: return None
    return " ".join(x for x in t if len(x) > 1 and (x.startswith("Meet ") or new(x))) or None


COMMON = set("the and of to for with your you is that from it".split())
def english(S):
    """the built-in voices read only English. There, one word in six is one of these small words; in other languages almost none is"""
    t = " ".join([S["about"], *(x for s in S["sections"] for x in (s["h"], *s["p"], *(q["t"] + " " + q["d"] for q in s["items"])))]).lower(); w = re.findall(r"[^\W\d_]+", t); return len(re.findall("[a-z]", t)) > .8 * sum(map(len, w)) and sum(x in COMMON for x in w) > .05 * len(w)


def draft(S, url, look, secs, voice=None):
    """a brief of about `secs` seconds: hook, the product, one chapter for each good section, everything again, the end card"""
    pick = lambda k, lo, hi: [q["t"] for q in S["texts"] if q["k"] in k and lo <= size(q["t"]) <= hi]; host = urlparse(url).netloc.removeprefix("www."); about = clean(S["about"]); repo = re.match(r"https?://github\.com/([\w.-]+)/([\w.-]+)/?$", url); key = lambda x: re.sub(r"[\W_]+", "", x.lower())
    names = [x for x in [clean(S["site"]), *map(clean, re.split(r"\s[|\-–—·:]\s|: ", S["title"]))] if x and len(x) <= 24]; name = next((x for x in names if key(x) == key(host.split(".")[0])), None) or (names or [host.split(".")[0].title()])[0]
    cta = next((x for x in pick(("a", "button"), 1, 4) if re.search(r"\b(start|try|get|sign up|download|install|book|join|buy|demo)\b", x, re.I) and " with " not in x), None); logo = S.get("logo")
    if repo: name, host, cta, logo = repo[2], f"github.com/{repo[1]}/{repo[2]}", "Get it on GitHub", None; about = re.sub(r"\s+-\s+[\w.-]+/[\w.-]+$", "", about)
    h1 = clean((pick(("h1",), 2, 14) or [""])[0]); h1 = "" if key(h1) == key(name) else h1; whole = first(about); whole = whole if 2 < size(whole) <= 13 else ""; line = whole or shorter(first(about))
    good = lambda x, lo, hi: x if lo <= size(x) <= hi and not DULL.search(x) and not NOISE.search(x) else ""; claim = next((q for s in S["sections"] if not s.get("shot") and (q := good(clean(s["h"]), 4, 12))), ""); tag = next((q for x in re.split(r"\s[|\-–—·]\s|: ", S["title"]) if key(x) != key(name) and (q := good(clean(x), 3, 9))), "") if not repo else ""
    hook = good(h1, 2, 12) or whole or claim or line or tag or name; hook = hook if re.search(r"[.!?…]$", hook) else hook + "."
    page = S["shots"].get("page") or S["shots"]["home"]; at = "page" if "page" in S["shots"] else "home"; used, said, parts, stats, cmds, mine, intro, shown = set(), {key(hook), key(name), key(line)}, [], [], [], {}, [], set()
    def fresh(s, lo, hi):
        """a sentence that fits on the screen and was not used yet"""
        s = first(s)
        if not lo <= size(s) <= hi or key(s) in said or re.search(r"https?:|@|[\"“”]|\bclick here|lorem|\.\w+/", s) or size(s) < 9 and ROLE.search(s) or LINK.match(s) or NOISE.search(s) or s[:1].islower(): return None
        said.add(key(s)); return s
    lines = lambda ps, n: list(islice((q for p in ps for x in sentences(p) if (q := fresh(x, 3, 12)) and not re.search(r"[~/$:]", q) and q[-1] in ".!?"), n))      # plain claims out of the running text
    def stat(v, l): size(l) < 2 or v[0] in COIN and re.search(r"\b(month|mo|year|yr|user|seat|member)s?\b", l, re.I) or v in [x for x, _ in stats] or stats.append((v, l))
    for q in S["stats"]: stat(q["v"], clean(q["l"]))
    for s in S["sections"]:
        h = clean(s["h"]); its = list({clean(q["t"]): first(q["d"]) for q in s["items"] if 1 <= size(clean(q["t"])) <= 6 and not DULL.match(clean(q["t"])) and not NOISE.search(clean(q["t"])) and clean(q["t"])[-1:] != "?" and key(q["t"]) not in shown}.items()); li = [x for x in dict.fromkeys(map(clean, s["li"])) if 1 <= size(x) <= 8 and len(x) <= 46 and not NOISE.search(x) and key(x) not in shown]; ps = s["p"]; know = key(h) in said
        if s.get("code"): cmds.append(s["code"])
        if STAT.fullmatch(h): ps and stat(h, first(ps[0])); continue
        if len(key(h)) < 3 or DULL.search(h) or NOISE.search(h) or LINK.match(h): continue
        if know and not its and len(li) < 3: intro += lines(ps, 2 - len(intro)); continue
        its += [(m[1], first(m[2])) for p in s["p"] if (m := re.match(r"([A-Z][^.!?:]{2,30})\. ([A-Z].{12,})", clean(p))) and size(m[1]) <= 4 and m[1] not in dict(its)]       # "Autopilot. Ready-made workflows for ..." is a part too
        said |= {key(h), *(key(b) for _, b in its)}; sub = next((q for p in ps if (q := fresh(p, 3, 13))), None); shot = s.get("shot") or (at if any(clean(q["t"]) == h for q in page["texts"]) else None); body = None
        cards = lambda n: [{"icon": mine.setdefault(a, None) or mine.update({a: icon_of(a + " " + b, used)}) or mine[a], "title": a, **({"text": b} if 3 <= size(b) <= 12 else {})} for a, b in its[:n]]; tags = lambda q: [f"{icon_of(x, used)}:{x}" for x in q]
        if 3 <= len(its) <= 7 and max(size(a) for a, _ in its) < 5 and re.search(r"how (it|to|we|does)|steps?\b|get(ting)? started|workflow|process|\bfrom\b.*\bto\b", h, re.I): body = {"flow": tags([a for a, _ in its[:6]])}
        elif 3 <= len(its) <= 5 and re.search(r"stack|architect|under the hood|built on|layers|inside", h, re.I): body = {"layers": cards(5)}
        elif re.search(r"integrat|works with|connect|compatib|supported|favou?rite", h, re.I) and len(q := list(dict.fromkeys([a for a, _ in its] + [x for x in li + [re.sub(r"\s*\b(logo|icon)\b", "", p, flags=re.I).strip() for p in s["pics"]] if 1 <= size(x) <= 2]))) >= 4: body = {"hub": q[:7]}
        elif len(its) >= 2: body = {"cards": cards(6 if len(its) in (5, 6) else 4)}
        elif len(li) >= 3: body = {"list": tags(li[:5])}
        elif s.get("code") and re.match(CMD, s["code"][0]) and not any("code" in (q["body"] or {}) for q in parts): body = {"code": cmds.pop()}
        if body: shown |= {key(a) for a, _ in its} | {key(x) for x in li}                 # the same list stands on many pages: show it one time
        if body or not know: parts.append({"h": h.rstrip("."), "know": know, "its": its, "sub": sub, "body": body, "shot": shot, "more": lines(ps, 4), "w": (3 if body else 0) + (1 if shot else 0) + (.5 if sub else 0) - (1 if s.get("shot") and not body else 0)})
    keep = sorted(sorted(range(len(parts)), key=lambda i: (-parts[i]["w"], i))[:9]); parts = [parts[i] for i in keep]
    short = next((q for s in S["sections"] if not s.get("shot") and len(q := list(dict.fromkeys(a.rstrip(".") for x in s["items"] if size(a := clean(x["t"])) <= 2 and len(a) <= 14 and not DULL.match(a)))) >= 3), [])
    end = [(1, {"recap": True, "say": f"*{name}*"}), (1, {"logo": (line if size(line) <= 9 else "") or tag or first(hook), **({"cta": cta} if cta else {})})]; click = cta and not repo and any(q["t"] == cta and q["y"] < 800 for q in S["texts"])
    L = [(1, {"say": mark(hook)}), *([(3, {"beat": [x + "." for x in short[:4]]})] if len(short) >= 3 else []), (1, {"chapter": name, **({"sub": line} if line and key(line) != key(hook) else {})}), (1, {"screen": "home", **({"click": cta} if click else {"style": "laptop"})}), *[(4, {"say": mark(q)}) for q in intro]]
    quote = next((q for q in S["quotes"] if q["by"] and 5 <= size(q["t"]) <= 28), None); since, screens = 2, 1; phone = {"screen": "phone"}
    for i, p in enumerate(parts):
        cap = p["h"] if size(p["h"]) <= 7 else None
        if not p["know"] and (p["body"] or since >= 3) and size(p["h"]) <= 6 and len(p["h"]) <= 36: L.append((1, {"chapter": p["h"], **({"sub": p["sub"]} if p["sub"] else {})})); since = 0; title = 1
        else: title = 0; cap = None if p["know"] else cap
        if p["body"]: L.append((1, p["body"] if title or not cap else {**p["body"], "say": mark(cap)})); since += 1; screens = 0
        parts_ = [(4 if j < 2 else 5, {"feature": f"{mine.get(a) or icon_of(a + ' ' + b, used)}:{a}", "text": b}) for j, (a, b) in enumerate([q for q in p["its"] if 3 <= size(q[1]) <= 16][:6])]; more = [(5 if j else 3, {"say": mark(q)}) for j, q in enumerate(p["more"])]      # one part at a time, as long as there is time to fill
        L += parts_[:2]
        if p["shot"] and screens < 2 and (not p["body"] or p["shot"] != at or i % 2 or len(parts_) > 2): L.append((3 if p["body"] else 2, {"screen": p["shot"], **({"zoom": p["h"]} if p["shot"] == at else {}), **({"say": mark(cap)} if cap and not title and not p["body"] else {})})); since += 1; screens += 1
        elif not p["body"] and not title: L.append((2, {"say": mark(p["h"]), **({"sub": p["sub"]} if p["sub"] else {})})); since += 1; screens = 0
        L += more[:1] + parts_[2:4] + more[1:2] + parts_[4:]
        if more or parts_: since += 1; screens = 0
        if i == 0: L.append((2, phone)); screens += 1
        if i == 1 and quote: L.append((2, {"quote": clean(quote["t"]).strip('"“”'), "by": clean(re.split(r",| at | from |\n", quote["by"])[0]), **({"role": clean(quote["by"].split(",", 1)[1])} if "," in quote["by"] else {})})); screens = 0
        if i == min(2, len(parts) - 1) and not any("code" in q for _, q in L) and not any("code" in (q["body"] or {}) for q in parts) and (cmd := next((c for c in cmds if re.match(CMD, c[0])), None)): L.append((2, {"code": cmd})); screens = 0
        if i in (1, 3, 5) and i // 2 < len(stats) and 1 <= size(stats[i // 2][1]) <= 9: L.append((2, {"count": stats[i // 2][0], "label": stats[i // 2][1]})); since += 1; screens = 0
    if not parts: L.append((2, phone))
    if at == "page": L.append((1 if len(parts) < 3 else 4, {"screen": "page", "scroll": True}))
    heads = [p["h"] for p in parts if size(p["h"]) <= 4][:6]
    if len(heads) >= 3: L.append((2, {"wall": [*S["shots"], *heads]}))
    L += end; told = set()
    voice = voice if english(S) else None
    if voice: [q.update({"vo": v}) for _, q in L if (v := spoken(q, name, first(about), told))]
    long = lambda: sum(max(SECS[next(k for k in SECS if k in q)], size(q.get("vo", "")) / 2.9 + .7) for _, q in L)
    for low in (5, 4, 3, 2, 1):                                                       # too long: the least important scenes go first, from the back
        for i in range(len(L) - len(end) - 1, 3, -1):
            if long() <= secs * 1.06: break
            if L[i][0] == low: L.pop(i)
    sc = [q for i, (_, q) in enumerate(L) if not ("chapter" in q and i + 1 < len(L) and any(k in L[i + 1][1] for k in ("chapter", "recap")))]
    for q in sc:
        if "code" in q: q["code"] = ["$ " + re.sub(r"^\s*\$\s*", "", l) for l in q["code"] if l.strip() and len(l) < 64 and not l.strip().startswith("#")][:4]
    return {"name": name, "url": host, "accent": S.get("grad") or S["accent"] or (S["theme"] if re.fullmatch(r"#[0-9a-fA-F]{6}", S["theme"]) else "#4F5BE8"), "look": "night" if S["dark"] and look != "night" and sum(map(ord, name)) % 2 else look, **({"logo": "site/" + logo} if logo else {}), **({"voice": voice} if voice else {}), "scenes": [q for q in sc if q.get("code") != []]}, long()
