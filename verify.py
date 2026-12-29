# -*- coding: utf-8 -*-
# softspot studio — 로컬 검증 (정적 서버 + Playwright Chromium)
# 실행:
#   export LD_LIBRARY_PATH=/workspace/.libs/usr/lib/x86_64-linux-gnu:/workspace/.libs/nspr/usr/lib/x86_64-linux-gnu:/workspace/.libs/nss/usr/lib/x86_64-linux-gnu:/workspace/.libs/deps/usr/lib/x86_64-linux-gnu:/workspace/.libs/deps/lib/x86_64-linux-gnu
#   python3 work/softspot-store/verify.py
import json, os, re, subprocess, sys, time
from urllib.parse import unquote
from playwright.sync_api import sync_playwright

APP = "/workspace/work/softspot-store"
PORT = 8798
BASE = f"http://127.0.0.1:{PORT}/"
EMAIL = "kaylakang2323@gmail.com"
DL = "/workspace/downloads"
SHOTS = {
    "desktop_hero": os.path.join(DL, "softspot_store_desktop_hero_1229.png"),
    "desktop_catalog": os.path.join(DL, "softspot_store_desktop_catalog_1229.png"),
    "mobile": os.path.join(DL, "softspot_store_mobile_1229.png"),
}
RESULT_JSON = "/workspace/tmp/softspot_work/verify_results.json"

report = {"checks": [], "fail": 0}


def check(name, ok, detail=""):
    report["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)[:500]})
    if not ok:
        report["fail"] += 1
    print(("PASS " if ok else "FAIL ") + name + (" — " + str(detail)[:240] if detail != "" else ""))


def scroll_to(pg, selector, offset=74):
    pg.evaluate(
        "({sel, off}) => { const el = document.querySelector(sel); window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - off); }",
        {"sel": selector, "off": offset},
    )
    pg.wait_for_timeout(250)


# ---------------------------------------------------------------- static source
src_html = open(os.path.join(APP, "index.html"), encoding="utf-8").read()
src_css = open(os.path.join(APP, "styles.css"), encoding="utf-8").read()
src_js = open(os.path.join(APP, "app.js"), encoding="utf-8").read()
src_cat = open(os.path.join(APP, "catalog.js"), encoding="utf-8").read()
src_all = src_html + src_css + src_js + src_cat
src_text = src_html + src_js + src_cat  # things that reach the user's eye

check("source: title carries 'softspot studio'", "<title>softspot studio — Comfort for Every Sense.</title>" in src_html)
check("source: header/footer wordmark is 'softspot studio' (wm-a + wm-b)",
      src_html.count('class="wm-a">softspot</span> <span class="wm-b">studio</span>') >= 2)
check("source: zero cc1825.github.io links anywhere", "cc1825.github.io" not in src_all)
check("source: only external link is the live Mommy English shop",
      sorted(set(re.findall(r"https?://[^'\"\s)]+", src_all))) == ["https://little-steps-english-kit.vercel.app/?lang=ko"],
      sorted(set(re.findall(r"https?://[^'\"\s)]+", src_all))))
for word in ["무자극", "힐링", "Structure Lens", "브런치"]:
    check(f"source: tone guard — no '{word}'", word not in src_text)
check("source: brand essence present", "Comfort for Every Sense" in src_html and "Quietly Cool, Beautifully Odd" in src_html)
check("source: palette tokens exactly Warm Ivory / Charcoal / Stone / Dusty Lilac",
      all(x in src_css for x in ["#FAF7F2", "#F3EEE6", "#23211F", "#7C766E", "#E7E1D8", "#A894B5", "#8F799E"]))
check("source: no external font/CDN/script URLs (self-hosted only)",
      not re.search(r"@import|fonts\.googleapis|cdn\.|unpkg|jsdelivr", src_all))
check("source: no localStorage of any secret; only language preference key",
      "localStorage.setItem(STORE_KEY" in src_js and "softspot.lang" in src_js)

# assets referenced in markup / catalog exist on disk
refs = set(re.findall(r'(?:src|href)="(assets/[^"]+)"', src_html))
refs |= set(re.findall(r'"(assets/shots/[^"]+)"', src_cat))
missing = [r for r in sorted(refs) if not os.path.isfile(os.path.join(APP, r))]
check(f"source: all {len(refs)} referenced local assets exist", len(missing) == 0, missing)

# ---------------------------------------------------------------- catalog facts (loaded from the page in Playwright below)
items = []
by_id = {}


def catalog_checks(cat):
    global items, by_id
    items = cat["items"]
    by_id = {it["id"]: it for it in items}
    check("catalog: 16 items", len(items) == 16, len(items))
    cats = {}
    for it in items:
        cats[it["cat"]] = cats.get(it["cat"], 0) + 1
    check("catalog: shelves 7 kids / 5 living / 4 play", cats == {"kids": 7, "living": 5, "play": 4}, cats)
    st = {}
    for it in items:
        st[it["status"]] = st.get(it["status"], 0) + 1
    check("catalog: statuses 1 live / 5 review / 10 soon", st == {"live": 1, "review": 5, "soon": 10}, st)
    bad_copy = []
    for it in items:
        for L in ("ko", "en"):
            d = it[L]
            if not (d.get("name") and d.get("sub") and d.get("blurb") and len(d.get("comfort", "")) > 20 and len(d.get("desc", "")) > 40 and len(d.get("includes", [])) >= 4):
                bad_copy.append((it["id"], L))
        if len(it["shots"]) < 1 or it["shots"][0] != it["shot"]:
            bad_copy.append((it["id"], "shots"))
    check("catalog: every item has full ko/en copy + 4+ includes + shots", not bad_copy, bad_copy)

    # Kmong facts submitted 2026-12-29 + the live kit (#943630)
    expected_tiers = {
        "voyage": ("#1015056", ["29,000원", "59,000원", "99,000원"]),
        "museum": ("#1015209", ["39,000원", "89,000원", "179,000원"]),
        "history": ("#1015318", ["29,000원", "69,000원", "129,000원"]),
        "piano": ("#1016266", ["29,000원", "49,000원", "89,000원"]),
        "table": ("#1016460", ["19,000원", "39,000원", "69,000원"]),
    }
    tier_ok = True
    for pid, (ref, prices) in expected_tiers.items():
        it = by_id[pid]
        got = [t["price"]["ko"] for t in it.get("tiers", [])]
        if it["status"] != "review" or ref not in it["ref"] or got != prices:
            tier_ok = False
            print("  tier mismatch", pid, it["status"], it["ref"], got)
    check("catalog: 5 Kmong review items carry exact 3-tier prices + service numbers", tier_ok)
    kit = by_id["kit"]
    check("catalog: kit is the only 'live' item, links to the shop, #943630, 14,900원",
          kit["status"] == "live" and kit["link"] == "https://little-steps-english-kit.vercel.app/?lang=ko"
          and "#943630" in kit["ref"] and kit["from"]["ko"] == "14,900원")

# ---------------------------------------------------------------- browser
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1", "--directory", APP],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.1)

errors_all = []
shots_taken = []


def attach(pg, bucket):
    pg.on("console", lambda m: bucket.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    pg.on("pageerror", lambda e: bucket.append("pageerror: " + str(e)))
    pg.on("requestfailed", lambda r: bucket.append("requestfailed: " + r.url))
    pg.on("response", lambda r: bucket.append(f"HTTP {r.status} {r.url}") if r.status >= 400 else None)


VISIBLE_CARDS_JS = """() => Array.from(document.querySelectorAll('.card')).filter(c => c.offsetParent !== null).map(c => c.getAttribute('data-id'))"""
SHELF_COUNTS_JS = """() => Object.fromEntries(Array.from(document.querySelectorAll('.shelf')).map(s => [s.getAttribute('data-shelf'), {hidden: s.hidden, n: s.querySelectorAll('.card').length, shown: Array.from(s.querySelectorAll('.card')).filter(c => c.offsetParent !== null).length}]))"""
IMAGES_JS = """() => Array.from(document.images).filter(i => i.getAttribute('src')).map(i => ({src: i.getAttribute('src'), ok: i.complete && i.naturalWidth > 0, w: i.naturalWidth}))"""
OVERFLOW_JS = """() => ({sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, iw: window.innerWidth})"""

try:
    with sync_playwright() as p:
        browser = p.chromium.launch()

        # ============================================== DESKTOP 1280×800
        ctx = browser.new_context(viewport={"width": 1280, "height": 800}, device_scale_factor=1,
                                  permissions=["clipboard-read", "clipboard-write"])
        pg = ctx.new_page()
        bucket = []
        errors_all.append(bucket)
        attach(pg, bucket)
        pg.goto(BASE, wait_until="load", timeout=45000)
        pg.wait_for_timeout(700)
        pg.evaluate("document.documentElement.style.scrollBehavior = 'auto'")

        catalog_checks(pg.evaluate("window.SOFTSPOT_CATALOG"))

        check("desktop: default language is KR (html lang=ko)", pg.evaluate("document.documentElement.lang") == "ko")
        check("desktop: <title>", pg.title() == "softspot studio — Comfort for Every Sense.", pg.title())

        head = pg.evaluate("""() => ({
            brand: (document.querySelector('.brand')||{}).innerText ? document.querySelector('.brand').innerText.replace(/\\s+/g,' ').trim() : '',
            symInHeader: !!document.querySelector('.brand-sym path') && !!document.querySelector('.brand-sym circle'),
            symDot: (document.querySelector('.brand-sym circle')||{}).getAttribute ? document.querySelector('.brand-sym circle').getAttribute('fill') : '',
            nav: Array.from(document.querySelectorAll('.nav a')).map(a => a.innerText.trim()),
            navVisible: Array.from(document.querySelectorAll('.nav a')).every(a => a.offsetParent !== null),
            langBtns: Array.from(document.querySelectorAll('.lang-btn')).map(b => b.innerText.trim() + ':' + b.getAttribute('aria-pressed')),
            h1: document.querySelector('.hero-title').innerText.replace(/\\s+/g,' ').trim(),
            kicker: document.querySelector('.hero .kicker').innerText.trim(),
            cta: document.querySelector('.hero-cta .btn').innerText.replace(/\\s+/g,' ').trim(),
            ko: document.querySelector('.hero-ko').innerText.trim(),
            attitude: document.querySelector('.hero-attitude').innerText.replace(/\\s+/g,' ').trim(),
            footCredit: document.querySelector('.foot-credit').innerText.trim(),
            footEmail: document.querySelector('#copyMail span').innerText.trim(),
            footBrand: document.querySelector('.foot-brand').innerText.replace(/\\s+/g,' ').trim(),
            footEss: document.querySelector('.foot-ess').innerText.trim(),
            wallTiles: document.querySelectorAll('.hero-wall .tile').length,
        })""")
        check("desktop header: 'softspot studio' wordmark + S+O symbol (lilac dot)", head["brand"] == "softspot studio" and head["symInHeader"] and head["symDot"] == "#A894B5", head["brand"])
        check("desktop header: KR nav (스토어/패스/소개) + KR/EN toggle visible",
              head["nav"] == ["스토어", "패스", "소개"] and head["navVisible"] and head["langBtns"] == ["KR:true", "EN:false"], head["nav"])
        check("hero: H1 'Comfort for Every Sense.'", head["h1"] == "Comfort for Every Sense.", head["h1"])
        check("hero: kicker wordmark 'softspot studio — Digital Goods'", head["kicker"].lower().startswith("softspot studio") and "digital goods" in head["kicker"].lower(), head["kicker"])
        check("hero: Korean line + CTA '디지털 도구 둘러보기' + attitude",
              "모든 감각과 일상에 편안함을 더하는" in head["ko"] and head["cta"].startswith("디지털 도구 둘러보기") and "Quietly Cool, Beautifully Odd." in head["attitude"], head["cta"])
        check("hero: preview mosaic has 6 real app tiles", head["wallTiles"] == 6, head["wallTiles"])
        check("footer: softspot studio + essence + 'Curated & built by Kayla Kang' + email",
              head["footBrand"] == "softspot studio" and head["footEss"] == "Comfort for Every Sense."
              and head["footCredit"] == "Curated & built by Kayla Kang" and head["footEmail"] == EMAIL, head["footCredit"])

        # hero & catalog screenshots (required deliverables)
        pg.evaluate("window.scrollTo(0,0)")
        pg.wait_for_timeout(350)
        os.makedirs(DL, exist_ok=True)
        pg.screenshot(path=SHOTS["desktop_hero"])
        shots_taken.append(SHOTS["desktop_hero"])
        from PIL import Image as _Im
        check("shot: desktop hero is 1280×800", _Im.open(SHOTS["desktop_hero"]).size == (1280, 800), _Im.open(SHOTS["desktop_hero"]).size)

        # above-the-fold sanity: hero CTA + catalogue strip visible without scroll
        fold = pg.evaluate("""() => ({
            ctaBottom: Math.round(document.querySelector('.hero-cta .btn').getBoundingClientRect().bottom),
            indexTop: Math.round(document.querySelector('.index-row').getBoundingClientRect().top),
            vh: window.innerHeight
        })""")
        check("desktop 1280×800: hero CTA and catalogue strip are above the fold",
              fold["ctaBottom"] < fold["vh"] and fold["indexTop"] < fold["vh"], fold)

        ov = pg.evaluate(OVERFLOW_JS)
        check("desktop: zero horizontal overflow (KR)", ov["sw"] <= ov["cw"], ov)

        # catalogue
        scroll_to(pg, "#store", 74)
        pg.wait_for_timeout(350)
        pg.screenshot(path=SHOTS["desktop_catalog"])
        shots_taken.append(SHOTS["desktop_catalog"])
        check("shot: desktop catalog is 1280×800", _Im.open(SHOTS["desktop_catalog"]).size == (1280, 800), _Im.open(SHOTS["desktop_catalog"]).size)

        counts = pg.evaluate(SHELF_COUNTS_JS)
        check("catalog: shelf counts 7/5/4 and ALL shows 16 cards",
              counts["kids"]["shown"] == 7 and counts["living"]["shown"] == 5 and counts["play"]["shown"] == 4
              and len(pg.evaluate(VISIBLE_CARDS_JS)) == 16, counts)

        # filters
        for fid, n in [("kids", 7), ("living", 5), ("play", 4)]:
            pg.click(f'.chip[data-filter="{fid}"]')
            pg.wait_for_timeout(200)
            vis = pg.evaluate(VISIBLE_CARDS_JS)
            st = pg.evaluate("""() => Array.from(document.querySelectorAll('.chip')).map(c => c.getAttribute('data-filter') + ':' + c.getAttribute('aria-pressed') + ':' + c.classList.contains('is-active'))""")
            active_ok = f"{fid}:true:true" in st and f"{fid}:true:true" in st
            cats_ok = all(len([i for i in items if i["id"] == x]) and by_id[x]["cat"] == fid for x in vis)
            check(f"filter {fid}: shows exactly {n} cards, only that shelf, chip pressed",
                  len(vis) == n and cats_ok and active_ok, f"visible={len(vis)}")
        pg.click('.chip[data-filter="all"]')
        pg.wait_for_timeout(200)
        check("filter ALL: back to 16 cards across 3 shelves", len(pg.evaluate(VISIBLE_CARDS_JS)) == 16)

        # images: scroll through whole page so lazy images load, then verify all
        pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        pg.wait_for_timeout(400)
        pg.evaluate("window.scrollTo(0,0)")
        pg.wait_for_timeout(600)
        pg.evaluate("() => document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager')")
        pg.wait_for_timeout(900)
        imgs = pg.evaluate(IMAGES_JS)
        broken = [i for i in imgs if not i["ok"]]
        check(f"images: all {len(imgs)} page images load (naturalWidth>0)", len(broken) == 0, broken[:5])

        # -------------------------------------------------- modal flow
        pg.click('.card[data-id="museum"]')
        pg.wait_for_timeout(500)
        m = pg.evaluate("""() => ({
            hidden: document.getElementById('modal').hidden,
            role: document.getElementById('sheet').getAttribute('role'),
            ariaModal: document.getElementById('sheet').getAttribute('aria-modal'),
            labelledby: document.getElementById('sheet').getAttribute('aria-labelledby'),
            title: document.getElementById('mTitle').innerText,
            sub: document.getElementById('mSub').innerText,
            comfort: document.getElementById('mComfort').innerText,
            includes: document.querySelectorAll('#mIncludes li').length,
            thumbs: document.querySelectorAll('#mThumbs .thumb').length,
            thumbCurrent: document.querySelectorAll('#mThumbs .thumb[aria-current="true"]').length,
            shot: document.getElementById('mShot').getAttribute('src'),
            shotOk: document.getElementById('mShot').complete && document.getElementById('mShot').naturalWidth > 0,
            locked: document.body.classList.contains('is-locked'),
            focusInSheet: document.getElementById('sheet').contains(document.activeElement),
            action: (document.querySelector('#mActions a') || {}).getAttribute ? document.querySelector('#mActions a').getAttribute('href') : '',
            price: document.getElementById('mPrice').innerText.replace(/\\s+/g,' ').trim(),
        })""")
        check("modal: opens as a labelled dialog, locks scroll, focuses inside",
              (not m["hidden"]) and m["role"] == "dialog" and m["ariaModal"] == "true" and m["labelledby"] == "mTitle"
              and m["locked"] and m["focusInSheet"], m)
        check("modal(museum): title / comfort / 5 includes / 3 screenshots",
              m["title"] == "이야기 미술관" and len(m["comfort"]) > 20 and m["includes"] == 5 and m["thumbs"] == 3 and m["thumbCurrent"] == 1, m["title"])
        check("modal(museum): main shot loaded", m["shotOk"] and m["shot"].endswith("museum.webp"), m["shot"])
        check("modal(museum): 3 Kmong tiers + service no. in price block",
              all(x in m["price"] for x in ["#1015209", "39,000원", "89,000원", "179,000원"]), m["price"][:120])
        check("modal(museum): primary action is mailto with '[이야기 미술관] 문의' subject",
              m["action"].startswith("mailto:" + EMAIL + "?subject=") and unquote(m["action"].split("subject=")[1]) == "[이야기 미술관] 문의", unquote(m["action"]))

        # thumbnail switch
        pg.click('#mThumbs .thumb[data-idx="1"]')
        pg.wait_for_timeout(250)
        t2 = pg.evaluate("""() => ({shot: document.getElementById('mShot').getAttribute('src'), ok: document.getElementById('mShot').complete && document.getElementById('mShot').naturalWidth > 0, cur: document.querySelector('#mThumbs .thumb[aria-current="true"]').getAttribute('data-idx')})""")
        check("modal: thumbnail switches main shot and marks aria-current", t2["shot"].endswith("museum-storybook.webp") and t2["ok"] and t2["cur"] == "1", t2)
        ov2 = pg.evaluate(OVERFLOW_JS)
        check("desktop: zero horizontal overflow with modal open", ov2["sw"] <= ov2["cw"], ov2)

        # close via button → focus returns to the card
        pg.click(".sheet-close")
        pg.wait_for_timeout(250)
        after = pg.evaluate("""() => ({hidden: document.getElementById('modal').hidden, locked: document.body.classList.contains('is-locked'), active: document.activeElement && document.activeElement.getAttribute('data-id')})""")
        check("modal: close button closes and restores focus to the card", after["hidden"] and (not after["locked"]) and after["active"] == "museum", after)

        # kit → external shop link
        pg.click('.card[data-id="kit"]')
        pg.wait_for_timeout(400)
        k = pg.evaluate("""() => { const a = document.querySelector('#mActions a'); return {href: a.getAttribute('href'), target: a.getAttribute('target'), rel: a.getAttribute('rel'), text: a.innerText.trim(), price: document.getElementById('mPrice').innerText.replace(/\\s+/g,' ').trim()}; }""")
        check("modal(kit): primary button opens the live shop page in a new tab",
              k["href"] == "https://little-steps-english-kit.vercel.app/?lang=ko" and k["target"] == "_blank" and "noopener" in k["rel"] and "판매 페이지에서 보기" in k["text"], k)
        check("modal(kit): price shows own shop 14,900원 + Kmong #943630 24,000원",
              "14,900원" in k["price"] and "#943630" in k["price"] and "24,000원" in k["price"], k["price"])
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(250)
        check("modal: Escape closes", pg.evaluate("document.getElementById('modal').hidden"))

        # table → backdrop close + tiers
        pg.click('.card[data-id="table"]')
        pg.wait_for_timeout(400)
        tbl = pg.evaluate("document.getElementById('mPrice').innerText.replace(/\\s+/g,' ')")
        check("modal(table): tiers 19,000 / 39,000 / 69,000원 + #1016460", all(x in tbl for x in ["#1016460", "19,000원", "39,000원", "69,000원"]), tbl[:140])
        pg.mouse.click(18, 18)  # backdrop area (top-left outside the sheet)
        pg.wait_for_timeout(250)
        check("modal: backdrop click closes", pg.evaluate("document.getElementById('modal').hidden"))

        # every item opens a complete, loaded sheet
        all_ok = True
        detail = []
        for it in items:
            pg.evaluate("(id) => { document.documentElement.style.scrollBehavior='auto'; const c = document.querySelector('.card[data-id=\"'+id+'\"]'); c.scrollIntoView({block:'center'}); }", it["id"])
            pg.wait_for_timeout(120)
            pg.click(f'.card[data-id="{it["id"]}"]')
            pg.wait_for_timeout(300)
            r = pg.evaluate("""() => ({t: document.getElementById('mTitle').innerText, c: document.getElementById('mComfort').innerText, n: document.querySelectorAll('#mIncludes li').length, ok: document.getElementById('mShot').complete && document.getElementById('mShot').naturalWidth > 0, acts: document.querySelectorAll('#mActions .btn').length, hidden: document.getElementById('modal').hidden})""")
            if r["hidden"] or r["t"] != it["ko"]["name"] or len(r["c"]) < 20 or r["n"] < 4 or not r["ok"] or r["acts"] < 2:
                all_ok = False
                detail.append((it["id"], r["t"], r["n"], r["ok"], r["acts"]))
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(120)
        check("modal: all 16 items open with name, Comfort Point, 4+ includes, loaded shot, 2+ actions", all_ok, detail)

        # copy email → toast + clipboard
        pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        pg.wait_for_timeout(300)
        pg.click("#copyMail")
        pg.wait_for_timeout(350)
        toast = pg.evaluate("({txt: document.getElementById('toast').innerText.trim(), on: document.getElementById('toast').classList.contains('is-on')})")
        clip = ""
        try:
            clip = pg.evaluate("navigator.clipboard.readText()")
        except Exception as e:
            clip = "ERR " + str(e)
        check("copy email: toast appears ('복사했어요') and clipboard holds the address",
              toast["on"] and "복사" in toast["txt"] and clip == EMAIL, f"toast={toast['txt']!r} clip={clip!r}")

        # EN toggle
        pg.evaluate("window.scrollTo(0,0)")
        pg.wait_for_timeout(200)
        pg.click('.lang-btn[data-lang="en"]')
        pg.wait_for_timeout(400)
        en = pg.evaluate("""() => ({
            lang: document.documentElement.lang,
            nav: Array.from(document.querySelectorAll('.nav a')).map(a => a.innerText.trim()),
            h1: document.querySelector('.hero-title').innerText.replace(/\\s+/g,' ').trim(),
            sub: document.querySelector('.hero-ko').innerText.trim(),
            cta: document.querySelector('.hero-cta .btn').innerText.replace(/\\s+/g,' ').trim(),
            first: document.querySelector('.card .card-name').innerText.trim(),
            n: Array.from(document.querySelectorAll('.card')).filter(c => c.offsetParent !== null).length,
            shelf: document.querySelector('.shelf-cat').innerText.trim(),
            pass: document.querySelector('.pass-title').innerText.replace(/\\s+/g,' ').trim(),
            about: document.querySelector('.about-title').innerText.replace(/\\s+/g,' ').trim(),
            foot: document.querySelector('.foot-credit').innerText.trim(),
            langBtns: Array.from(document.querySelectorAll('.lang-btn')).map(b => b.innerText.trim() + ':' + b.getAttribute('aria-pressed')),
            title: document.title,
            over: document.documentElement.scrollWidth <= document.documentElement.clientWidth,
        })""")
        check("EN toggle: html lang, nav, hero, CTA, cards all switch to English",
              en["lang"] == "en" and en["nav"] == ["Store", "Pass", "About"] and en["h1"] == "Comfort for Every Sense."
              and en["sub"].startswith("Small digital tools") and en["cta"].startswith("Browse the tools")
              and en["first"] == "Story Museum" and en["n"] == 16 and en["langBtns"] == ["KR:false", "EN:true"], en)
        check("EN toggle: pass / about / footer / title switched, layout still fits 1280",
              en["pass"].startswith("Pick one") and en["about"].startswith("Comfort is not giving in") and en["foot"] == "Curated & built by Kayla Kang"
              and "softspot studio" in en["title"] and en["over"], en["title"])
        pg.screenshot(path="/workspace/tmp/softspot_work/en_hero_final.png")
        scroll_to(pg, "#store", 74)
        pg.screenshot(path="/workspace/tmp/softspot_work/en_store_final.png")
        pg.wait_for_timeout(200)

        # EN modal check + filter still works
        pg.click('.card[data-id="yoga"]')
        pg.wait_for_timeout(400)
        em = pg.evaluate("""() => ({t: document.getElementById('mTitle').innerText, c: document.getElementById('mComfort').innerText, p: document.getElementById('mPrice').innerText.replace(/\\s+/g,' '), a: document.querySelector('#mActions a').innerText.trim(), href: document.querySelector('#mActions a').getAttribute('href')})""")
        check("EN modal(soon item): English title/comfort/note, mailto subject in English",
              em["t"] == "Starlight Fairy Yoga" and "Instead of closing the app at bedtime" in em["c"] and "Price and shop are being prepared" in em["p"]
              and "Email to ask" in em["a"] and unquote(em["href"].split("subject=")[1]) == "[Starlight Fairy Yoga] Inquiry", em["t"])
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(200)

        # reload → EN persisted
        pg.reload(wait_until="load")
        pg.wait_for_timeout(500)
        check("EN toggle: language choice persists after reload", pg.evaluate("document.documentElement.lang") == "en")
        pg.click('.lang-btn[data-lang="ko"]')
        pg.wait_for_timeout(300)
        check("KR toggle: returns to Korean cleanly", pg.evaluate("document.documentElement.lang") == "ko" and pg.evaluate("document.querySelector('.card .card-name').innerText.trim()") == "이야기 미술관")
        check("desktop run: zero console errors / failed requests / 404s", len(bucket) == 0, bucket[:5])
        ctx.close()

        # ============================================== TABLET 820×1180
        ctx = browser.new_context(viewport={"width": 820, "height": 1180}, device_scale_factor=1)
        pg = ctx.new_page()
        bucket = []
        errors_all.append(bucket)
        attach(pg, bucket)
        pg.goto(BASE, wait_until="load", timeout=45000)
        pg.wait_for_timeout(600)
        pg.evaluate("document.documentElement.style.scrollBehavior = 'auto'")
        ov = pg.evaluate(OVERFLOW_JS)
        check("tablet 820: zero horizontal overflow (KR)", ov["sw"] <= ov["cw"], ov)
        check("tablet: 16 cards / 3 shelves render", pg.evaluate("document.querySelectorAll('.card').length") == 16)
        pg.click('.chip[data-filter="play"]')
        pg.wait_for_timeout(200)
        check("tablet: filter PLAY / MEDIA shows 4", len(pg.evaluate(VISIBLE_CARDS_JS)) == 4)
        pg.click('.chip[data-filter="all"]')
        pg.wait_for_timeout(150)
        pg.evaluate("document.querySelector('.card[data-id=\"voyage\"]').scrollIntoView({block:'center'})")
        pg.click('.card[data-id="voyage"]')
        pg.wait_for_timeout(450)
        fit = pg.evaluate("""() => { const r = document.getElementById('sheet').getBoundingClientRect(); return {l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), b: Math.round(r.bottom), vw: innerWidth, vh: innerHeight, sw: document.documentElement.scrollWidth}; }""")
        check("tablet: detail sheet fits inside 820×1180, no page overflow", fit["l"] >= 0 and fit["r"] <= fit["vw"] and fit["t"] >= 0 and fit["b"] <= fit["vh"] and fit["sw"] <= fit["vw"], fit)
        pg.keyboard.press("Escape")
        pg.click('.lang-btn[data-lang="en"]')
        pg.wait_for_timeout(350)
        ov = pg.evaluate(OVERFLOW_JS)
        check("tablet: zero horizontal overflow (EN)", ov["sw"] <= ov["cw"], ov)
        check("tablet run: zero console errors / failed requests / 404s", len(bucket) == 0, bucket[:5])
        ctx.close()

        # ============================================== MOBILE 390×844
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1, is_mobile=True, has_touch=True)
        pg = ctx.new_page()
        bucket = []
        errors_all.append(bucket)
        attach(pg, bucket)
        pg.goto(BASE, wait_until="load", timeout=45000)
        pg.wait_for_timeout(700)
        pg.evaluate("document.documentElement.style.scrollBehavior = 'auto'")
        ov = pg.evaluate(OVERFLOW_JS)
        check("mobile 390: zero horizontal overflow at load (KR)", ov["sw"] <= ov["cw"], ov)
        pg.screenshot(path=SHOTS["mobile"])
        shots_taken.append(SHOTS["mobile"])
        check("shot: mobile is 390×844", _Im.open(SHOTS["mobile"]).size == (390, 844), _Im.open(SHOTS["mobile"]).size)
        mh = pg.evaluate("""() => ({
            brand: document.querySelector('.brand').innerText.replace(/\\s+/g,' ').trim(),
            h1: document.querySelector('.hero-title').innerText.replace(/\\s+/g,' ').trim(),
            sub: document.querySelector('.hero-ko').innerText.trim(),
            cta: document.querySelector('.hero-cta .btn').innerText.replace(/\\s+/g,' ').trim(),
            ctaBottom: Math.round(document.querySelector('.hero-cta .btn').getBoundingClientRect().bottom),
            vh: innerHeight,
            brandVisible: document.querySelector('.brand').getBoundingClientRect().width > 0,
            lang: document.documentElement.lang,
        })""")
        check("mobile: header wordmark, hero H1, Korean line and CTA all visible above the fold",
              mh["brand"] == "softspot studio" and mh["h1"] == "Comfort for Every Sense." and "모든 감각과" in mh["sub"]
              and mh["cta"].startswith("디지털 도구 둘러보기") and mh["ctaBottom"] < mh["vh"] and mh["lang"] == "ko", mh)

        scroll_to(pg, "#store", 64)
        pg.wait_for_timeout(250)
        # chips strip: scrollable inside its own box, page itself never overflows
        fr = pg.evaluate("""() => { const f = document.getElementById('filters'); return {sw: f.scrollWidth, cw: f.clientWidth, caps: Array.from(f.querySelectorAll('.chip')).map(c => c.getAttribute('data-filter'))}; }""")
        pg.evaluate("document.getElementById('filters').scrollLeft = 9999")
        pg.locator('.chip[data-filter="play"]').click()
        pg.wait_for_timeout(250)
        vis = pg.evaluate(VISIBLE_CARDS_JS)
        check("mobile: filter PLAY / MEDIA (4 cards) works from the scrollable chip row",
              len(vis) == 4 and all(by_id[x]["cat"] == "play" for x in vis) and fr["caps"] == ["all", "kids", "living", "play"], len(vis))
        ov = pg.evaluate(OVERFLOW_JS)
        check("mobile: zero horizontal overflow after filtering", ov["sw"] <= ov["cw"], ov)
        pg.evaluate("document.getElementById('filters').scrollLeft = 0")
        pg.locator('.chip[data-filter="all"]').click()
        pg.wait_for_timeout(200)

        # tap card → bottom sheet
        pg.evaluate("document.querySelector('.card[data-id=\"kpop\"]').scrollIntoView({block:'center'})")
        pg.wait_for_timeout(200)
        pg.locator('.card[data-id="kpop"]').click()
        pg.wait_for_timeout(500)
        ms = pg.evaluate("""() => { const s = document.getElementById('sheet').getBoundingClientRect(); return {hidden: document.getElementById('modal').hidden, t: document.getElementById('mTitle').innerText, l: Math.round(s.left), r: Math.round(s.right), w: Math.round(s.width), b: Math.round(s.bottom), vw: innerWidth, vh: innerHeight, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, thumbs: document.querySelectorAll('#mThumbs .thumb').length, locked: document.body.classList.contains('is-locked')}; }""")
        check("mobile: card tap opens bottom sheet at full width, locked, no overflow",
              (not ms["hidden"]) and ms["t"] == "K-POP 댄스 연습" and ms["l"] == 0 and ms["r"] == 390 and ms["b"] <= ms["vh"] + 1 and ms["sw"] <= ms["cw"] and ms["locked"] and ms["thumbs"] == 2, ms)
        # inner scroll to actions
        act = pg.evaluate("""() => { const info = document.querySelector('.sheet-info'); info.scrollIntoView; const btn = document.querySelector('#mActions .btn'); btn.scrollIntoView({block:'center'}); const r = btn.getBoundingClientRect(); return {text: btn.innerText.trim(), href: btn.getAttribute('href'), inView: r.top >= 0 && r.bottom <= innerHeight}; }""")
        check("mobile: action button is reachable by scrolling the sheet; mailto href present",
              act["inView"] and act["href"].startswith("mailto:") and "[K-POP 댄스 연습] 문의" in unquote(act["href"]), act)
        pg.locator(".sheet-close").click()
        pg.wait_for_timeout(250)
        check("mobile: close button closes sheet and unlocks page", pg.evaluate("document.getElementById('modal').hidden && !document.body.classList.contains('is-locked')"))

        # mobile EN no overflow
        pg.evaluate("window.scrollTo(0,0)")
        pg.locator('.lang-btn[data-lang="en"]').click()
        pg.wait_for_timeout(400)
        ov = pg.evaluate(OVERFLOW_JS)
        check("mobile: zero horizontal overflow (EN)", ov["sw"] <= ov["cw"], ov)
        check("mobile run: zero console errors / failed requests / 404s", len(bucket) == 0, bucket[:5])
        ctx.close()

        # ============================================== final error sweep
        total_errs = [e for b in errors_all for e in b]
        check("all runs: zero console errors / pageerrors / failed requests / HTTP 4xx–5xx", len(total_errs) == 0, total_errs[:6])
        browser.close()
finally:
    srv.terminate()
    try:
        srv.wait(timeout=3)
    except Exception:
        pass

# shots exist
for k, path in SHOTS.items():
    check(f"deliverable shot exists: {os.path.basename(path)}", os.path.isfile(path) and os.path.getsize(path) > 20000,
          (os.path.getsize(path) // 1024 if os.path.isfile(path) else "missing"))

report["total"] = len(report["checks"])
report["passed"] = report["total"] - report["fail"]
print("\n==== SUMMARY: %d / %d PASS, %d FAIL ====" % (report["passed"], report["total"], report["fail"]))
os.makedirs(os.path.dirname(RESULT_JSON), exist_ok=True)
with open(RESULT_JSON, "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
sys.exit(1 if report["fail"] else 0)
