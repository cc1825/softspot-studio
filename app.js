/* softspot studio — detail modal (image carousel + description) + floating YouTube mini player (OFF by default). No dependencies. */
(function () {
  'use strict';

  /* ======================= detail modal (all 20 cards) ======================= */
  var modal = document.getElementById('modal');
  if (modal) {
    var modalCard = document.getElementById('modalCard');
    var closeBtn = modal.querySelector('.modal-x');
    var carousel = document.getElementById('mCarousel');
    var track = document.getElementById('mTrack');
    var prevBtn = document.getElementById('mPrev');
    var nextBtn = document.getElementById('mNext');
    var countEl = document.getElementById('mCount');
    var dotsEl = document.getElementById('mDots');
    var title = document.getElementById('mTitle');
    var line = document.getElementById('mLine');
    var intro = document.getElementById('mIntro');
    var feats = document.getElementById('mFeats');
    var status = document.getElementById('mStatus');
    var statusText = document.getElementById('mStatusText');
    var actionEl = document.getElementById('mAction');
    var priceEl = document.getElementById('mPrice');
    var hrefEl = document.getElementById('mHref');
    var shopEl = document.getElementById('mShop');
    var lastFocus = null;
    var closeTimer = null;
    var total = 0;
    var current = 0;
    var scrollRaf = 0;

    var setActive = function (i) {
      current = i;
      countEl.textContent = (i + 1) + ' / ' + total;
      var dots = dotsEl.children;
      for (var k = 0; k < dots.length; k++) {
        var on = k === i;
        dots[k].classList.toggle('is-on', on);
        if (on) dots[k].setAttribute('aria-current', 'true');
        else dots[k].removeAttribute('aria-current');
      }
      prevBtn.disabled = i <= 0;
      nextBtn.disabled = i >= total - 1;
    };

    var go = function (i, instant) {
      if (!total) return;
      i = Math.max(0, Math.min(total - 1, i));
      var left = i * track.clientWidth;
      if (instant) {
        track.style.scrollBehavior = 'auto';
        track.scrollLeft = left;
        track.style.scrollBehavior = '';
      } else {
        track.scrollTo({ left: left, behavior: 'smooth' });
      }
      setActive(i);
    };

    var buildCarousel = function (imgs, titleText) {
      track.textContent = '';
      dotsEl.textContent = '';
      var n = imgs.length;
      for (var i = 0; i < n; i++) {
        var fig = document.createElement('figure');
        fig.className = 'carousel-slide';
        var im = document.createElement('img');
        im.src = imgs[i];
        im.alt = titleText + ' 화면 ' + (i + 1);
        im.width = 960;
        im.height = 600;
        im.decoding = 'async';
        im.draggable = false;
        if (i === 0) im.setAttribute('fetchpriority', 'high');
        fig.appendChild(im);
        track.appendChild(fig);

        var dot = document.createElement('button');
        dot.type = 'button';
        dot.className = 'carousel-dot';
        dot.setAttribute('aria-label', (i + 1) + '번째 이미지 보기');
        (function (idx) {
          dot.addEventListener('click', function () { go(idx); });
        })(i);
        dotsEl.appendChild(dot);
      }
      total = n;
      carousel.classList.toggle('is-single', n < 2);
      countEl.hidden = n < 2;
      dotsEl.hidden = n < 2;
      prevBtn.hidden = n < 2;
      nextBtn.hidden = n < 2;
      go(0, true);
    };

    track.addEventListener('scroll', function () {
      if (scrollRaf) return;
      scrollRaf = requestAnimationFrame(function () {
        scrollRaf = 0;
        if (!total || !track.clientWidth) return;
        var i = Math.round(track.scrollLeft / track.clientWidth);
        i = Math.max(0, Math.min(total - 1, i));
        if (i !== current) setActive(i);
      });
    }, { passive: true });

    prevBtn.addEventListener('click', function () { go(current - 1); });
    nextBtn.addEventListener('click', function () { go(current + 1); });

    var openModal = function (btn) {
      var d = btn.dataset;
      lastFocus = btn;
      if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
      title.textContent = d.title || '';
      line.textContent = d.line || '';
      intro.textContent = d.intro || '';
      status.className = 'card-status is-' + (d.status || 'use');
      statusText.textContent = d.statusLabel || '';

      feats.textContent = '';
      var list = (d.features || '').split('|').filter(function (s) { return s.trim(); });
      for (var i = 0; i < list.length; i++) {
        var li = document.createElement('li');
        li.textContent = list[i];
        feats.appendChild(li);
      }

      if (d.href) {
        hrefEl.setAttribute('href', d.href);
        hrefEl.hidden = false;
        hrefEl.setAttribute('aria-label', d.title + ' — 크몽 상품 페이지로 이동 (새 창)');
        priceEl.textContent = d.price || '';
        priceEl.hidden = !d.price;
        actionEl.hidden = false;
      } else {
        hrefEl.removeAttribute('href');
        hrefEl.hidden = true;
        priceEl.textContent = '';
        priceEl.hidden = true;
        actionEl.hidden = true;
      }
      if (d.shop) {
        shopEl.setAttribute('href', d.shop);
        shopEl.hidden = false;
        shopEl.setAttribute('aria-label', d.title + ' — 판매 페이지로 이동 (새 창)');
      } else {
        shopEl.removeAttribute('href');
        shopEl.hidden = true;
      }

      var imgs = (d.imgs || '').split(',').filter(function (s) { return s.trim(); });
      modal.hidden = false;
      document.body.classList.add('is-locked');
      buildCarousel(imgs, d.title || '');

      requestAnimationFrame(function () {
        requestAnimationFrame(function () { modal.classList.add('is-on'); go(0, true); });
      });
      closeBtn.focus();
    };

    var closeModal = function () {
      if (modal.hidden) return;
      modal.classList.remove('is-on');
      document.body.classList.remove('is-locked');
      closeTimer = setTimeout(function () {
        modal.hidden = true;
        closeTimer = null;
      }, 240);
      if (lastFocus && typeof lastFocus.focus === 'function') lastFocus.focus();
    };

    var buttons = Array.prototype.slice.call(document.querySelectorAll('.card-btn[aria-haspopup="dialog"]'));
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () { openModal(btn); });
    });

    modal.addEventListener('click', function (e) {
      if (e.target && e.target.closest && e.target.closest('[data-close]')) closeModal();
    });

    document.addEventListener('keydown', function (e) {
      if (modal.hidden) return;
      if (e.key === 'Escape') { e.preventDefault(); closeModal(); return; }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(current - 1); return; }
      if (e.key === 'ArrowRight') { e.preventDefault(); go(current + 1); return; }
      if (e.key === 'Tab') {
        var f = Array.prototype.filter.call(
          modalCard.querySelectorAll('button, a[href]'),
          function (el) { return !el.hidden && !el.disabled && el.offsetParent !== null; }
        );
        if (!f.length) return;
        var idx = f.indexOf(document.activeElement);
        e.preventDefault();
        var next = e.shiftKey ? (idx <= 0 ? f.length - 1 : idx - 1) : (idx === -1 || idx === f.length - 1 ? 0 : idx + 1);
        f[next].focus();
      }
    });

    window.addEventListener('resize', function () {
      if (!modal.hidden && total) {
        track.scrollLeft = current * track.clientWidth;
      }
    });
  }

  /* ======================= BGM — floating YouTube mini player, only on press ======================= */
  (function () {
    var btn = document.getElementById('bgmToggle');
    var mini = document.getElementById('bgmMini');
    var frame = document.getElementById('bgmMiniFrame');
    var closeBtn = document.getElementById('bgmMiniClose');
    if (!btn || !mini || !frame || !closeBtn) return;
    var label = btn.querySelector('.bgm-label');
    var EMBED_SRC = 'https://www.youtube-nocookie.com/embed/videoseries?list=PLAFzZSF_Z9UY&playsinline=1&rel=0&modestbranding=1';

    function setState(on) {
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      btn.classList.toggle('is-on', on);
      if (label) label.textContent = on ? 'BGM 켜짐' : 'BGM';
      btn.setAttribute('aria-label', (on ? '배경음악 끄기' : '배경음악 켜기') + ' — Quiet Afternoon');
    }

    function openMini() {
      if (!frame.firstChild) {
        var iframe = document.createElement('iframe');
        iframe.src = EMBED_SRC;
        iframe.title = 'Quiet Afternoon · Playlist — YouTube';
        iframe.setAttribute('allow', 'autoplay; encrypted-media; picture-in-picture');
        iframe.setAttribute('allowfullscreen', '');
        iframe.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
        frame.appendChild(iframe);
      }
      mini.hidden = false;
      setState(true);
    }

    function closeMini() {
      frame.textContent = ''; /* drop the iframe → playback stops for certain */
      mini.hidden = true;
      setState(false);
    }

    btn.addEventListener('click', function () {
      if (mini.hidden) openMini(); else closeMini();
    });

    closeBtn.addEventListener('click', function () {
      closeMini();
      btn.focus();
    });
  })();
})();
