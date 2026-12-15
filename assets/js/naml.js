/* NAML 2027: shared behaviour (mobile menu, countdown). Safe to include on every page and in WordPress blocks. */
{
  // Mobile menu is a <details> element (works without JS). Close it after a link is chosen or on Escape.
  for (const d of document.querySelectorAll('.naml .mnav')) {
    d.addEventListener('click', (e) => { if (e.target.closest('nav a')) d.open = false; });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { if (d.open) { d.open = false; d.querySelector('summary').focus(); } } });
  }

  // Countdown to the date in data-end on #naml-count (workshop start). Cells are aria-hidden.
  const box = document.getElementById('naml-count');
  if (box ? box.dataset.end : false) {
    const end = new Date(box.dataset.end).getTime();
    let timer = 0;
    const tick = () => {
      const t = Math.max(0, end - Date.now());
      if (t === 0) {
        box.innerHTML = '<small>' + (box.dataset.done || '') + '</small>';
        clearInterval(timer);
        return;
      }
      const v = { d: Math.floor(t / 864e5), h: Math.floor(t / 36e5) % 24, m: Math.floor(t / 6e4) % 60, s: Math.floor(t / 1e3) % 60 };
      for (const k in v) {
        const el = box.querySelector(`[data-u="${k}"]`);
        if (el) el.textContent = String(v[k]).padStart(2, '0');
      }
    };
    timer = setInterval(tick, 1000);
    tick();
  }
}
(function(){var b=document.querySelector('.naml .boot');if(b){setTimeout(function(){b.style.display='none'},1900)}})();

/* Mark the current page in the menu when the header comes from a shared WordPress pattern. */
(function(){
  var here = location.pathname.replace(/\/+$/, '') || '/';
  var links = document.querySelectorAll('.naml .top .menu > a, .naml .top .mnav nav > a, .naml .top .mreg');
  if (!links.length || document.querySelector('.naml .top [aria-current="page"]')) return;
  for (var i = 0; i < links.length; i++) {
    var p = (links[i].getAttribute('href') || '').replace(/\/+$/, '') || '/';
    if (p.charAt(0) === '/') { if (p === here) links[i].setAttribute('aria-current', 'page'); }
  }
})();

/* Early Bird countdown: updates the banner and hides it after the end date */
(function () {
  var boxes = document.querySelectorAll('[data-eb]');
  if (!boxes.length) { return; }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function tick() {
    for (var i = 0; i < boxes.length; i++) {
      var b = boxes[i];
      var left = new Date(b.getAttribute('data-eb')).getTime() - Date.now();
      if (left <= 0) { b.classList.add('gone'); continue; }
      var v = { d: Math.floor(left / 864e5), h: pad(Math.floor(left % 864e5 / 36e5)), m: pad(Math.floor(left % 36e5 / 6e4)), s: pad(Math.floor(left % 6e4 / 1e3)) };
      var els = b.querySelectorAll('[data-u]');
      for (var j = 0; j < els.length; j++) { els[j].textContent = v[els[j].getAttribute('data-u')]; }
    }
  }
  tick();
  setInterval(tick, 1000);
})();
