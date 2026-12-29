/* softspot studio — storefront behaviour
   KR/EN toggle · category shelves · detail sheet · email copy + toast
   No dependencies, no network calls. */
(function () {
  "use strict";

  var CATALOG = window.SOFTSPOT_CATALOG;
  var ITEMS = CATALOG.items;
  var SHELVES = CATALOG.shelves;
  var EMAIL = "kaylakang2323@gmail.com";
  var STORE_KEY = "softspot.lang";

  var CAT_LABEL = { kids: "BABY / KIDS", living: "LIVING", play: "PLAY / MEDIA" };

  var STATUS = {
    live:   { ko: "판매 중",     en: "On sale" },
    review: { ko: "크몽 심사 중", en: "In Kmong review" },
    soon:   { ko: "판매 준비 중", en: "Coming soon" }
  };

  var I18N = {
    ko: {
      "meta.title": "softspot studio — Comfort for Every Sense.",
      "meta.desc": "모든 감각과 일상에 편안함을 더하는 디지털 도구들. 이야기 미술관, 피아노 첫걸음, 오늘의 식탁, 《Voyage》까지 — softspot studio가 직접 만들고 다듬은 16개의 작은 웹 도구.",
      "skip": "본문으로 건너뛰기",
      "brand.aria": "softspot studio — 처음으로",
      "nav.store": "스토어",
      "nav.pass": "패스",
      "nav.about": "소개",
      "nav.contact": "문의",
      "hero.kicker": "softspot studio — Digital Goods",
      "hero.sub": "모든 감각과 일상에 편안함을 더하는 디지털 도구들.",
      "hero.intro": "유난스럽지 않고 오래 쓰기 좋은 웹 도구를 직접 만듭니다. 아이의 미술관과 피아노, 우리 집 식탁과 여행책까지 — 하나씩, 천천히 다듬었습니다.",
      "hero.cta": "디지털 도구 둘러보기",
      "hero.cta2": "만드는 이유",
      "hero.attitude": "— 겉은 담백하게, 안에는 위트와 개성을.",
      "hero.index2": "도구 16 · 진열대 3 · 2026년 12월",
      "wall.museum": "이야기 미술관",
      "wall.voyage": "《Voyage》",
      "wall.table": "오늘의 식탁",
      "wall.yoga": "별빛 요정 요가",
      "wall.kpop": "K-POP 댄스 연습",
      "wall.piano": "피아노 첫걸음",
      "store.title": "작은 도구들, 한 자리에.",
      "store.note": "카드를 누르면 크게 보고, 담긴 것과 가격, 문의 방법을 확인할 수 있어요.",
      "store.filterAria": "카테고리 필터",
      "card.more": "자세히 보기",
      "shelf.items": "개",
      "pass.title": "하나씩 골라도,<br>한 번에 담아도.",
      "pass.body": "지금은 필요한 도구만 단건으로. 모든 도구를 한 번에 담는 《softspot 올인원 디지털 패스》는 준비 중이에요.",
      "pass.cta": "패스 문의하기",
      "pass.soon": "준비 중",
      "pass.t1label": "단건 구매",
      "pass.t1val": "필요한 것만 골라서",
      "pass.t1price": "14,900원~",
      "pass.t2label": "올인원 디지털 패스",
      "pass.t2val": "16개 도구 전부, 한 번에",
      "pass.t2price": "준비 중",
      "about.title": "편안함은 포기가 아니라,<br>나에게 맞는 것을 고르는 감각.",
      "about.p1": "softspot은 모든 감각과 일상에 편안함을 더하는 라이프스타일 브랜드입니다. 유행이나 남의 시선보다 자기 기준을 중요하게 여기는 Comfortable Individualists — 꾸미는 데 많은 에너지를 쓰지 않아도 자기다운 것이 좋은 분들을 위해 만들었습니다.",
      "about.p2": "이 선반 위의 도구들도 같은 마음으로 만들었습니다. 아이가 자기 전에 따라 하는 요가, 아침에 여는 피아노, 우리 집 식탁, 여행에서 돌아온 사진들. 직접 쓰다 보니 불필요한 것을 덜고 편한 것만 남았습니다.",
      "about.sign": "Curated & built by Kayla Kang — 기획부터 코드까지, 한 사람이.",
      "about.rulesLabel": "Three quiet rules",
      "about.r1": "과장도, 재촉도, 죄책감도 없이.",
      "about.r2": "생각하지 않아도 손이 먼저 찾는.",
      "about.r3": "유행을 강요하지 않는.",
      "foot.copyAria": "이메일 주소 복사",
      "foot.navA": "스토어",
      "foot.navB": "소개",
      "foot.top": "맨 위로",
      "modal.close": "닫기",
      "modal.inside": "담기는 것",
      "modal.price": "가격 · 구매",
      "modal.comfort": "Comfort Point",
      "modal.reviewNote": "크몽 심사 중이에요. 승인되면 크몽에서 바로 구매할 수 있어요. 그 전에 궁금한 점은 이메일로 보내 주세요.",
      "modal.soonNote": "가격과 판매처를 준비하고 있어요. 먼저 써 보고 싶거나 맞춤 제작이 필요하면 이메일로 문의해 주세요.",
      "modal.askEmail": "이메일 문의하기",
      "modal.viewShop": "판매 페이지에서 보기",
      "modal.copyEmail": "이메일 주소 복사",
      "modal.thumbs": "스크린샷 더 보기",
      "modal.soonPrice": "준비 중",
      "toast.copied": "이메일 주소를 복사했어요.",
      "toast.fail": "복사하지 못했어요. 주소를 길게 눌러 선택해 주세요.",
      "mail.inquiry": "[softspot studio] 문의",
      "mail.pass": "[softspot studio] 올인원 패스 문의"
    },
    en: {
      "meta.title": "softspot studio — Comfort for Every Sense.",
      "meta.desc": "Small digital tools that add comfort to every sense and every day — Story Museum, First Piano, Today’s Table, Voyage and more. Sixteen quiet web tools, curated and built by softspot studio.",
      "skip": "Skip to content",
      "brand.aria": "softspot studio — back to top",
      "nav.store": "Store",
      "nav.pass": "Pass",
      "nav.about": "About",
      "nav.contact": "Contact",
      "hero.kicker": "softspot studio — Digital Goods",
      "hero.sub": "Small digital tools that add comfort to every sense and every day.",
      "hero.intro": "Web tools made with restraint and kept for a long time. From a child’s museum and piano lessons to the family table and the travel shelf — each one drawn by hand and refined slowly.",
      "hero.cta": "Browse the tools",
      "hero.cta2": "Why these exist",
      "hero.attitude": "— understated outside, witty and individual within.",
      "hero.index2": "16 tools · 3 shelves · December 2026",
      "wall.museum": "Story Museum",
      "wall.voyage": "Voyage",
      "wall.table": "Today’s Table",
      "wall.yoga": "Starlight Fairy Yoga",
      "wall.kpop": "K-POP Dance Practice",
      "wall.piano": "First Piano",
      "store.title": "Small tools, in one quiet place.",
      "store.note": "Tap a card to see it larger — what’s inside, the price and how to ask.",
      "store.filterAria": "Category filter",
      "card.more": "View",
      "shelf.items": " items",
      "pass.title": "Pick one,<br>or take the whole shelf.",
      "pass.body": "For now, each tool is bought on its own. The softspot All-access Pass — every tool in one — is on its way.",
      "pass.cta": "Ask about the pass",
      "pass.soon": "Soon",
      "pass.t1label": "À la carte",
      "pass.t1val": "Just what you need",
      "pass.t1price": "from ₩14,900",
      "pass.t2label": "All-access Pass",
      "pass.t2val": "All 16 tools, in one",
      "pass.t2price": "Soon",
      "about.title": "Comfort is not giving in.<br>It is knowing what suits you.",
      "about.p1": "softspot is a lifestyle brand that adds comfort to every sense and every day. It is made for Comfortable Individualists — people who trust their own taste over trends, and want to feel like themselves without spending energy on being seen or styled.",
      "about.p2": "The tools on this shelf were made the same way. Yoga before bed, piano in the morning, the family table, photos from a trip. Using each one every day, we took away what was unnecessary and kept what felt right.",
      "about.sign": "Curated & built by Kayla Kang — one person, from idea to code.",
      "about.rulesLabel": "Three quiet rules",
      "about.r1": "No hype, no nagging, no guilt.",
      "about.r2": "So easy that the hand finds it first.",
      "about.r3": "No trend decides for you.",
      "foot.copyAria": "Copy email address",
      "foot.navA": "Store",
      "foot.navB": "About",
      "foot.top": "Back to top",
      "modal.close": "Close",
      "modal.inside": "What’s inside",
      "modal.price": "Price & purchase",
      "modal.comfort": "Comfort Point",
      "modal.reviewNote": "It is in Kmong review. Once approved you can buy it directly on Kmong. Until then, email any questions.",
      "modal.soonNote": "Price and shop are being prepared. To try it first or ask for a custom edition, email us.",
      "modal.askEmail": "Email to ask",
      "modal.viewShop": "View the shop page",
      "modal.copyEmail": "Copy email address",
      "modal.thumbs": "More screenshots",
      "modal.soonPrice": "Coming soon",
      "toast.copied": "Email address copied.",
      "toast.fail": "Couldn’t copy — please select the address instead.",
      "mail.inquiry": "[softspot studio] Inquiry",
      "mail.pass": "[softspot studio] All-access Pass inquiry"
    }
  };

  var state = { lang: "ko", filter: "all", openId: null, shotIdx: 0, lastFocus: null };

  /* ---------- helpers ---------- */
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function t(key) {
    var pack = I18N[state.lang] || I18N.ko;
    return (key in pack) ? pack[key] : (I18N.ko[key] || key);
  }
  function itemById(id) {
    for (var i = 0; i < ITEMS.length; i++) if (ITEMS[i].id === id) return ITEMS[i];
    return null;
  }
  function mailto(subject) {
    return "mailto:" + EMAIL + "?subject=" + encodeURIComponent(subject);
  }
  function inquiryHref(p) {
    var subj;
    if (state.lang === "ko") subj = "[" + p.mailName.ko + "] 문의";
    else subj = "[" + p.mailName.en + "] Inquiry";
    return mailto(subj);
  }

  /* ---------- elements ---------- */
  var shelvesEl = $("#shelves");
  var modal = $("#modal");
  var sheet = $("#sheet");
  var mShot = $("#mShot");
  var mThumbs = $("#mThumbs");
  var mCat = $("#mCat");
  var mStatus = $("#mStatus");
  var mStatusText = $("#mStatusText");
  var mTitle = $("#mTitle");
  var mSub = $("#mSub");
  var mComfort = $("#mComfort");
  var mDesc = $("#mDesc");
  var mIncludes = $("#mIncludes");
  var mPrice = $("#mPrice");
  var mActions = $("#mActions");
  var toastEl = $("#toast");
  var headEl = $(".site-head");

  /* ---------- render shelves ---------- */
  function statusLabel(p) {
    return STATUS[p.status][state.lang];
  }

  function cardHTML(p) {
    var L = p[state.lang];
    var foot = p.from
      ? '<span class="card-price">' + esc(p.from[state.lang]) + "</span>"
      : '<span class="card-more">' + esc(t("card.more")) + ' <span aria-hidden="true">→</span></span>';
    return (
      '<button type="button" class="card" data-id="' + p.id + '" data-cat="' + p.cat + '" aria-haspopup="dialog">' +
        '<span class="card-shot">' +
          '<img src="' + p.shot + '" alt="' + esc(L.name) + '" loading="lazy" decoding="async" width="960" height="600">' +
        "</span>" +
        '<span class="card-body">' +
          '<span class="card-cat"><i aria-hidden="true"></i>' + esc(CAT_LABEL[p.cat]) + "</span>" +
          '<span class="card-name">' + esc(L.name) + "</span>" +
          '<span class="card-sub">' + esc(L.sub) + "</span>" +
          '<span class="card-blurb">' + esc(L.blurb) + "</span>" +
          '<span class="card-foot">' +
            '<span class="status status-' + p.status + '"><i aria-hidden="true"></i>' + esc(statusLabel(p)) + "</span>" +
            foot +
          "</span>" +
        "</span>" +
      "</button>"
    );
  }

  function renderShelves() {
    var lang = state.lang;
    var html = SHELVES.map(function (sh) {
      var items = ITEMS.filter(function (p) { return p.cat === sh.id; });
      return (
        '<section class="shelf" data-shelf="' + sh.id + '" aria-labelledby="shelf-' + sh.id + '">' +
          '<header class="shelf-head">' +
            '<span class="shelf-no" aria-hidden="true">' + sh.no + "</span>" +
            '<h3 class="shelf-cat" id="shelf-' + sh.id + '">' + esc(sh.label) + "</h3>" +
            '<span class="shelf-desc">' + esc(sh.desc[lang]) + "</span>" +
            '<span class="shelf-line" aria-hidden="true"></span>' +
            '<span class="shelf-count">' + items.length + (lang === "ko" ? "개" : " items") + "</span>" +
          "</header>" +
          '<div class="grid">' + items.map(cardHTML).join("") + "</div>" +
        "</section>"
      );
    }).join("");
    shelvesEl.innerHTML = html;
    applyFilter();
  }

  function applyFilter() {
    $all(".shelf", shelvesEl).forEach(function (s) {
      s.hidden = !(state.filter === "all" || s.getAttribute("data-shelf") === state.filter);
    });
    $all(".chip").forEach(function (c) {
      var on = c.getAttribute("data-filter") === state.filter;
      c.classList.toggle("is-active", on);
      c.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  function setFilter(f) {
    if (f !== "all" && !SHELVES.some(function (s) { return s.id === f; })) return;
    state.filter = f;
    applyFilter();
  }

  /* ---------- detail sheet ---------- */
  function populateModal() {
    var p = itemById(state.openId);
    if (!p) return;
    var L = p[state.lang];

    mShot.src = p.shots[state.shotIdx] || p.shot;
    mShot.alt = L.name + " — " + L.sub;

    /* thumbnails */
    if (p.shots.length > 1) {
      mThumbs.hidden = false;
      mThumbs.setAttribute("aria-label", t("modal.thumbs"));
      mThumbs.innerHTML = p.shots.map(function (src, i) {
        return '<button type="button" class="thumb' + (i === state.shotIdx ? " is-on" : "") + '" data-idx="' + i + '" aria-label="' +
          esc(L.name + " " + (i + 1)) + '"' + (i === state.shotIdx ? ' aria-current="true"' : "") + ">" +
          '<img src="' + src + '" alt="" width="960" height="600" decoding="async"></button>';
      }).join("");
    } else {
      mThumbs.hidden = true;
      mThumbs.innerHTML = "";
    }

    mCat.textContent = CAT_LABEL[p.cat];
    mStatus.className = "status status-" + p.status;
    mStatusText.textContent = statusLabel(p);
    mTitle.textContent = L.name;
    mSub.textContent = L.sub;
    mComfort.textContent = L.comfort;
    mDesc.textContent = L.desc;
    mIncludes.innerHTML = L.includes.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("");

    /* price block */
    if (p.tiers && p.tiers.length) {
      mPrice.innerHTML =
        '<div class="ref-row"><span class="ref">' + esc(p.ref) + "</span>" +
        '<span class="tier-head">Standard · Deluxe · Premium</span></div>' +
        '<ol class="tiers">' + p.tiers.map(function (tr) {
          return '<li class="tier"><span class="tier-name">' + esc(tr.name) + '</span><span class="tier-price">' +
            esc(tr.price[state.lang]) + '</span><span class="tier-note">' + esc(tr.note[state.lang]) + "</span></li>";
        }).join("") + "</ol>" +
        '<p class="price-note">' + esc(t("modal.reviewNote")) + "</p>";
    } else if (p.status === "live") {
      mPrice.innerHTML =
        '<div class="ref-row"><span class="ref">' + esc(p.ref) + " · " + esc(STATUS.live[state.lang]) + "</span></div>" +
        '<p class="price-note">' + esc(L.priceNote || "") + "</p>";
    } else {
      mPrice.innerHTML =
        '<div class="ref-row"><span class="soon-chip">' + esc(t("modal.soonPrice")) + "</span></div>" +
        '<p class="price-note">' + esc(t("modal.soonNote")) + "</p>";
    }

    /* actions */
    var copyBtn = '<button type="button" class="btn btn-ghost js-copy" data-email="' + EMAIL + '">' + esc(t("modal.copyEmail")) + "</button>";
    if (p.link) {
      mActions.innerHTML =
        '<a class="btn btn-ink" href="' + esc(p.link) + '" target="_blank" rel="noopener noreferrer">' +
        esc(t("modal.viewShop")) + ' <span class="arr" aria-hidden="true">↗</span></a>' +
        '<a class="btn btn-ghost" href="' + esc(inquiryHref(p)) + '">' + esc(t("modal.askEmail")) + "</a>" +
        copyBtn;
    } else {
      mActions.innerHTML =
        '<a class="btn btn-ink" href="' + esc(inquiryHref(p)) + '">' + esc(t("modal.askEmail")) + ' <span class="arr" aria-hidden="true">↗</span></a>' + copyBtn;
    }
  }

  function focusables() {
    return $all('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])', sheet)
      .filter(function (el) { return !el.disabled && el.offsetParent !== null; });
  }

  function openModal(id) {
    var p = itemById(id);
    if (!p) return;
    state.openId = id;
    state.shotIdx = 0;
    state.lastFocus = document.activeElement;
    populateModal();
    modal.hidden = false;
    document.body.classList.add("is-locked");
    var closeBtn = $(".sheet-close", sheet);
    if (closeBtn) closeBtn.focus();
  }

  function closeModal() {
    if (modal.hidden) return;
    state.openId = null;
    modal.hidden = true;
    document.body.classList.remove("is-locked");
    if (state.lastFocus && document.contains(state.lastFocus)) {
      try { state.lastFocus.focus(); } catch (e) {}
    }
    state.lastFocus = null;
  }

  /* ---------- language ---------- */
  function applyLang() {
    var lang = state.lang;
    document.documentElement.lang = lang;
    document.title = t("meta.title");
    var md = $('meta[name="description"]');
    if (md) md.setAttribute("content", t("meta.desc"));

    $all("[data-i18n]").forEach(function (el) {
      el.textContent = t(el.getAttribute("data-i18n"));
    });
    $all("[data-i18n-html]").forEach(function (el) {
      el.innerHTML = t(el.getAttribute("data-i18n-html"));
    });
    $all("[data-i18n-aria]").forEach(function (el) {
      el.setAttribute("aria-label", t(el.getAttribute("data-i18n-aria")));
    });
    $all(".lang-btn").forEach(function (b) {
      var on = b.getAttribute("data-lang") === lang;
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });

    /* static mail links */
    var inq = $(".js-inquiry");
    if (inq) inq.href = mailto(t("mail.inquiry"));
    var pass = $(".js-pass");
    if (pass) pass.href = mailto(t("mail.pass"));

    renderShelves();
    if (state.openId) populateModal();
  }

  function setLang(lang) {
    if (lang !== "ko" && lang !== "en") return;
    if (lang === state.lang) return;
    state.lang = lang;
    try { localStorage.setItem(STORE_KEY, lang); } catch (e) {}
    applyLang();
  }

  /* ---------- toast + copy ---------- */
  var toastTimer = null;
  function showToast(msg) {
    toastEl.textContent = msg;
    toastEl.classList.add("is-on");
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove("is-on"); }, 2600);
  }

  function legacyCopy(text) {
    try {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.top = "-1000px";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      var ok = document.execCommand("copy");
      document.body.removeChild(ta);
      return ok;
    } catch (e) { return false; }
  }

  function copyEmail() {
    var done = function () { showToast(t("toast.copied")); };
    var fail = function () { showToast(legacyCopy(EMAIL) ? t("toast.copied") : t("toast.fail")); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(EMAIL).then(done, fail);
    } else {
      fail();
    }
  }

  /* ---------- events ---------- */
  document.addEventListener("click", function (e) {
    var target = e.target;

    var card = target.closest && target.closest(".card");
    if (card) { openModal(card.getAttribute("data-id")); return; }

    var chip = target.closest && target.closest(".chip");
    if (chip) { setFilter(chip.getAttribute("data-filter")); return; }

    var lb = target.closest && target.closest(".lang-btn");
    if (lb) { setLang(lb.getAttribute("data-lang")); return; }

    var thumb = target.closest && target.closest(".thumb");
    if (thumb) {
      state.shotIdx = parseInt(thumb.getAttribute("data-idx"), 10) || 0;
      populateModal();
      var again = mThumbs.querySelector('.thumb[data-idx="' + state.shotIdx + '"]');
      if (again) again.focus();
      return;
    }

    if (target.closest && target.closest("[data-close]")) { closeModal(); return; }

    if (target.closest && target.closest(".js-copy, #copyMail")) { copyEmail(); return; }
  });

  document.addEventListener("keydown", function (e) {
    if (modal.hidden) return;
    if (e.key === "Escape" || e.key === "Esc") {
      e.preventDefault();
      closeModal();
      return;
    }
    if (e.key === "Tab") {
      var f = focusables();
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      var active = document.activeElement;
      if (e.shiftKey) {
        if (active === first || !sheet.contains(active)) { e.preventDefault(); last.focus(); }
      } else {
        if (active === last || !sheet.contains(active)) { e.preventDefault(); first.focus(); }
      }
    }
  });

  window.addEventListener("scroll", function () {
    if (headEl) headEl.classList.toggle("is-stuck", window.scrollY > 6);
  }, { passive: true });

  /* ---------- init ---------- */
  var saved = null;
  try { saved = localStorage.getItem(STORE_KEY); } catch (e) {}
  if (saved === "en" || saved === "ko") state.lang = saved;
  document.documentElement.classList.remove("no-js");
  applyLang();
})();
