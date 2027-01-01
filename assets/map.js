/* The AI rulings map: filters the list on this page. Nothing is sent anywhere. */
(function () {
  'use strict';
  var items = [].slice.call(document.querySelectorAll('#rulings .entry')), f = { level: '', topic: '', state: '' };
  var pick = document.getElementById('state'), count = document.getElementById('count'), clear = document.getElementById('clear');
  var shapes = [].slice.call(document.querySelectorAll('#map [data-s]'));
  var name = {};
  [].forEach.call(pick.options, function (o) { name[o.value] = o.text; });
  function hit(e, skipState) {
    return (!f.level || e.dataset.level === f.level) && (!f.topic || e.dataset.topic === f.topic)
      && (skipState || !f.state || e.dataset.states.split(' ').indexOf(f.state) >= 0);
  }
  function draw() {
    var n = {}, shown = 0;
    items.forEach(function (e) {
      e.hidden = !hit(e);
      if (!e.hidden) shown++;
      if (hit(e, true)) e.dataset.states.split(' ').forEach(function (s) { n[s] = (n[s] || 0) + 1; });
    });
    shapes.forEach(function (s) {
      var k = n[s.dataset.s] || 0;
      s.setAttribute('data-n', k > 3 ? 3 : k > 1 ? 2 : k);
      s.classList.toggle('on', s.dataset.s === f.state);
      var t = s.querySelector('title');
      if (t) t.textContent = name[s.dataset.s] + ': ' + k + (k === 1 ? ' entry' : ' entries');
    });
    document.querySelectorAll('.controls button').forEach(function (b) {
      var k = 'level' in b.dataset ? 'level' : 'topic';
      b.setAttribute('aria-pressed', String(b.dataset[k] === f[k]));
    });
    pick.value = f.state;
    count.textContent = shown ? shown + (shown === 1 ? ' entry' : ' entries') + (f.state ? ' for ' + name[f.state] : '') + ', newest first'
      : 'Nothing in our list' + (f.state ? ' for ' + name[f.state] : '') + ' with these choices. That does not mean there is no rule.';
    clear.hidden = !(f.level || f.topic || f.state);
  }
  document.querySelector('.controls').hidden = false;
  document.querySelectorAll('.controls button').forEach(function (b) {
    b.addEventListener('click', function () { var k = 'level' in b.dataset ? 'level' : 'topic'; f[k] = b.dataset[k]; draw(); });
  });
  pick.addEventListener('change', function () { f.state = pick.value; draw(); });
  shapes.forEach(function (s) {
    s.addEventListener('click', function () {
      f.state = f.state === s.dataset.s ? '' : s.dataset.s; draw();
      if (window.innerWidth < 1061) count.scrollIntoView({ block: 'start' });
    });
  });
  clear.addEventListener('click', function () { f = { level: '', topic: '', state: '' }; draw(); });
  draw();
})();
