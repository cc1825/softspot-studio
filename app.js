/* softspot studio — quiet preview modal + floating YouTube mini player (OFF by default). No dependencies. */
(function () {
  'use strict';

  /* ======================= preview modal (직접 사용 중) ======================= */
  var modal = document.getElementById('modal');
  if (modal) {
    var modalCard = document.getElementById('modalCard');
    var closeBtn = modal.querySelector('.modal-x');
    var img = document.getElementById('mImg');
    var title = document.getElementById('mTitle');
    var line = document.getElementById('mLine');
    var note = document.getElementById('mNote');
    var status = document.getElementById('mStatus');
    var statusText = document.getElementById('mStatusText');
    var lastFocus = null;
    var closeTimer = null;

    var openModal = function (btn) {
      var d = btn.dataset;
      lastFocus = btn;
      if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
      title.textContent = d.title || '';
      line.textContent = d.line || '';
      note.textContent = d.note || '';
      status.className = 'card-status is-' + (d.status || 'use');
      statusText.textContent = d.statusLabel || '';
      if (d.img) {
        img.src = d.img;
        img.alt = d.title + ' 화면';
        img.hidden = false;
      } else {
        img.hidden = true;
        img.removeAttribute('src');
        img.alt = '';
      }
      modal.hidden = false;
      document.body.classList.add('is-locked');
      requestAnimationFrame(function () {
        requestAnimationFrame(function () { modal.classList.add('is-on'); });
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
      if (e.key === 'Tab') {
        // the dialog's only focusable control is the close button
        e.preventDefault();
        closeBtn.focus();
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
