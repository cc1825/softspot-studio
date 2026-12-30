# -*- coding: utf-8 -*-
# softspot studio — 종류별 쇼룸 v3 · 유튜브 미니 플레이어 로컬 검증 (정적 서버 + Playwright Chromium)
# 실행:
#   export LD_LIBRARY_PATH=/workspace/.libs/usr/lib/x86_64-linux-gnu:/workspace/.libs/nspr/usr/lib/x86_64-linux-gnu:/workspace/.libs/nss/usr/lib/x86_64-linux-gnu:/workspace/.libs/deps/usr/lib/x86_64-linux-gnu:/workspace/.libs/deps/lib/x86_64-linux-gnu
#   python3 work/softspot-store/verify.py
import json, os, re, subprocess, sys, time, urllib.request, html as H
from playwright.sync_api import sync_playwright

APP = "/workspace/work/softspot-store"
PORT = 8798
BASE = f"http://127.0.0.1:{PORT}/"
EMAIL = "softspotstudio.kr@gmail.com"
OLD_EMAIL = "kaylakang2323@gmail.com"
IG = "https://www.instagram.com/softspotstudio.kr/"
KIT_SHOP = "https://little-steps-english-kit.vercel.app/?lang=ko"
PLAYLIST = "https://www.youtube.com/playlist?list=PLAFzZSF_Z9UY"
EMBED_SRC = "https://www.youtube-nocookie.com/embed/videoseries?list=PLAFzZSF_Z9UY&playsinline=1&rel=0&modestbranding=1"
EMBED_ALLOW = "autoplay; encrypted-media; picture-in-picture"
KM = "https://kmong.com/gig/"
KMONG = {
    "1015056": ("Voyage 여행책 셀프 웹앱과 제작 대행 PDF", 29000),
    "943630": ("왕초보 엄마표 영어 일주일 완성킷", 24000),
    "1015209": ("이야기 미술관", 39000),
    "1015318": ("지구 역사 탐험", 29000),
    "1016460": ("오늘의 식탁", 19000),
    "1016266": ("피아노 첫걸음", 29000),
}
DL = "/workspace/downloads"
SHOT_DESKTOP = os.path.join(DL, "softspot_v3_desktop_1230.png")
SHOT_MOBILE = os.path.join(DL, "softspot_v3_mobile_1230.png")
SHOT_MINI_LOCAL = "/workspace/tmp/softspot_v3/miniplayer_local_1230.png"
RESULT_JSON = "/workspace/tmp/softspot_v3/verify_results.json"
LOGO_SVG = "/workspace/downloads/softspot_symbol_c_charcoal_1229.svg"

report = {"checks": [], "fail": 0}


def check(name, ok, detail=""):
    report["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)[:500]})
    if not ok:
        report["fail"] += 1
    print(("PASS " if ok else "FAIL ") + name + (" — " + str(detail)[:240] if detail != "" else ""))


# ---------------------------------------------------------------- static source
src_html = open(os.path.join(APP, "index.html"), encoding="utf-8").read()
src_css = open(os.path.join(APP, "styles.css"), encoding="utf-8").read()
src_js = open(os.path.join(APP, "app.js"), encoding="utf-8").read()
src_all = src_html + src_css + src_js
visible_src = H.unescape(re.sub(r"<[^>]+>", " ", src_html)) + " " + src_js
attrs_src = H.unescape(" ".join(re.findall(r'(?:data-title|data-line|data-note|aria-label|alt|content)="([^"]*)"', src_html)))

S_PATH = re.search(r'<path id="S-shape" d="([^"]+)"', open(LOGO_SVG, encoding="utf-8").read()).group(1)

check("source: title is 'softspot studio — 열어 둔 도구들'", "<title>softspot studio — 열어 둔 도구들</title>" in src_html)
check("source: Option C S path (exact download SVG, 21-node Bezier) inlined in header + footer (2×)",
      src_html.count(S_PATH) == 2, src_html.count(S_PATH))
check("source: Option C lilac O dot (cx 357.9 cy 139.3 r 55, #A894B5) 2×",
      src_html.count('<circle cx="357.9" cy="139.3" r="55.0" fill="#A894B5"/>') == 2)
check("source: Option C SVG files copied next to favicon",
      all(os.path.isfile(os.path.join(APP, "assets", f)) for f in
          ["softspot_symbol_c_charcoal.svg", "softspot_symbol_c_ivory.svg", "favicon.svg"]))
check("source: brand wordmark 'softspot studio' (wm-a + wm-b) in header + footer",
      src_html.count('class="wm-a">softspot</span> <span class="wm-b">studio</span>') == 2)
check("source: palette — Warm Ivory #FAF7F2 / #F4EFEA · Charcoal #1C1B1A · Dusty Lilac #A894B5",
      all(x in src_css for x in ["#FAF7F2", "#F4EFEA", "#1C1B1A", "#A894B5"]))

urls_all = sorted(set(re.findall(r"https?://[^'\"\s)<]+", src_all)))
allowed = sorted([IG, KIT_SHOP, PLAYLIST, EMBED_SRC] + [KM + g for g in KMONG])
check("source: external URLs are only IG · 6 Kmong gigs · kit shop · YouTube playlist link + youtube-nocookie embed src",
      urls_all == allowed, ["\n".join(["missing " + str(set(allowed) - set(urls_all)), "extra " + str(set(urls_all) - set(allowed))])])
check("source: zero github.io / pages.dev / netlify app links (무료 직링크 0)",
      not re.search(r"github\.io|pages\.dev|netlify\.app", src_all))
check("source: only mailto is softspotstudio.kr@gmail.com AND header + footer show the new address (4×)",
      set(re.findall(r"mailto:([^\"'?]+)", src_all)) == {EMAIL} and src_html.count(EMAIL) == 4 and OLD_EMAIL not in src_all,
      (sorted(set(re.findall(r"mailto:([^\"'?]+)", src_all))), src_html.count(EMAIL), OLD_EMAIL in src_all))
check("source: no external CDN / font / script requests in markup",
      not re.search(r"@import|fonts\.googleapis|cdn\.|unpkg|jsdelivr|<script[^>]+src=\"http", src_all))
check("source: no <iframe> / autoplay attribute in initial HTML — BGM iframe is created only on click",
      "<iframe" not in src_html and "autoplay" not in src_html)

hrefs_src = sorted(re.findall(r'<a\b[^>]*?href="([^"]+)"', src_html))
expected_hrefs = sorted(
    ["#kids", "#top", IG, "mailto:" + EMAIL,  # skip link + header
     KIT_SHOP, KM + "943630", KM + "1015209", KM + "1015318", KM + "1016266",  # kids selling cards (kit has 2 links)
     KM + "1015056", KM + "1016460",  # life selling cards
     IG, "mailto:" + EMAIL, "#top",  # footer
     PLAYLIST]  # mini player bar 'open in YouTube ↗'
)
check("source: exactly 15 anchors — skip, brand(#top), header(IG·mailto), 7 sale links (kit 2), footer(3), mini player ↗",
      hrefs_src == expected_hrefs, hrefs_src)

# tone guards — strong sales words must be gone
for w in ["지금 구매", "구매하기", "특가", "놓치지", "할인", "세일", "한정", "마감", "최저가", "베스트", "인기", "지금 바로", "무자극", "힐링", "sale", "BEST", "HOT"]:
    check(f"tone guard: no '{w}'", w not in visible_src and w not in attrs_src)

# brief copy
for s in ["필요해서 직접 만들고,", "혹시 쓰실 분 있을까 싶어", "열어 둔 도구들",
          "Comfort for Every Sense.", "만든 것 20 · 2026년 12월",
          "아이 · 배움", "나 · 배움", "여행 · 생활", "놀이 · 취미",
          "아이와 함께 쓰는 아홉 가지", "매일 조금씩, 나를 위한 세 가지", "여행과 일상의 다섯 가지", "놀고 쉬는 세 가지",
          "Voyage", "왕초보 엄마표 영어 일주일 완성킷", "29,000원~", "크몽에서 보기", "판매 페이지", "39,000원~", "19,000원~", "14,900원~",
          "포켓몬 스티커북", "별빛 요정 요가", "K-POP 댄스 연습", "데일리 모닝 CNN", "중국어 쉐도잉",
          "직접 사용 중", "BGM", "Quiet Afternoon · Playlist", "근막 운동 · 신체 해부 애니메이션 PT 코치"]:
    check(f"copy: '{s[:28]}'", s in visible_src or s in attrs_src)

# all 20 cards are live / in use — no '준비 중' anywhere
check("status: no '준비 중' / is-prep anywhere in source (all 20 are 직접 사용 중)",
      "준비 중" not in src_all and "is-prep" not in src_all and 'data-status="prep"' not in src_html)
for _t in ["스케치모음집", "오이일기", "K-POP 댄스 연습"]:
    check(f"status: '{_t}' card is 직접 사용 중 (is-use label + data-status=use)",
          f'data-title="{_t}"' in src_html and re.search(r'data-title="' + re.escape(_t) + r'"[^>]*data-status="use" data-status-label="직접 사용 중"', src_html) is not None)

# titles — the two 《》 book-title brackets are gone (Voyage · 왕초보 엄마표 영어 일주일 완성킷)
check("titles: no 《》 around Voyage / 왕초보 엄마표 영어 일주일 완성킷 anywhere in source",
      "《Voyage》" not in src_all and "《왕초보 엄마표 영어 일주일 완성킷》" not in src_all)
check("titles: card names are 'Voyage' and '왕초보 엄마표 영어 일주일 완성킷'",
      '<span class="card-name">Voyage</span>' in src_html and '<span class="card-name">왕초보 엄마표 영어 일주일 완성킷</span>' in src_html
      and 'aria-label="Voyage — 크몽에서 보기 (새 창)"' in src_html
      and 'aria-label="왕초보 엄마표 영어 일주일 완성킷 — 판매 페이지 (새 창)"' in src_html
      and 'aria-label="왕초보 엄마표 영어 일주일 완성킷 — 크몽에서 보기 (새 창)"' in src_html)

# removed items must be gone
for gone in ["보이지 않는 구조를 보다", "结构透镜", "Structure Lens", "EP Quiet Afternoon", "Kayla Kang — mywork",
             "열어 둔 것", "만들어 둔 것들", "출간 준비 중"]:
    check(f"removed: no '{gone}'", gone not in visible_src and gone not in attrs_src)

# assets exist
refs = set(re.findall(r'(?:src|href|data-img)=\"(assets/[^\"]+)\"', src_html))
refs |= set(re.findall(r'url\("(assets/[^"]+)"\)', src_css))
missing = [r for r in sorted(refs) if not os.path.isfile(os.path.join(APP, r))]
check(f"source: all {len(refs)} referenced local assets exist", not missing, missing)
stray = []
for r, d, fs in os.walk(os.path.join(APP, "assets")):
    for f in fs:
        rel = os.path.relpath(os.path.join(r, f), APP)
        if rel not in refs and rel not in ("assets/softspot_symbol_c_charcoal.svg", "assets/softspot_symbol_c_ivory.svg"):
            stray.append(rel)
check("source: no unused stray assets (store stays light)", not stray, stray)
check("source: catalog.js removed (static markup only)", not os.path.exists(os.path.join(APP, "catalog.js")))

# BGM static wiring — floating mini player, closed by default
check("bgm: exact youtube-nocookie embed src (playlist PLAFzZSF_Z9UY, playsinline, rel=0, modestbranding) in app.js",
      EMBED_SRC in src_js and "https://www.youtube-nocookie.com/embed/videoseries" in src_js)
check("bgm: mini player closed in markup (<aside id=\"bgmMini\" ... hidden>) + button starts OFF (aria-pressed=false, BGM)",
      re.search(r'<aside class="bgm-mini" id="bgmMini"[^>]*\shidden>', src_html) is not None
      and 'id="bgmToggle" type="button" aria-pressed="false"' in src_html and '<span class="bgm-label">BGM</span>' in src_html)
check("bgm: top bar has 'Quiet Afternoon · Playlist' + ↗ YouTube playlist link (new tab) + × close button",
      '<span class="bgm-mini-title">Quiet Afternoon · Playlist</span>' in src_html
      and 'class="bgm-mini-open" href="' + PLAYLIST + '" target="_blank" rel="noopener"' in src_html
      and 'id="bgmMiniClose"' in src_html and 'id="bgmMiniFrame"' in src_html)
check("bgm: old hidden 1x1 YT.Player / iframe_api / fallback toast fully removed (no duplicate code)",
      all(x not in src_all for x in ["bgmNote", "bgmPlayer", "bgm-note", "bgm-player", "iframe_api", "onYouTubeIframeAPIReady", "yt-iframe-api", "YT.Player", "음악을 불러오지 못했어요"]))
check("bgm css: desktop card 300px + 16:9 iframe + mobile <=520px safe-area bottom bar",
      "width:300px" in src_css and "aspect-ratio:16/9" in src_css and "@media (max-width:520px)" in src_css
      and "env(safe-area-inset-bottom" in src_css)

# font coverage — every character on the page is in a self-hosted font
from fontTools.ttLib import TTFont


def cmap(path):
    return set(TTFont(os.path.join(APP, path)).getBestCmap().keys())


cov = cmap("assets/fonts/notosanskr-subset.woff2") | cmap("assets/fonts/quicksand-latin.woff2") | cmap("assets/fonts/cormorant-italic.woff2")
text_chars = set(c for c in (visible_src + " " + attrs_src) if not c.isspace())
nb_jamo = set(c for c in text_chars if 0x3130 <= ord(c) <= 0x318F)
no_glyph = sorted(c for c in text_chars - nb_jamo if ord(c) not in cov)
check("fonts: every rendered glyph is covered by self-hosted subsets (no tofu)", not no_glyph, "".join(no_glyph))
check("fonts: no leftover Noto Sans SC subset (@font-face removed)", "Noto Sans SC" not in src_css and not os.path.exists(os.path.join(APP, "assets/fonts/notosanssc-subset.woff2")))


# ---------------------------------------------------------------- HTTP checks
def http_status(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36", "Accept-Language": "ko-KR,ko;q=0.9"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read(1500000).decode("utf-8", "ignore")
            return r.status, r.geturl(), body
    except Exception as e:
        return None, url, str(e)


for gid, (title_key, low) in KMONG.items():
    st, final, body = http_status(KM + gid)
    t = re.search(r"<title>([^<]*)</title>", body or "")
    lp = re.search(r'lowPrice["\\]*\s*:\s*(\d+)', body or "")
    ok = st == 200 and bool(t) and title_key in t.group(1) and bool(lp) and int(lp.group(1)) == low and "firstApprovedDateTime" in (body or "")
    check(f"http: Kmong #{gid} → 200 · '{title_key}' · lowPrice {low}", ok,
          (st, t.group(1) if t else "no <title>", lp.group(1) if lp else None))

st_k, final_k, body_k = http_status(KIT_SHOP)
check("http: Mommy English kit shop → 200", st_k == 200, f"{st_k} {final_k}")
st_p, final_p, body_p = http_status(PLAYLIST)
t_p = re.search(r"<title>([^<]*)</title>", body_p or "")
check("http: YouTube playlist PLAFzZSF_Z9UY → 200 · 'Quiet Afternoon'", st_p == 200 and bool(t_p) and "Quiet Afternoon" in t_p.group(1),
      (st_p, t_p.group(1) if t_p else None))
st_e, final_e, body_e = http_status(EMBED_SRC)
check("http: YouTube nocookie embed URL (videoseries?list=PLAFzZSF_Z9UY…) → 200", st_e == 200 and "videoseries" in (body_e or ""), (st_e, final_e[:120]))

# ---------------------------------------------------------------- browser
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1", "--directory", APP],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.1)

IMAGES_JS = """() => Array.from(document.images).filter(i => i.getAttribute('src')).map(i => ({src: i.getAttribute('src'), ok: i.complete && i.naturalWidth > 0, w: i.naturalWidth}))"""
OVERFLOW_JS = """() => ({sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, iw: window.innerWidth})"""


def attach(pg, bucket, net):
    pg.on("console", lambda m: bucket.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    pg.on("pageerror", lambda e: bucket.append("pageerror: " + str(e)))
    pg.on("requestfailed", lambda r: bucket.append("requestfailed: " + r.url))
    pg.on("response", lambda r: bucket.append(f"HTTP {r.status} {r.url}") if r.status >= 400 else None)
    pg.on("request", lambda r: net.append(r.url))


def scroll_all(pg):
    pg.evaluate("""async () => {
        const h = document.documentElement.scrollHeight;
        for (let y = 0; y < h; y += 420) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 45)); }
        window.scrollTo(0, 0);
    }""")
    pg.wait_for_timeout(350)


EXPECTED_CATS = [
    ("kids", "01 아이 · 배움", "아이와 함께 쓰는 아홉 가지", [
        "왕초보 엄마표 영어 일주일 완성킷", "이야기 미술관", "은서의 지구 역사 탐험", "은서의 피아노 첫걸음",
        "은서의 다국어 놀이터", "스케치모음집", "별빛 요정 요가", "포켓몬 스티커북", "La Galerie de Candy"]),
    ("self", "02 나 · 배움", "매일 조금씩, 나를 위한 세 가지", ["데일리 모닝 CNN", "중국어 쉐도잉", "조용한 문학 서재"]),
    ("life", "03 여행 · 생활", "여행과 일상의 다섯 가지", ["Voyage", "오늘의 식탁", "오이일기", "PT STUDIO", "태극권 연습"]),
    ("play", "04 놀이 · 취미", "놀고 쉬는 세 가지", ["K-POP 댄스 연습", "크리스마스 타운", "마음 쉼터"]),
]

try:
    with sync_playwright() as p:
        browser = p.chromium.launch()

        # ============ DESKTOP 1440×900
        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        pg = ctx.new_page()
        bucket, net = [], []
        attach(pg, bucket, net)
        pg.goto(BASE, wait_until="load", timeout=45000)
        pg.wait_for_timeout(700)
        scroll_all(pg)

        check("desktop: zero console errors / 404 / failed requests", not bucket, bucket)
        check("desktop: zero external network requests before BGM is pressed (all local)",
              all(u.startswith(BASE) for u in net), [u for u in net if not u.startswith(BASE)][:5])

        data = pg.evaluate("""() => ({
            h1: document.querySelector('.intro-title').innerText.replace(/\\s+/g,' ').trim(),
            meta: document.querySelector('.intro-meta').innerText.replace(/\\s+/g,' ').trim(),
            wm: document.querySelector('.brand .wm').innerText.replace(/\\s+/g,' ').trim(),
            symHeader: (() => { const s = document.querySelector('.brand-sym'); const r = s.getBoundingClientRect(); return {w: r.width, h: r.height, path: s.querySelector('path').getAttribute('d').length, fill: s.querySelector('circle').getAttribute('fill')}; })(),
            symFoot: (() => { const s = document.querySelector('.foot-sym'); const r = s.getBoundingClientRect(); return {w: r.width, h: r.height, circle: s.querySelector('circle').getAttribute('fill')}; })(),
            contact: Array.from(document.querySelectorAll('.contact a')).map(a => a.getAttribute('href') + ' | ' + a.innerText.trim()),
            cats: Array.from(document.querySelectorAll('.shelf')).map(s => ({
                id: s.id,
                title: s.querySelector('.sec-title').innerText.replace(/\\s+/g,' ').trim(),
                side: s.querySelector('.sec-side').innerText.trim(),
                tint: s.classList.contains('shelf--tint'),
                cards: Array.from(s.querySelectorAll('.card')).map(c => {
                    const btn = c.querySelector('.card-btn');
                    const main = c.querySelector('.card-link--main');
                    const alt = c.querySelector('.card-link--alt');
                    const st = c.querySelector('.card-status');
                    return {
                        sale: c.classList.contains('card--sale'),
                        title: c.querySelector('.card-name').innerText.trim(),
                        line: c.querySelector('.card-line').innerText.trim(),
                        price: c.querySelector('.card-price') ? c.querySelector('.card-price').innerText.trim() : null,
                        mainHref: main ? main.getAttribute('href') : null,
                        mainText: main ? main.innerText.replace(/\\s+/g,' ').trim() : null,
                        mainTarget: main ? main.getAttribute('target') : null,
                        mainRel: main ? main.getAttribute('rel') : null,
                        altHref: alt ? alt.getAttribute('href') : null,
                        altText: alt ? alt.innerText.replace(/\\s+/g,' ').trim() : null,
                        status: st ? st.innerText.trim() : null,
                        statusCls: st ? st.className : null,
                        img: c.querySelector('.card-thumb img') ? c.querySelector('.card-thumb img').getAttribute('src') : null,
                        hasDialog: btn.hasAttribute('aria-haspopup'),
                        note: btn.dataset.note || null,
                        anchors: c.querySelectorAll('a').length,
                        html: c.innerHTML.length,
                    };
                }),
            })),
            bgm: (() => { const b = document.getElementById('bgmToggle'); const m = document.getElementById('bgmMini'); const f = document.getElementById('bgmMiniFrame'); return {pressed: b.getAttribute('aria-pressed'), label: b.innerText.trim(), hidden: m.hidden, iframe: !!document.querySelector('iframe'), frameKids: f ? f.children.length : -1, ytScript: !!document.getElementById('yt-iframe-api'), barTitle: m.querySelector('.bgm-mini-title').innerText.trim(), openHref: m.querySelector('.bgm-mini-open').getAttribute('href'), openTarget: m.querySelector('.bgm-mini-open').getAttribute('target'), hasClose: !!m.querySelector('#bgmMiniClose')}; })(),
            allA: Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href')),
        })""")

        check("header: wordmark 'softspot studio' + Option C symbol rendered (path + lilac dot)",
              data["wm"] == "softspot studio" and data["symHeader"]["w"] > 20 and data["symHeader"]["h"] > 30
              and data["symHeader"]["fill"] == "#A894B5" and data["symHeader"]["path"] > 800, data["symHeader"])
        check("footer: Option C symbol (ivory) + lilac dot rendered", data["symFoot"]["w"] > 15 and data["symFoot"]["h"] > 25 and data["symFoot"]["circle"] == "#A894B5", data["symFoot"])
        check("header: Instagram @softspotstudio.kr + Email mailto links",
              data["contact"] == [IG + " | @softspotstudio.kr", "mailto:" + EMAIL + " | " + EMAIL], data["contact"])
        check("intro: 3-line intro copy + '만든 것 20 · 2026년 12월'",
              data["h1"] == "필요해서 직접 만들고, 혹시 쓰실 분 있을까 싶어 열어 둔 도구들." and data["meta"] == "만든 것 20 · 2026년 12월",
              (data["h1"], data["meta"]))

        cats = data["cats"]
        check("categories: 4 shelves (아이·배움 9 / 나·배움 3 / 여행·생활 5 / 놀이·취미 3) = 20 cards",
              [(c["id"], c["title"], c["side"], len(c["cards"])) for c in cats] == [(i, t, s, len(cs)) for i, t, s, cs in EXPECTED_CATS],
              [(c["id"], c["title"], len(c["cards"])) for c in cats])
        check("categories: tint alternates ivory / ivory-2 / ivory / ivory-2",
              [c["tint"] for c in cats] == [False, True, False, True], [c["tint"] for c in cats])
        check("cards: all 20 titles match the agreed category order (no 《》 on Voyage / 왕초보 엄마표 영어 일주일 완성킷)",
              [c["title"] for c in cats[0]["cards"]] == EXPECTED_CATS[0][3] and
              [c["title"] for c in cats[1]["cards"]] == EXPECTED_CATS[1][3] and
              [c["title"] for c in cats[2]["cards"]] == EXPECTED_CATS[2][3] and
              [c["title"] for c in cats[3]["cards"]] == EXPECTED_CATS[3][3]
              and not any("《" in c["title"] or "》" in c["title"] for cat in cats for c in cat["cards"]),
              [c["title"] for cat in cats for c in cat["cards"]])

        all_cards = [c for cat in cats for c in cat["cards"]]
        sale = [c for c in all_cards if c["sale"]]
        use = [c for c in all_cards if not c["sale"]]
        check("selling cards: exactly 6 (kit · museum · history · piano · voyage · table)", len(sale) == 6 and [c["title"] for c in sale] ==
              ["왕초보 엄마표 영어 일주일 완성킷", "이야기 미술관", "은서의 지구 역사 탐험", "은서의 피아노 첫걸음", "Voyage", "오늘의 식탁"],
              [c["title"] for c in sale])
        sale_expect = {
            "왕초보 엄마표 영어 일주일 완성킷": ("14,900원~", KM + "943630", KIT_SHOP, "판매 페이지 ↗"),
            "이야기 미술관": ("39,000원~", KM + "1015209", None, None),
            "은서의 지구 역사 탐험": ("29,000원~", KM + "1015318", None, None),
            "은서의 피아노 첫걸음": ("29,000원~", KM + "1016266", None, None),
            "Voyage": ("29,000원~", KM + "1015056", None, None),
            "오늘의 식탁": ("19,000원~", KM + "1016460", None, None),
        }
        sale_ok = True
        for c in sale:
            pr, href, alt, altt = sale_expect[c["title"]]
            ok = (c["price"] == pr and c["mainHref"] == href and c["mainText"] == "크몽에서 보기 ↗"
                  and c["mainTarget"] == "_blank" and "noopener" in (c["mainRel"] or "")
                  and c["altHref"] == alt and (c["altText"] == altt if alt else c["altText"] is None)
                  and c["status"] is None and c["anchors"] == (2 if alt else 1))
            sale_ok = sale_ok and ok
        check("selling cards: quiet price + '크몽에서 보기 ↗' link (kmong href, new tab) · kit also '판매 페이지 ↗'",
              sale_ok, [(c["title"], c["price"], c["mainHref"], c["altHref"]) for c in sale])

        check("non-selling cards: 14 buttons → preview modal only (no anchors, no price)",
              len(use) == 14 and all(c["hasDialog"] and c["anchors"] == 0 and c["price"] is None and c["status"] and c["note"] for c in use),
              [(c["title"], c["anchors"], c["price"]) for c in use if not c["hasDialog"] or c["anchors"] or c["price"] or not c["status"] or not c["note"]])
        st_count = {}
        for c in use:
            st_count[c["status"]] = st_count.get(c["status"], 0) + 1
        check("non-selling status labels: all 14 직접 사용 중 (스케치모음집·오이일기·K-POP 댄스 연습 포함) — 0 준비 중, every status uses is-use",
              st_count == {"직접 사용 중": 14} and all("is-use" in (c["statusCls"] or "") for c in use)
              and all(t in [x["title"] for x in use] for t in ["스케치모음집", "오이일기", "K-POP 댄스 연습"]), st_count)
        sticker = [c for c in use if c["title"] == "포켓몬 스티커북"][0]
        check("포켓몬 스티커북: only the quiet '직접 사용 중' label — no link, no price, no Kmong, no pages.dev",
              sticker["status"] == "직접 사용 중" and sticker["anchors"] == 0 and sticker["price"] is None and "is-use" in sticker["statusCls"]
              and "스티커" in sticker["line"], sticker)
        check("one-line descriptions all short (≤ 20 chars without spaces) and PT STUDIO line = '근막 운동 · 신체 해부 애니메이션 PT 코치'",
              all(5 < len(c["line"].replace(" ", "")) <= 20 for c in all_cards)
              and [c["line"] for c in all_cards if c["title"] == "PT STUDIO"] == ["근막 운동 · 신체 해부 애니메이션 PT 코치"]
              and "노션" not in src_all
              and 'data-title="PT STUDIO" data-line="근막 운동 · 신체 해부 애니메이션 PT 코치"' in src_html,
              [(c["line"], len(c["line"].replace(" ", ""))) for c in all_cards if not 5 < len(c["line"].replace(" ", "")) <= 20])

        hrefs = data["allA"]
        allowed_dom = (IG, KIT_SHOP, PLAYLIST) + tuple(KM + g for g in KMONG)
        bad = [h for h in hrefs if h.startswith("http") and h not in allowed_dom]
        check("links: no free app/github.io/pages.dev links anywhere; only IG · 6 Kmong · kit shop · playlist", not bad, bad)
        check("links: no card in the 14 non-selling cards contains an anchor", all(c["anchors"] == 0 for c in use))

        imgs = pg.evaluate(IMAGES_JS)
        broken = [i for i in imgs if not i["ok"]]
        check(f"images: all {len(imgs)} <img> loaded (20 card thumbnails) — 0 broken", len(imgs) == 20 and not broken, (len(imgs), broken[:5]))

        fonts = pg.evaluate("() => ({ kr: document.fonts.check('16px \"Noto Sans KR\"'), q: document.fonts.check('16px Quicksand'), c: document.fonts.check('italic 16px Cormorant'), n: document.fonts.size })")
        check("fonts: self-hosted Quicksand / Noto Sans KR / Cormorant loaded", fonts["kr"] and fonts["q"] and fonts["c"] and fonts["n"] >= 3, fonts)

        ov = pg.evaluate(OVERFLOW_JS)
        check("desktop 1440: zero horizontal overflow", ov["sw"] <= ov["cw"], ov)

        # whole sale card is the link (stretched link) · kit's alt link remains separately clickable
        hit = pg.evaluate("""() => {
            const out = {};
            const sale = document.querySelector('.card--sale .card-btn--sale');
            const nameR = sale.querySelector('.card-name').getBoundingClientRect();
            const el = document.elementFromPoint(nameR.left + 10, nameR.top + nameR.height / 2);
            out.nameHit = el && el.className;
            out.nameHref = el && el.getAttribute ? el.getAttribute('href') : null;
            const kitAlt = document.querySelector('.card-link--alt');
            const ar = kitAlt.getBoundingClientRect();
            const el2 = document.elementFromPoint(ar.left + ar.width / 2, ar.top + ar.height / 2);
            out.altHit = el2 && el2.className; out.altHref = el2 && el2.getAttribute ? el2.getAttribute('href') : null;
            return out;
        }""")
        check("selling card: the whole card is clickable (stretched main link covers name/thumb) → Kmong #943630",
              hit["nameHref"] == KM + "943630" and "card-link--main" in (hit["nameHit"] or ""), hit)
        check("kit card: '판매 페이지 ↗' stays separately clickable above the stretched link → kit shop",
              hit["altHref"] == KIT_SHOP and "card-link--alt" in (hit["altHit"] or ""), hit)

        # BGM defaults
        check("bgm: starts OFF — aria-pressed=false, label 'BGM', mini player hidden (frame empty), no iframe, no YouTube script",
              data["bgm"] == {"pressed": "false", "label": "BGM", "hidden": True, "iframe": False, "frameKids": 0, "ytScript": False,
                              "barTitle": "Quiet Afternoon · Playlist", "openHref": PLAYLIST, "openTarget": "_blank", "hasClose": True}, data["bgm"])

        # modal behaviour (non-selling card)
        pg.locator(".card-btn[aria-haspopup='dialog']").nth(0).click()  # 은서의 다국어 놀이터
        pg.wait_for_timeout(450)
        modal_state = pg.evaluate("""() => ({hidden: document.getElementById('modal').hidden, on: document.getElementById('modal').classList.contains('is-on'),
            title: document.getElementById('mTitle').textContent, status: document.getElementById('mStatusText').textContent,
            img: document.getElementById('mImg').getAttribute('src'), imgHidden: document.getElementById('mImg').hidden,
            note: document.getElementById('mNote').textContent, focus: document.activeElement.className, locked: document.body.classList.contains('is-locked')})""")
        check("modal: opens on card click with title/status/image/note + focus on close + body locked",
              (not modal_state["hidden"]) and modal_state["on"] and modal_state["title"] == "은서의 다국어 놀이터" and modal_state["status"] == "직접 사용 중"
              and modal_state["img"] == "assets/shots/multilingual.webp" and not modal_state["imgHidden"] and len(modal_state["note"]) > 10
              and "modal-x" in modal_state["focus"] and modal_state["locked"], modal_state)
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(400)
        check("modal: Esc closes and returns focus to the card",
              pg.evaluate("document.getElementById('modal').hidden") and "card-btn" in pg.evaluate("document.activeElement.className"))

        pg.locator(".card-btn[aria-haspopup='dialog']").nth(2).click()  # 별빛 요정 요가
        pg.wait_for_timeout(450)
        pg.locator(".modal-bg").click(position={"x": 8, "y": 8})
        pg.wait_for_timeout(400)
        check("modal: backdrop click closes", pg.evaluate("document.getElementById('modal').hidden"))

        # full-page screenshot 1440×900
        pg.evaluate("window.scrollTo(0,0)")
        pg.wait_for_timeout(300)
        os.makedirs(DL, exist_ok=True)
        pg.screenshot(path=SHOT_DESKTOP, full_page=True)
        from PIL import Image as _Im
        ds = _Im.open(SHOT_DESKTOP).size
        check("shot: desktop full page saved at downloads/softspot_v3_desktop_1230.png (1440 wide, full height)",
              ds[0] == 1440 and ds[1] > 2500, ds)

        # ------- BGM mini player: click → floating card opens bottom-right with the standard YouTube embed iframe
        MINI_JS = """() => { const b = document.getElementById('bgmToggle'); const m = document.getElementById('bgmMini'); const f = document.getElementById('bgmMiniFrame');
            const fm = f.querySelector('iframe'); const r = m.getBoundingClientRect(); const br = f.getBoundingClientRect(); const fr = fm ? fm.getBoundingClientRect() : null;
            const o = m.querySelector('.bgm-mini-open'); const x = document.querySelector('#bgmMiniClose');
            return {pressed: b.getAttribute('aria-pressed'), label: b.innerText.trim(), cls: b.className, hidden: m.hidden,
                    iframe: !!fm, src: fm ? fm.getAttribute('src') : null, allow: fm ? fm.getAttribute('allow') : null,
                    fullscreen: fm ? fm.hasAttribute('allowfullscreen') : false, nIframes: document.querySelectorAll('iframe').length,
                    title: m.querySelector('.bgm-mini-title').innerText.trim(), openHref: o.getAttribute('href'), openTarget: o.getAttribute('target'), openRel: o.getAttribute('rel'),
                    closeAria: x.getAttribute('aria-label'),
                    box: {left: Math.round(r.left), top: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height), right: Math.round(r.right), bottom: Math.round(r.bottom)},
                    frame: {w: Math.round(br.width), h: Math.round(br.height)}, ifr: fr ? {w: Math.round(fr.width), h: Math.round(fr.height)} : null,
                    vw: window.innerWidth, vh: window.innerHeight, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
                    active: document.activeElement ? document.activeElement.id : null}; }"""
        pg.evaluate("window.scrollTo(0,0)")
        pg.wait_for_timeout(200)
        pg.click("#bgmToggle")
        pg.wait_for_timeout(1200)
        m1 = pg.evaluate(MINI_JS)
        check("bgm: click opens the floating mini player (hidden=false) and button turns ON ('BGM 켜짐', aria-pressed=true, is-on)",
              (not m1["hidden"]) and m1["pressed"] == "true" and m1["label"] == "BGM 켜짐" and "is-on" in m1["cls"], m1)
        check("bgm: immediately inserts exactly one standard youtube-nocookie embed iframe with the agreed src / allow / allowfullscreen",
              m1["iframe"] and m1["nIframes"] == 1 and m1["src"] == EMBED_SRC and m1["allow"] == EMBED_ALLOW and m1["fullscreen"],
              (m1["nIframes"], m1["src"], m1["allow"], m1["fullscreen"]))
        check("bgm: top bar shows 'Quiet Afternoon · Playlist' + ↗ YouTube playlist link (new tab) + × close button ('BGM 닫기')",
              m1["title"] == "Quiet Afternoon · Playlist" and m1["openHref"] == PLAYLIST and m1["openTarget"] == "_blank" and "noopener" in (m1["openRel"] or "")
              and m1["closeAria"] == "BGM 닫기", (m1["title"], m1["openHref"], m1["openTarget"], m1["closeAria"]))
        check("bgm: desktop card ~300px wide at bottom-right, 16:9 iframe (~169px tall), zero horizontal overflow",
              abs(m1["box"]["w"] - 300) <= 2 and abs(m1["frame"]["w"] - 298) <= 2 and abs(m1["frame"]["h"] - m1["frame"]["w"] * 9 / 16) <= 1.5
              and m1["vw"] - m1["box"]["right"] <= 30 and m1["vh"] - m1["box"]["bottom"] <= 30
              and m1["box"]["top"] > m1["vh"] / 2 and m1["box"]["left"] > m1["vw"] / 2 and m1["sw"] <= m1["cw"], m1)
        yt_reqs = [u for u in net if "youtube" in u]
        check("bgm(real): clicking actually requests the YouTube embed (youtube-nocookie.com/embed/videoseries?list=PLAFzZSF_Z9UY…)",
              any("youtube-nocookie.com/embed/videoseries" in u and "list=PLAFzZSF_Z9UY" in u for u in yt_reqs), yt_reqs[:4])
        report["bgm_embed_requests"] = yt_reqs[:12]
        report["desktop_console_after_bgm"] = bucket[:8]
        os.makedirs(os.path.dirname(SHOT_MINI_LOCAL), exist_ok=True)
        pg.screenshot(path=SHOT_MINI_LOCAL)

        # × closes → iframe removed from DOM (sound stops), button OFF, focus returns to BGM
        pg.click("#bgmMiniClose")
        pg.wait_for_timeout(300)
        m2 = pg.evaluate(MINI_JS)
        check("bgm: × closes — iframe removed from DOM (frame empty, 0 iframes), mini hidden, button back OFF ('BGM', aria-pressed=false), focus on BGM",
              m2["hidden"] and not m2["iframe"] and m2["nIframes"] == 0 and m2["pressed"] == "false" and m2["label"] == "BGM"
              and "is-on" not in m2["cls"] and m2["frame"]["w"] == 0 and m2["active"] == "bgmToggle", m2)

        # ♫ BGM toggles: click opens again with a fresh iframe → click again closes
        pg.click("#bgmToggle")
        pg.wait_for_timeout(400)
        m3 = pg.evaluate(MINI_JS)
        check("bgm: pressing ♫ BGM again re-opens the mini player with a fresh iframe (same src, ON)",
              (not m3["hidden"]) and m3["iframe"] and m3["nIframes"] == 1 and m3["src"] == EMBED_SRC and m3["pressed"] == "true" and m3["label"] == "BGM 켜짐", m3)
        pg.click("#bgmToggle")
        pg.wait_for_timeout(300)
        m4 = pg.evaluate(MINI_JS)
        check("bgm: pressing ♫ BGM a second time toggles closed — iframe removed, OFF",
              m4["hidden"] and not m4["iframe"] and m4["nIframes"] == 0 and m4["pressed"] == "false" and m4["label"] == "BGM", m4)
        ctx.close()

        # ============ TABLET 820×1180 overflow
        ctx3 = browser.new_context(viewport={"width": 820, "height": 1180}, device_scale_factor=1)
        pg3 = ctx3.new_page()
        b3, n3 = [], []
        attach(pg3, b3, n3)
        pg3.goto(BASE, wait_until="load")
        pg3.wait_for_timeout(500)
        ov2 = pg3.evaluate(OVERFLOW_JS)
        cols3 = pg3.evaluate("() => getComputedStyle(document.querySelector('.card-grid')).gridTemplateColumns.split(' ').length")
        check("tablet 820: zero horizontal overflow, 3-column cards, no console errors", ov2["sw"] <= ov2["cw"] and cols3 == 3 and not b3, (ov2, cols3, b3[:3]))
        ctx3.close()

        # ============ MOBILE 390×844
        ctx4 = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        pg4 = ctx4.new_page()
        b4, n4 = [], []
        attach(pg4, b4, n4)
        pg4.goto(BASE, wait_until="load", timeout=45000)
        pg4.wait_for_timeout(600)
        scroll_all(pg4)
        imgs4 = pg4.evaluate(IMAGES_JS)
        check("mobile 390: all 20 images loaded, zero console errors", len(imgs4) == 20 and not [i for i in imgs4 if not i["ok"]] and not b4, ([i for i in imgs4 if not i["ok"]][:3], b4[:3]))
        ov4 = pg4.evaluate(OVERFLOW_JS)
        check("mobile 390: zero horizontal overflow", ov4["sw"] <= ov4["cw"], ov4)
        mats = pg4.evaluate("""() => ({
            contactTop: Math.round(document.querySelector('.contact').getBoundingClientRect().top),
            brandBottom: Math.round(document.querySelector('.brand').getBoundingClientRect().bottom),
            cols: getComputedStyle(document.querySelector('.card-grid')).gridTemplateColumns.split(' ').length,
            bgmInside: (() => { const r = document.getElementById('bgmToggle').getBoundingClientRect(); return r.right <= window.innerWidth && r.width > 20; })(),
            linksInside: Array.from(document.querySelectorAll('.card-link,.card-price')).every(b => { const r = b.getBoundingClientRect(); return r.right <= window.innerWidth + 0.5; }),
            tiny: Array.from(document.querySelectorAll('.card-name,.card-line,.card-status,.card-price,.card-link,.sec-side')).filter(e => parseFloat(getComputedStyle(e).fontSize) < 12).length
        })""")
        check("mobile 390: 2-column cards, BGM toggle + price/link rows inside viewport, no text < 12px",
              mats["cols"] == 2 and mats["bgmInside"] and mats["linksInside"] and mats["tiny"] == 0, mats)

        pg4.locator(".card-btn[aria-haspopup='dialog']").nth(2).tap()  # 별빛 요정 요가
        pg4.wait_for_timeout(450)
        mob_modal = pg4.evaluate("""() => { const c = document.getElementById('modalCard').getBoundingClientRect(); return {hidden: document.getElementById('modal').hidden, w: Math.round(c.width), left: Math.round(c.left), right: Math.round(c.right), title: document.getElementById('mTitle').textContent, vw: window.innerWidth}; }""")
        check("mobile 390: modal fits viewport (no horizontal overflow) and opens on tap",
              (not mob_modal["hidden"]) and mob_modal["left"] >= 0 and mob_modal["right"] <= mob_modal["vw"] and mob_modal["title"] == "별빛 요정 요가", mob_modal)
        pg4.evaluate("document.querySelector('.modal-x').click()")
        pg4.wait_for_timeout(400)

        pg4.evaluate("window.scrollTo(0,0)")
        pg4.wait_for_timeout(300)
        pg4.screenshot(path=SHOT_MOBILE, full_page=True)
        ms = _Im.open(SHOT_MOBILE).size
        check("shot: mobile full page saved at downloads/softspot_v3_mobile_1230.png (780px @2x = 390 CSS wide, full height)",
              ms[0] in (390, 780) and ms[1] > 2500, ms)

        # mobile mini player: bottom bar with 12px side margins + safe-area bottom, 16:9 iframe, no horizontal overflow
        pg4.evaluate("window.scrollTo(0,0)")
        pg4.wait_for_timeout(200)
        pg4.tap("#bgmToggle")
        pg4.wait_for_timeout(1200)
        mm = pg4.evaluate(MINI_JS)
        check("mobile 390: mini player opens as a bottom bar (12px side margins, full width, above safe-area bottom), exact iframe src, no overflow",
              (not mm["hidden"]) and mm["pressed"] == "true" and mm["label"] == "BGM 켜짐" and mm["iframe"] and mm["nIframes"] == 1 and mm["src"] == EMBED_SRC
              and abs(mm["box"]["left"] - 12) <= 1 and abs(mm["vw"] - mm["box"]["right"] - 12) <= 1
              and mm["vh"] - 24 <= mm["box"]["bottom"] <= mm["vh"] - 10
              and abs(mm["frame"]["h"] - mm["frame"]["w"] * 9 / 16) <= 1.5 and mm["sw"] <= mm["cw"], mm)
        pg4.screenshot(path="/workspace/tmp/softspot_v3/miniplayer_mobile_local_1230.png")
        pg4.tap("#bgmMiniClose")
        pg4.wait_for_timeout(300)
        mm2 = pg4.evaluate("() => ({hidden: document.getElementById('bgmMini').hidden, iframes: document.querySelectorAll('iframe').length, pressed: document.getElementById('bgmToggle').getAttribute('aria-pressed'), label: document.getElementById('bgmToggle').innerText.trim()})")
        check("mobile 390: × closes — iframe removed, button OFF",
              mm2["hidden"] and mm2["iframes"] == 0 and mm2["pressed"] == "false" and mm2["label"] == "BGM", mm2)
        ctx4.close()

        browser.close()
except Exception as e:
    check("run: verification script completed", False, repr(e))
finally:
    srv.terminate()

total = len(report["checks"])
print(f"\n== {total - report['fail']} / {total} PASS ==")
report["total"] = total
report["passed"] = total - report["fail"]
os.makedirs(os.path.dirname(RESULT_JSON), exist_ok=True)
json.dump(report, open(RESULT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
sys.exit(1 if report["fail"] else 0)
