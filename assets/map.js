/* The AI rulings map: filters the list on this page. Nothing is sent anywhere. */
(function () {
  'use strict';
  var items = [].slice.call(document.querySelectorAll('#rulings .entry'));
  var f = { level: location.hash === '#states' ? 'state' : 'federal', topic: '', place: '', court: '' };
  var V = { federal: { pick: document.getElementById('circuit'), map: '#cmap' }, state: { pick: document.getElementById('state'), map: '#map' } };
  var count = document.getElementById('count'), clear = document.getElementById('clear');
  Object.keys(V).forEach(function (k) {
    var v = V[k];
    v.shapes = [].slice.call(document.querySelectorAll(v.map + ' [data-s]')); v.name = {};
    [].forEach.call(v.pick.options, function (o) { v.name[o.value] = o.text; });
    v.pick.addEventListener('change', function () { f.place = v.pick.value; draw(); });
    v.shapes.forEach(function (s) {
      s.addEventListener('click', function () {
        f.place = f.place === s.dataset.s ? '' : s.dataset.s; draw();
        if (window.innerWidth < 1061) count.scrollIntoView({ block: 'start' });
      });
    });
  });
  function key(b) { return 'level' in b.dataset ? 'level' : 'court' in b.dataset ? 'court' : 'topic'; }
  function places(e) { return (f.level === 'federal' ? e.dataset.circuit : e.dataset.states).split(' '); }
  function draw() {
    var v = V[f.level], n = {}, shown = 0;
    items.forEach(function (e) {
      var ok = e.dataset.level === f.level && (!f.topic || e.dataset.topic === f.topic) && (!f.court || e.dataset.court === f.court), p = places(e);
      e.hidden = !(ok && (!f.place || p.indexOf(f.place) >= 0));
      if (!e.hidden) shown++;
      if (ok) p.forEach(function (s) { n[s] = (n[s] || 0) + 1; });
    });
    v.shapes.forEach(function (s) {
      var k = n[s.dataset.s] || 0, t = s.querySelector('title');
      s.setAttribute('data-n', k > 3 ? 3 : k > 1 ? 2 : k);
      s.classList.toggle('on', s.dataset.s === f.place);
      if (t) t.textContent = v.name[s.dataset.s] + ': ' + k + (k === 1 ? ' entry' : ' entries');
    });
    document.querySelectorAll('[data-view]').forEach(function (b) { b.hidden = b.dataset.view !== f.level; });
    document.querySelectorAll('.controls button').forEach(function (b) {
      var k = key(b);
      b.setAttribute('aria-pressed', String(b.dataset[k] === f[k]));
    });
    v.pick.value = f.place;
    var where = f.place ? ' for ' + (f.level === 'federal' ? 'the ' : '') + v.name[f.place] : f.level === 'federal' ? (f.court ? ' from federal appeals courts' : ' from federal courts') : ' from the states';
    count.textContent = shown ? shown + (shown === 1 ? ' entry' : ' entries') + where + ', newest first'
      : 'Nothing in our list' + where + ' with these choices. That does not mean there is no rule.';
    clear.hidden = !(f.topic || f.place || f.court);
  }
  document.querySelector('.controls').hidden = false;
  document.querySelectorAll('.controls button').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = key(b);
      if (k === 'level' && f.level !== b.dataset.level) f.place = f.court = '';
      f[k] = b.dataset[k]; draw();
    });
  });
  clear.addEventListener('click', function () { f.topic = f.place = f.court = ''; draw(); });
  draw();
})();
