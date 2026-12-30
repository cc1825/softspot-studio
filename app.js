/* softspot studio — quiet preview modal + BGM toggle (YouTube playlist, OFF by default). No dependencies. */
(function () {
  'use strict';

  /* ======================= preview modal (직접 사용 중 · 준비 중) ======================= */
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
      status.className = 'card-status is-' + (d.status || 'prep');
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

  /* ======================= BGM — YouTube playlist, only on press ======================= */
  (function () {
    var btn = document.getElementById('bgmToggle');
    var note = document.getElementById('bgmNote');
    var host = document.getElementById('bgmPlayer');
    if (!btn || !host) return;
    var label = btn.querySelector('.bgm-label');
    var PLAYLIST = 'PLAFzZSF_Z9UY';
    var API_SRC = 'https://www.youtube.com/iframe_api';
    var player = null;
    var apiReady = false;
    var wanted = false;
    var apiTimer = null;

    function setState(state) {
      var on = state === 'on';
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      btn.classList.toggle('is-on', on);
      btn.classList.toggle('is-loading', state === 'loading');
      if (label) label.textContent = on ? 'BGM 켜짐' : (state === 'loading' ? 'BGM …' : 'BGM');
      btn.setAttribute('aria-label', (on ? '배경음악 끄기' : '배경음악 켜기') + ' — Quiet Afternoon');
    }

    function showNote() { if (note) note.hidden = false; }
    function hideNote() { if (note) note.hidden = true; }

    function fail() {
      wanted = false;
      if (apiTimer) { clearTimeout(apiTimer); apiTimer = null; }
      setState('off');
      showNote();
    }

    function ensurePlayer() {
      if (!apiReady || !window.YT || typeof window.YT.Player !== 'function') { fail(); return; }
      if (player) { player.playVideo(); return; }
      player = new window.YT.Player(host, {
        width: '1',
        height: '1',
        host: 'https://www.youtube-nocookie.com',
        playerVars: {
          list: PLAYLIST,
          listType: 'playlist',
          playlist: PLAYLIST,
          loop: 1,
          autoplay: 1,
          controls: 0,
          disablekb: 1,
          modestbranding: 1,
          playsinline: 1,
          rel: 0,
          iv_load_policy: 3
        },
        events: {
          onReady: function (e) {
            if (wanted) e.target.playVideo();
          },
          onStateChange: function (e) {
            var s = e.data;
            if (s === 1) {
              if (wanted) { setState('on'); hideNote(); }
            } else if (s === 2) {
              if (!wanted) setState('off');
            } else if (s === 0) {
              wanted = false;
              setState('off');
            }
          },
          onError: function () { fail(); }
        }
      });
    }

    function loadApi(cb) {
      if (window.YT && typeof window.YT.Player === 'function') { apiReady = true; cb(); return; }
      window.onYouTubeIframeAPIReady = function () {
        if (apiTimer) { clearTimeout(apiTimer); apiTimer = null; }
        apiReady = true;
        if (wanted) cb();
      };
      if (!document.getElementById('yt-iframe-api')) {
        var s = document.createElement('script');
        s.id = 'yt-iframe-api';
        s.src = API_SRC;
        s.async = true;
        s.onerror = fail;
        document.head.appendChild(s);
      }
      if (apiTimer) clearTimeout(apiTimer);
      apiTimer = setTimeout(function () { if (!apiReady) fail(); }, 10000);
    }

    btn.addEventListener('click', function () {
      if (player && typeof player.getPlayerState === 'function') {
        var st = player.getPlayerState();
        if (wanted && (st === 1 || st === 3 || st === -1 || st === 5)) {
          wanted = false;
          player.pauseVideo();
          setState('off');
        } else {
          wanted = true;
          hideNote();
          setState(st === 1 ? 'on' : 'loading');
          player.playVideo();
        }
        return;
      }
      if (wanted) { wanted = false; setState('off'); return; }
      wanted = true;
      hideNote();
      setState('loading');
      loadApi(function () { if (wanted) ensurePlayer(); });
    });
  })();
})();
