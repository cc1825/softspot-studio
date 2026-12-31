# -*- coding: utf-8 -*-
# softspot studio — 종류별 쇼룸 v3 · 유튜브 미니 플레이어 로컬 검증 (정적 서버 + Playwright Chromium)
# 실행:
#   export LD_LIBRARY_PATH=/workspace/.libs/deps/lib/x86_64-linux-gnu:/workspace/.libs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu:/workspace/.libs/nspr/usr/lib/x86_64-linux-gnu:/workspace/.libs/nss/usr/lib/x86_64-linux-gnu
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
    # 2026-12-31 15:55~16:00 CST 승인된 신규 5종
    "1025656": ("스케치모음집", 19000),
    "1025725": ("오이일기", 19000),
    "1025810": ("거울모드 댄스 연습", 29000),
    "1025876": ("태극권 연습", 29000),
    "1025979": ("PT STUDIO", 29000),
}
# 새로 링크한 5종 — 카드 제목 → 크몽 gig id (직접 사용 중 상태·가격 표기 없음 유지)
NEW_LINKS = {
    "스케치모음집": "1025656",
    "오이일기": "1025725",
    "K-POP 댄스 연습": "1025810",
    "태극권 연습": "1025876",
    "PT STUDIO": "1025979",
}
SALE_LINKS = {
    "왕초보 엄마표 영어 일주일 완성킷": "943630",
    "이야기 미술관": "1015209",
    "지구 역사 탐험": "1015318",
    "피아노 첫걸음": "1016266",
    "Voyage": "1015056",
    "오늘의 식탁": "1016460",
}
LINKED_N = len(SALE_LINKS) + len(NEW_LINKS)  # 11 / 20
DL = "/workspace/downloads"
SHOT_DESKTOP = os.path.join(DL, "softspot_v3_desktop_1231.png")
SHOT_MOBILE = os.path.join(DL, "softspot_v3_mobile_1231.png")
SHOT_MINI_LOCAL = "/workspace/tmp/softspot_v3/miniplayer_local_1231.png"
SHOT_MODAL_DESKTOP = os.path.join(DL, "softspot_modal_carousel_desktop_1231.png")
SHOT_MODAL_MOBILE = os.path.join(DL, "softspot_modal_carousel_mobile_1231.png")
SHOT_MODAL_NEW_DESKTOP = os.path.join(DL, "softspot_modal_newlink_desktop_1231.png")
SHOT_MODAL_NEW_MOBILE = os.path.join(DL, "softspot_modal_newlink_mobile_1231.png")
from PIL import Image as _Im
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
attrs_src = H.unescape(" ".join(re.findall(r'(?:data-title|data-line|data-note|data-intro|data-features|data-status-label|data-price|aria-label|alt|content)="([^"]*)"', src_html)))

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
check("source: external URLs are only IG · 11 Kmong gigs · kit shop · YouTube playlist link + youtube-nocookie embed src",
      urls_all == allowed, ["\n".join(["missing " + str(set(allowed) - set(urls_all)), "extra " + str(set(urls_all) - set(allowed))])])
check("source: zero github.io / pages.dev / netlify app links (무료 직링크 0)",
      not re.search(r"github\.io|pages\.dev|netlify\.app", src_all))
check("source: child name '은서' 0건 in index.html (titles · descriptions · aria-labels)",
      "은서" not in src_html, src_html.count("은서"))
check("source: only mailto is softspotstudio.kr@gmail.com AND header + footer show the new address (4×)",
      set(re.findall(r"mailto:([^\"'?]+)", src_all)) == {EMAIL} and src_html.count(EMAIL) == 4 and OLD_EMAIL not in src_all,
      (sorted(set(re.findall(r"mailto:([^\"'?]+)", src_all))), src_html.count(EMAIL), OLD_EMAIL in src_all))
check("source: no external CDN / font / script requests in markup",
      not re.search(r"@import|fonts\.googleapis|cdn\.|unpkg|jsdelivr|<script[^>]+src=\"http", src_all))
check("source: no <iframe> / autoplay attribute in initial HTML — BGM iframe is created only on click",
      "<iframe" not in src_html and "autoplay" not in src_html)

hrefs_src = sorted(re.findall(r'<a\b[^>]*?href="([^"]+)"', src_html))
expected_hrefs = sorted(
    ["#kids", "mailto:" + EMAIL, "mailto:" + EMAIL,  # skip link + header mailto
     IG, IG,  # header + footer Instagram
     "#top", "#top",  # brand + footer '맨 위로 ↑'
     PLAYLIST]  # mini player bar 'open in YouTube ↗'
)
check("source: exactly 8 anchors in HTML — skip, header(IG·mailto), footer(IG·mailto·#top), brand(#top), mini player ↗ (Kmong/shop links live in the modal via JS)",
      hrefs_src == expected_hrefs, hrefs_src)

# detail modal data on every card (carousel images · intro · feature bullets · sale link data)
btn_tags = re.findall(r'<button class="card-btn"[^>]*>', src_html, re.S)
imgs_lists = [re.search(r'data-imgs="([^"]+)"', b).group(1).split(',') for b in btn_tags]
check("source: 20 detail buttons; each has 2~4 carousel images, intro (≥40 chars), 3~4 feature bullets",
      len(btn_tags) == 20 and all(2 <= len(l) <= 4 for l in imgs_lists)
      and all(len(re.search(r'data-intro="([^"]+)"', b).group(1)) >= 40 for b in btn_tags)
      and all(3 <= len(re.search(r'data-features="([^"]+)"', b).group(1).split('|')) <= 4 for b in btn_tags),
      [len(l) for l in imgs_lists])
check("source: every card has a quiet '더 보기' foot (20×) — no '크몽에서 보기' / card-link on the grid",
      src_html.count('<span class="card-more">더 보기 <span class="arr" aria-hidden="true">→</span></span>') == 20
      and '크몽에서 보기' not in src_html and 'card-link' not in src_html)
check("source: 6 selling cards carry data-price + data-href(kmong) and data-status=sale; kit also data-shop",
      src_html.count('data-status="sale"') == 6 and len(re.findall(r'data-href="https://kmong\.com/gig/', src_html)) == LINKED_N
      and src_html.count('data-shop="' + KIT_SHOP + '"') == 1 and src_html.count('data-status="use"') == 14
      and len(re.findall(r'data-price="', src_html)) == 6)
# 11/20 카드가 실제 크몽 gig에 연결 — 판매 6 + 신규 5(직접 사용 중 유지, 가격 없음)
_linked = {}
for _t in list(SALE_LINKS) + list(NEW_LINKS):
    _m = re.search(r'<button class="card-btn"[^>]*data-title="' + re.escape(_t) + r'"[^>]*>', src_html, re.S)
    _h = re.search(r'data-href="https://kmong\.com/gig/(\d+)"', _m.group(0)) if _m else None
    _linked[_t] = _h.group(1) if _h else None
check("source: 11/20 cards link to their Kmong gig — 6 selling + 5 newly approved (스케치모음집·오이일기·K-POP 댄스 연습·태극권 연습·PT STUDIO)",
      _linked == {**SALE_LINKS, **NEW_LINKS} and len(set(_linked.values())) == LINKED_N, _linked)
for _t, _gid in NEW_LINKS.items():
    _m = re.search(r'<button class="card-btn"[^>]*data-title="' + re.escape(_t) + r'"[^>]*>', src_html, re.S)
    _tag = _m.group(0) if _m else ""
    check(f"source: new link '{_t}' → {KM}{_gid} · still 직접 사용 중 (no data-price / no card--sale / no data-shop)",
          f'data-href="{KM}{_gid}"' in _tag and 'data-status="use"' in _tag and 'data-status-label="직접 사용 중"' in _tag
          and 'data-price' not in _tag and 'data-shop' not in _tag,
          _tag[:240])

# tone guards — strong sales words must be gone
for w in ["지금 구매", "구매하기", "특가", "놓치지", "할인", "세일", "한정", "마감", "최저가", "베스트", "인기", "지금 바로", "무자극", "힐링", "sale", "BEST", "HOT"]:
    check(f"tone guard: no '{w}'", w not in visible_src and w not in attrs_src)

# brief copy
for s in ["필요해서 직접 만들고,", "혹시 쓰실 분 있을까 싶어", "열어 둔 도구들",
          "Comfort for Every Sense.", "만든 것 20 · 2026년 12월",
          "아이 · 배움", "나 · 배움", "여행 · 생활", "놀이 · 취미",
          "아이와 함께 쓰는 아홉 가지", "매일 조금씩, 나를 위한 세 가지", "여행과 일상의 다섯 가지", "놀고 쉬는 세 가지",
          "Voyage", "왕초보 엄마표 영어 일주일 완성킷", "29,000원~", "더 보기", "판매 중", "판매 페이지", "39,000원~", "19,000원~", "14,900원~",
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
check("titles: card names are 'Voyage' and '왕초보 엄마표 영어 일주일 완성킷', no 《》 in any card-name",
      '<span class="card-name">Voyage</span>' in src_html and '<span class="card-name">왕초보 엄마표 영어 일주일 완성킷</span>' in src_html
      and not any(("《" in n or "》" in n) for n in re.findall(r'<span class="card-name">([^<]+)</span>', src_html)))

# removed items must be gone
for gone in ["보이지 않는 구조를 보다", "结构透镜", "Structure Lens", "EP Quiet Afternoon", "Kayla Kang — mywork",
             "열어 둔 것", "만들어 둔 것들", "출간 준비 중"]:
    check(f"removed: no '{gone}'", gone not in visible_src and gone not in attrs_src)

# assets exist
refs = set(re.findall(r'(?:src|href)="(assets/[^"]+)"', src_html))
for _l in re.findall(r'data-imgs="([^"]+)"', src_html):
    refs |= set(_l.split(','))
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
        "왕초보 엄마표 영어 일주일 완성킷", "이야기 미술관", "지구 역사 탐험", "피아노 첫걸음",
        "다국어 놀이터", "스케치모음집", "별빛 요정 요가", "포켓몬 스티커북", "La Galerie de Candy"]),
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
                    const main = null;
                    const alt = null;
                    const st = c.querySelector('.card-foot .card-status');
                    const more = c.querySelector('.card-more');
                    return {
                        sale: c.classList.contains('card--sale'),
                        title: c.querySelector('.card-name').innerText.trim(),
                        line: c.querySelector('.card-line').innerText.trim(),
                        price: c.querySelector('.card-price') ? c.querySelector('.card-price').innerText.trim() : null,
                        moreText: more ? more.innerText.replace(/\\s+/g,' ').trim() : null,
                        href: btn.dataset.href || null,
                        shop: btn.dataset.shop || null,
                        dataPrice: btn.dataset.price || null,
                        statusLabelAttr: btn.dataset.statusLabel || null,
                        imgs: (btn.dataset.imgs || '').split(',').filter(Boolean),
                        intro: btn.dataset.intro || null,
                        feats: (btn.dataset.features || '').split('|').filter(Boolean),
                        status: st ? st.innerText.trim() : null,
                        statusCls: st ? st.className : null,
                        img: c.querySelector('.card-thumb img') ? c.querySelector('.card-thumb img').getAttribute('src') : null,
                        hasDialog: btn.hasAttribute('aria-haspopup'),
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
              ["왕초보 엄마표 영어 일주일 완성킷", "이야기 미술관", "지구 역사 탐험", "피아노 첫걸음", "Voyage", "오늘의 식탁"],
              [c["title"] for c in sale])
        sale_expect = {
            "왕초보 엄마표 영어 일주일 완성킷": ("14,900원~", KM + "943630", KIT_SHOP),
            "이야기 미술관": ("39,000원~", KM + "1015209", None),
            "지구 역사 탐험": ("29,000원~", KM + "1015318", None),
            "피아노 첫걸음": ("29,000원~", KM + "1016266", None),
            "Voyage": ("29,000원~", KM + "1015056", None),
            "오늘의 식탁": ("19,000원~", KM + "1016460", None),
        }
        sale_ok = True
        for c in sale:
            pr, href, shop = sale_expect[c["title"]]
            ok = (c["price"] == pr and c["dataPrice"] == pr and c["href"] == href and c["shop"] == shop
                  and c["statusLabelAttr"] == "판매 중" and c["hasDialog"] and c["anchors"] == 0
                  and (c["moreText"] or "").startswith("더 보기"))
            sale_ok = sale_ok and ok
        check("selling cards: price on card + data-href(kmong) + data-shop(kit) + '더 보기' foot; no anchors",
              sale_ok, [(c["title"], c["price"], c["href"], c["shop"]) for c in sale])

        check("non-selling cards: 14 buttons → detail modal (no anchors, no price, status + intro + 3~4 features)",
              len(use) == 14 and all(c["hasDialog"] and c["anchors"] == 0 and c["price"] is None and c["status"] == "직접 사용 중"
                                     and c["intro"] and len(c["intro"]) >= 40 and 3 <= len(c["feats"]) <= 4 for c in use),
              [(c["title"], c["anchors"], c["price"]) for c in use if not c["hasDialog"] or c["anchors"] or c["price"] or c["status"] != "직접 사용 중"])
        check("all 20 cards: '더 보기' foot + aria-haspopup dialog + 2~4 carousel images + intro + feature bullets",
              len(all_cards) == 20 and all(c["hasDialog"] and (c["moreText"] or "").startswith("더 보기") and 2 <= len(c["imgs"]) <= 4
                                           and c["intro"] and len(c["intro"]) >= 40 and 3 <= len(c["feats"]) <= 4 for c in all_cards),
              [(c["title"], len(c["imgs"]), len(c["feats"])) for c in all_cards])
        st_count = {}
        for c in use:
            st_count[c["status"]] = st_count.get(c["status"], 0) + 1
        check("non-selling status labels: all 14 직접 사용 중 (스케치모음집·오이일기·K-POP 댄스 연습 포함) — 0 준비 중, every status uses is-use",
              st_count == {"직접 사용 중": 14} and all("is-use" in (c["statusCls"] or "") for c in use)
              and all(t in [x["title"] for x in use] for t in ["스케치모음집", "오이일기", "K-POP 댄스 연습"]), st_count)
        sticker = [c for c in use if c["title"] == "포켓몬 스티커북"][0]
        check("포켓몬 스티커북: only the quiet '직접 사용 중' label — no link, no price, no Kmong, no pages.dev",
              sticker["status"] == "직접 사용 중" and sticker["anchors"] == 0 and sticker["price"] is None and "is-use" in sticker["statusCls"]
              and sticker["href"] is None and sticker["shop"] is None and "스티커" in sticker["line"], sticker["title"])
        check("one-line descriptions all short (≤ 20 chars without spaces) and PT STUDIO line = '근막 운동 · 신체 해부 애니메이션 PT 코치'",
              all(5 < len(c["line"].replace(" ", "")) <= 20 for c in all_cards)
              and [c["line"] for c in all_cards if c["title"] == "PT STUDIO"] == ["근막 운동 · 신체 해부 애니메이션 PT 코치"]
              and "노션" not in src_all
              and 'data-title="PT STUDIO" data-line="근막 운동 · 신체 해부 애니메이션 PT 코치"' in src_html,
              [(c["line"], len(c["line"].replace(" ", ""))) for c in all_cards if not 5 < len(c["line"].replace(" ", "")) <= 20])

        hrefs = data["allA"]
        allowed_dom = (IG, KIT_SHOP, PLAYLIST) + tuple(KM + g for g in KMONG)
        bad = [h for h in hrefs if h.startswith("http") and h not in allowed_dom]
        check("links: no free app/github.io/pages.dev links anywhere; only IG · 11 Kmong · kit shop · playlist", not bad, bad)
        check("links: no card contains an anchor (external links only inside the modal, set on open)", all(c["anchors"] == 0 for c in all_cards))

        imgs = pg.evaluate(IMAGES_JS)
        broken = [i for i in imgs if not i["ok"]]
        check(f"images: all {len(imgs)} <img> loaded (20 card thumbnails) — 0 broken", len(imgs) == 20 and not broken, (len(imgs), broken[:5]))

        fonts = pg.evaluate("() => ({ kr: document.fonts.check('16px \"Noto Sans KR\"'), q: document.fonts.check('16px Quicksand'), c: document.fonts.check('italic 16px Cormorant'), n: document.fonts.size })")
        check("fonts: self-hosted Quicksand / Noto Sans KR / Cormorant loaded", fonts["kr"] and fonts["q"] and fonts["c"] and fonts["n"] >= 3, fonts)

        ov = pg.evaluate(OVERFLOW_JS)
        check("desktop 1440: zero horizontal overflow", ov["sw"] <= ov["cw"], ov)

        check("tone: no '크몽에서 보기' link text left on the page (replaced by '더 보기')", "크몽에서 보기" not in src_all)

        # BGM defaults
        check("bgm: starts OFF — aria-pressed=false, label 'BGM', mini player hidden (frame empty), no iframe, no YouTube script",
              data["bgm"] == {"pressed": "false", "label": "BGM", "hidden": True, "iframe": False, "frameKids": 0, "ytScript": False,
                              "barTitle": "Quiet Afternoon · Playlist", "openHref": PLAYLIST, "openTarget": "_blank", "hasClose": True}, data["bgm"])

        # ---------- DETAIL MODAL — every one of the 20 cards opens the carousel modal
        MODAL_JS = """() => {
            const m = document.getElementById('modal');
            const slides = Array.from(document.querySelectorAll('#mTrack .carousel-slide img'));
            const dots = Array.from(document.querySelectorAll('#mDots .carousel-dot'));
            const tr = document.getElementById('mTrack');
            const hrefEl = document.getElementById('mHref'); const shopEl = document.getElementById('mShop');
            return {
                hidden: m.hidden, on: m.classList.contains('is-on'),
                title: document.getElementById('mTitle').textContent,
                line: document.getElementById('mLine').textContent,
                intro: document.getElementById('mIntro').textContent,
                feats: Array.from(document.querySelectorAll('#mFeats li')).map(li => li.textContent),
                status: document.getElementById('mStatusText').textContent, statusCls: document.getElementById('mStatus').className,
                price: document.getElementById('mPrice').textContent, priceHidden: document.getElementById('mPrice').hidden,
                actionHidden: document.getElementById('mAction').hidden,
                href: hrefEl.getAttribute('href'), hrefHidden: hrefEl.hidden, hrefText: hrefEl.innerText.replace(/\\s+/g,' ').trim(),
                hrefTarget: hrefEl.getAttribute('target'), hrefRel: hrefEl.getAttribute('rel'), hrefAria: hrefEl.getAttribute('aria-label'),
                shop: shopEl.getAttribute('href'), shopHidden: shopEl.hidden, shopText: shopEl.innerText.replace(/\\s+/g,' ').trim(), shopAria: shopEl.getAttribute('aria-label'),
                n: slides.length, dots: dots.length,
                srcs: slides.map(i => i.getAttribute('src')),
                loaded: slides.filter(i => i.complete && i.naturalWidth > 0).length,
                counter: document.getElementById('mCount').textContent, countHidden: document.getElementById('mCount').hidden,
                prevHidden: document.getElementById('mPrev').hidden, nextHidden: document.getElementById('mNext').hidden,
                prevDisabled: document.getElementById('mPrev').disabled, nextDisabled: document.getElementById('mNext').disabled,
                activeDot: dots.findIndex(d => d.classList.contains('is-on')),
                snap: getComputedStyle(tr).scrollSnapType, overflowX: getComputedStyle(tr).overflowX,
                scrollLeft: Math.round(tr.scrollLeft), scrollWidth: tr.scrollWidth, clientWidth: tr.clientWidth,
                focus: document.activeElement.className, locked: document.body.classList.contains('is-locked'),
                mediaRatio: (() => { const m = document.querySelector('.modal-media').getBoundingClientRect(); const c = document.querySelector('.carousel').getBoundingClientRect(); const s = document.querySelector('.carousel-slide').getBoundingClientRect(); const card = document.getElementById('modalCard').getBoundingClientRect(); const act = document.getElementById('mAction').getBoundingClientRect(); const dots = document.getElementById('mDots').getBoundingClientRect(); const hb = hrefEl.hidden ? null : hrefEl.getBoundingClientRect(); const body = document.querySelector('.modal-body'); const cols = getComputedStyle(document.getElementById('modalCard')).gridTemplateColumns.split(' ').length; return {mediaW: Math.round(m.width), mediaH: Math.round(m.height), carW: Math.round(c.width), carH: Math.round(c.height), slideW: Math.round(s.width), slideH: Math.round(s.height), vh: window.innerHeight, vw: window.innerWidth, cardH: Math.round(card.height), cardW: Math.round(card.width), cardTop: Math.round(card.top), cardBottom: Math.round(card.bottom), cardLeft: Math.round(card.left), cardRight: Math.round(card.right), mediaTop: Math.round(m.top), mediaLeft: Math.round(m.left), mediaBottom: Math.round(m.bottom), actTop: Math.round(act.top), actBottom: Math.round(act.bottom), actLeft: Math.round(act.left), dotsTop: Math.round(dots.top), dotsBottom: Math.round(dots.bottom), dotsLeft: Math.round(dots.left), dotsRight: Math.round(dots.right), btnBottom: hb ? Math.round(hb.bottom) : null, btnRight: hb ? Math.round(hb.right) : null, cardScroll: document.getElementById('modalCard').scrollHeight, cardClient: document.getElementById('modalCard').clientHeight, bodyScroll: body.scrollHeight, bodyClient: body.clientHeight, cols: cols}; })(),
            };
        }"""

        def wait_modal_images(pg):
            pg.evaluate("""async () => { await Promise.all(Array.from(document.querySelectorAll('#mTrack img')).map(i => i.complete ? 0 : new Promise(r => { i.onload = r; i.onerror = r; }))); }""")

        all_modal_ok = True
        modal_fail = []
        for idx, c in enumerate(all_cards):
            pg.locator(".card-btn").nth(idx).click()
            pg.wait_for_timeout(320)
            wait_modal_images(pg)
            st = pg.evaluate(MODAL_JS)
            ok = ((not st["hidden"]) and st["on"] and st["title"] == c["title"] and st["line"] == c["line"]
                  and len(st["intro"]) >= 40 and st["feats"] == c["feats"]
                  and st["n"] == len(c["imgs"]) and st["dots"] == len(c["imgs"]) and st["loaded"] == st["n"]
                  and st["srcs"] == c["imgs"] and st["counter"] == f"1 / {st['n']}" and st["activeDot"] == 0
                  and st["prevDisabled"] and st["nextDisabled"] == (st["n"] <= 1)
                  and st["snap"].startswith("x") and st["overflowX"] == "auto"
                  and abs(st["scrollWidth"] - st["clientWidth"] * st["n"]) <= 2 and st["scrollLeft"] == 0
                  and "modal-x" in st["focus"] and st["locked"]
                  and st["mediaRatio"]["cols"] == 2
                  and abs(st["mediaRatio"]["carW"] / st["mediaRatio"]["carH"] - 1.6) < 0.03
                  and abs(st["mediaRatio"]["carW"] - st["mediaRatio"]["mediaW"]) <= 1
                  and abs(st["mediaRatio"]["slideW"] - st["mediaRatio"]["carW"]) <= 1
                  and abs(st["mediaRatio"]["slideH"] - st["mediaRatio"]["carH"]) <= 1
                  and abs(st["mediaRatio"]["mediaLeft"] - st["mediaRatio"]["cardLeft"]) <= 1
                  and abs(st["mediaRatio"]["mediaTop"] - st["mediaRatio"]["cardTop"]) <= 1
                  and abs(st["mediaRatio"]["mediaBottom"] - st["mediaRatio"]["cardBottom"]) <= 1
                  and st["mediaRatio"]["cardTop"] >= 0 and st["mediaRatio"]["cardBottom"] <= st["mediaRatio"]["vh"]
                  and st["mediaRatio"]["cardLeft"] >= 0 and st["mediaRatio"]["cardRight"] <= st["mediaRatio"]["vw"]
                  and st["mediaRatio"]["cardScroll"] <= st["mediaRatio"]["cardClient"] + 1
                  and st["mediaRatio"]["bodyScroll"] <= st["mediaRatio"]["bodyClient"] + 1
                  and st["mediaRatio"]["carH"] <= round(st["mediaRatio"]["vh"] * 0.5) + 1)
            if c["sale"]:
                ok = ok and st["status"] == "판매 중" and "is-sale" in st["statusCls"] and (not st["actionHidden"]) and (not st["hrefHidden"])
            elif c["href"]:
                # 2026-12-31 신규 5종: 직접 사용 중 유지 + 모달 더 보기 ↗ (가격 없음)
                ok = ok and st["status"] == "직접 사용 중" and "is-use" in st["statusCls"] and (not st["actionHidden"]) and (not st["hrefHidden"])
                ok = ok and st["priceHidden"] and st["price"] == "" and st["shopHidden"] and st["shop"] is None
            else:
                ok = ok and st["status"] == "직접 사용 중" and "is-use" in st["statusCls"] and st["actionHidden"] and st["hrefHidden"] and st["shopHidden"]
                ok = ok and st["href"] is None and st["shop"] is None and st["priceHidden"] and st["price"] == ""
            if c["sale"] or c["href"]:
                ok = ok and st["href"] == c["href"] and st["hrefTarget"] == "_blank" and "noopener" in (st["hrefRel"] or "")
                ok = ok and st["hrefText"] == "더 보기 ↗" and "크몽 상품 페이지" in (st["hrefAria"] or "")
                # 데스크톱 수정 확인: 액션 줄과 더 보기 버튼이 카드/뷰포트 안에 온전히 보이고, 캐러셀 점과 겹치지 않는다
                ok = ok and st["mediaRatio"]["actBottom"] <= st["mediaRatio"]["cardBottom"] + 0.5 and st["mediaRatio"]["actTop"] >= st["mediaRatio"]["cardTop"]
                ok = ok and st["mediaRatio"]["btnBottom"] <= st["mediaRatio"]["cardBottom"] + 0.5 and st["mediaRatio"]["btnRight"] <= st["mediaRatio"]["cardRight"] + 0.5
                ok = ok and st["mediaRatio"]["btnBottom"] <= st["mediaRatio"]["vh"]
                ok = ok and not (st["mediaRatio"]["dotsRight"] > st["mediaRatio"]["actLeft"] and st["mediaRatio"]["dotsBottom"] > st["mediaRatio"]["actTop"] and st["mediaRatio"]["dotsTop"] < st["mediaRatio"]["actBottom"])
                if c["sale"]:
                    ok = ok and (not st["priceHidden"]) and st["price"] == c["price"]
            if c["sale"]:
                if c["shop"]:
                    ok = ok and (not st["shopHidden"]) and st["shop"] == c["shop"] and st["shopText"] == "판매 페이지 ↗" and "판매 페이지" in (st["shopAria"] or "")
                else:
                    ok = ok and st["shopHidden"] and st["shop"] is None
            if not ok:
                all_modal_ok = False
                modal_fail.append((c["title"], st))
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(300)
        check("modal(carousel): all 20 cards open the detail modal — title/line/intro/features/status, 2~4 slides all loaded from slide 1 (scrollLeft 0), 1/N counter, dots, desktop 2-column — 16:10 media fills the left column, card fits 1440×900 with no clipping/scroll, scroll-snap x, focus on close, body locked", all_modal_ok, modal_fail[:1])
        check("modal(carousel): 11 linked cards show '더 보기 ↗'(kmong, new tab, aria-label) fully inside the card — 6 selling (+ price, kit also '판매 페이지 ↗') + 5 new directly-used cards (no price); the other 9 use cards hide the action row", all_modal_ok, [x[0] for x in modal_fail][:5])

        # arrows · dots · keyboard on a 4-image card (index 2 = 지구 역사 탐험)
        pg.locator(".card-btn").nth(2).click()
        pg.wait_for_timeout(400)
        wait_modal_images(pg)
        pg.click("#mNext")
        pg.wait_for_timeout(550)
        s1 = pg.evaluate(MODAL_JS)
        check("carousel: next arrow → slide 2/4 (counter '2 / 4', active dot 1, scrollLeft = 1 slide width, prev enabled)",
              s1["counter"] == "2 / 4" and s1["activeDot"] == 1 and abs(s1["scrollLeft"] - s1["clientWidth"]) <= 1 and (not s1["prevDisabled"]), (s1["counter"], s1["activeDot"], s1["scrollLeft"], s1["clientWidth"]))
        pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(550)
        s2 = pg.evaluate(MODAL_JS)
        check("carousel: keyboard ArrowRight → 3/4", s2["counter"] == "3 / 4" and s2["activeDot"] == 2, s2["counter"])
        pg.keyboard.press("ArrowLeft")
        pg.wait_for_timeout(550)
        s3 = pg.evaluate(MODAL_JS)
        check("carousel: keyboard ArrowLeft → back to 2/4", s3["counter"] == "2 / 4" and s3["activeDot"] == 1, s3["counter"])
        pg.locator("#mDots .carousel-dot").nth(3).click()
        pg.wait_for_timeout(550)
        s4 = pg.evaluate(MODAL_JS)
        check("carousel: last dot → 4/4 with next arrow disabled",
              s4["counter"] == "4 / 4" and s4["activeDot"] == 3 and s4["nextDisabled"], (s4["counter"], s4["activeDot"], s4["nextDisabled"]))
        pg.click("#mPrev")
        pg.wait_for_timeout(550)
        s5 = pg.evaluate(MODAL_JS)
        check("carousel: prev arrow → 3/4", s5["counter"] == "3 / 4" and s5["activeDot"] == 2, s5["counter"])
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(300)

        # desktop screenshot: 이야기 미술관 modal (carousel slide 1)
        pg.locator(".card-btn").nth(1).click()
        pg.wait_for_timeout(500)
        wait_modal_images(pg)
        pg.screenshot(path=SHOT_MODAL_DESKTOP)
        md = _Im.open(SHOT_MODAL_DESKTOP).size
        check("shot: desktop modal (이야기 미술관 carousel) saved at downloads/softspot_modal_carousel_desktop_1231.png (1440×900)", md == (1440, 900), md)
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(400)
        # desktop screenshot: newly linked card modal — 스케치모음집 (더 보기 ↗)
        pg.locator(".card-btn").nth(5).click()
        pg.wait_for_timeout(500)
        wait_modal_images(pg)
        new_st = pg.evaluate(MODAL_JS)
        check("desktop modal: 스케치모음집 (new link) shows '더 보기 ↗' → kmong 1025656, 직접 사용 중, no price — action row fully visible at 1440×900",
              new_st["title"] == "스케치모음집" and new_st["status"] == "직접 사용 중" and new_st["href"] == KM + "1025656"
              and new_st["hrefText"] == "더 보기 ↗" and (not new_st["hrefHidden"]) and new_st["priceHidden"] and new_st["price"] == ""
              and new_st["mediaRatio"]["actBottom"] <= new_st["mediaRatio"]["cardBottom"] + 0.5
              and new_st["mediaRatio"]["btnBottom"] <= new_st["mediaRatio"]["cardBottom"] + 0.5,
              {k: new_st[k] for k in ("title", "status", "href", "hrefText", "price", "priceHidden", "hrefHidden")})
        pg.screenshot(path=SHOT_MODAL_NEW_DESKTOP)
        nd = _Im.open(SHOT_MODAL_NEW_DESKTOP).size
        check("shot: desktop new-link modal (스케치모음집 · 더 보기 ↗) saved at downloads/softspot_modal_newlink_desktop_1231.png (1440×900)", nd == (1440, 900), nd)
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(400)
        check("modal: Esc closes and returns focus to the card",
              pg.evaluate("document.getElementById('modal').hidden") and "card-btn" in pg.evaluate("document.activeElement.className"))
        pg.locator(".card-btn").nth(6).click()  # 별빛 요정 요가
        pg.wait_for_timeout(400)
        pg.locator(".modal-bg").click(position={"x": 8, "y": 8})
        pg.wait_for_timeout(400)
        check("modal: backdrop click closes", pg.evaluate("document.getElementById('modal').hidden"))

        # full-page screenshot 1440×900
        pg.evaluate("window.scrollTo(0,0)")
        pg.wait_for_timeout(300)
        os.makedirs(DL, exist_ok=True)
        pg.screenshot(path=SHOT_DESKTOP, full_page=True)
        ds = _Im.open(SHOT_DESKTOP).size
        check("shot: desktop full page saved at downloads/softspot_v3_desktop_1231.png (1440 wide, full height)",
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

        # ============ SHORT DESKTOP 1280×620 (laptop browser inner height) — modal fits, action row not clipped
        ctxS = browser.new_context(viewport={"width": 1280, "height": 620}, device_scale_factor=1)
        pgS = ctxS.new_page()
        bS, nS = [], []
        attach(pgS, bS, nS)
        pgS.goto(BASE, wait_until="load", timeout=45000)
        pgS.wait_for_timeout(500)
        short_ok, short_rows = True, []
        for idx in (0, 1, 5, 14, 17):
            pgS.locator(".card-btn").nth(idx).click()
            pgS.wait_for_timeout(420)
            wait_modal_images(pgS)
            sst = pgS.evaluate(MODAL_JS)
            mr = sst["mediaRatio"]
            row_ok = (mr["cols"] == 2 and mr["cardTop"] >= 0 and mr["cardBottom"] <= mr["vh"]
                      and mr["cardScroll"] <= mr["cardClient"] + 1 and mr["bodyScroll"] <= mr["bodyClient"] + 1
                      and (sst["actionHidden"] or (mr["actBottom"] <= mr["cardBottom"] + 0.5 and mr["btnBottom"] <= mr["cardBottom"] + 0.5 and mr["btnBottom"] <= mr["vh"])))
            short_rows.append((sst["title"], row_ok, mr["cardH"], mr["cardTop"], mr["cardBottom"], mr["btnBottom"], mr["bodyScroll"], mr["bodyClient"]))
            short_ok = short_ok and row_ok
            pgS.keyboard.press("Escape")
            pgS.wait_for_timeout(320)
        check("desktop 1280×620 (short laptop viewport): sampled modals stay 2-col — card fits viewport, no clipped content or inner scroll, '더 보기 ↗' fully visible", short_ok and not bS, short_rows)
        ctxS.close()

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
            linksInside: Array.from(document.querySelectorAll('.card-more,.card-price')).every(b => { const r = b.getBoundingClientRect(); return r.right <= window.innerWidth + 0.5; }),
            tiny: Array.from(document.querySelectorAll('.card-name,.card-line,.card-status,.card-price,.card-more,.sec-side')).filter(e => parseFloat(getComputedStyle(e).fontSize) < 12).length
        })""")
        check("mobile 390: 2-column cards, BGM toggle + price/더 보기 rows inside viewport, no text < 12px",
              mats["cols"] == 2 and mats["bgmInside"] and mats["linksInside"] and mats["tiny"] == 0, mats)

        pg4.locator(".card-btn[aria-haspopup='dialog']").nth(6).tap()  # 별빛 요정 요가 (4 slides)
        pg4.wait_for_timeout(500)
        mob_modal = pg4.evaluate("""() => { const c = document.getElementById('modalCard').getBoundingClientRect(); const tr = document.getElementById('mTrack');
            return {hidden: document.getElementById('modal').hidden, w: Math.round(c.width), left: Math.round(c.left), right: Math.round(c.right), title: document.getElementById('mTitle').textContent, vw: window.innerWidth,
                    n: tr.children.length, counter: document.getElementById('mCount').textContent, dots: document.querySelectorAll('#mDots .carousel-dot').length,
                    snap: getComputedStyle(tr).scrollSnapType, loaded: Array.from(document.querySelectorAll('#mTrack img')).filter(i => i.complete && i.naturalWidth > 0).length,
                    sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth}; }""")
        check("mobile 390: modal fits viewport, opens on tap with 4-slide carousel all loaded (1 / 4, 4 dots, scroll-snap x, no page overflow)",
              (not mob_modal["hidden"]) and mob_modal["left"] >= 0 and mob_modal["right"] <= mob_modal["vw"] and mob_modal["title"] == "별빛 요정 요가"
              and mob_modal["n"] == 4 and mob_modal["counter"] == "1 / 4" and mob_modal["dots"] == 4 and mob_modal["snap"].startswith("x")
              and mob_modal["loaded"] == 4 and mob_modal["sw"] <= mob_modal["cw"], mob_modal)
        pg4.evaluate("(() => { const tr = document.getElementById('mTrack'); tr.scrollTo({left: tr.clientWidth, behavior: 'instant'}); })()")
        pg4.wait_for_timeout(500)
        mob_car2 = pg4.evaluate("() => ({counter: document.getElementById('mCount').textContent, dot: Array.from(document.querySelectorAll('#mDots .carousel-dot')).findIndex(d => d.classList.contains('is-on')), sl: Math.round(document.getElementById('mTrack').scrollLeft), cw: document.getElementById('mTrack').clientWidth})")
        check("mobile 390: swipe/scroll to the next slide → counter '2 / 4' and active dot 1", mob_car2["counter"] == "2 / 4" and mob_car2["dot"] == 1, mob_car2)
        pg4.evaluate("(() => { const tr = document.getElementById('mTrack'); tr.scrollTo({left: 0, behavior: 'instant'}); })()")
        pg4.wait_for_timeout(600)
        pg4.screenshot(path=SHOT_MODAL_MOBILE)
        mm_size = _Im.open(SHOT_MODAL_MOBILE).size
        check("shot: mobile modal (carousel) saved at downloads/softspot_modal_carousel_mobile_1231.png (780×1688 @2x)", mm_size == (780, 1688), mm_size)
        pg4.evaluate("document.querySelector('.modal-x').click()")
        pg4.wait_for_timeout(400)
        # mobile: newly linked card modal — 오이일기 (더 보기 ↗)
        pg4.locator(".card-btn[aria-haspopup='dialog']").nth(14).tap()
        pg4.wait_for_timeout(500)
        mob_new = pg4.evaluate(MODAL_JS)
        check("mobile 390: 오이일기 modal shows 직접 사용 중 + '더 보기 ↗' → kmong 1025725 (no price), button inside viewport",
              mob_new["title"] == "오이일기" and mob_new["status"] == "직접 사용 중" and mob_new["href"] == KM + "1025725"
              and mob_new["hrefText"] == "더 보기 ↗" and (not mob_new["hrefHidden"]) and mob_new["priceHidden"]
              and mob_new["mediaRatio"]["btnBottom"] <= mob_new["mediaRatio"]["vh"],
              {k: mob_new[k] for k in ("title", "status", "href", "hrefText", "priceHidden")})
        pg4.screenshot(path=SHOT_MODAL_NEW_MOBILE)
        nm_size = _Im.open(SHOT_MODAL_NEW_MOBILE).size
        check("shot: mobile new-link modal (오이일기 · 더 보기 ↗) saved at downloads/softspot_modal_newlink_mobile_1231.png (780×1688 @2x)", nm_size == (780, 1688), nm_size)
        pg4.evaluate("document.querySelector('.modal-x').click()")
        pg4.wait_for_timeout(400)

        pg4.evaluate("window.scrollTo(0,0)")
        pg4.wait_for_timeout(300)
        pg4.screenshot(path=SHOT_MOBILE, full_page=True)
        ms = _Im.open(SHOT_MOBILE).size
        check("shot: mobile full page saved at downloads/softspot_v3_mobile_1231.png (780px @2x = 390 CSS wide, full height)",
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
