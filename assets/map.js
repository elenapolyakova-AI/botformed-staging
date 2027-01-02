/* The AI rulings map: highlights a circuit or state and filters the list on this page. Nothing is sent anywhere. */
(function () {
  'use strict';
  function $(id) { return document.getElementById(id); }
  function all(q) { return [].slice.call(document.querySelectorAll(q)); }
  var items = all('#rulings .entry'), map = $('map'), box = $('mapbox'), pick = $('state'), shapes = all('#map [data-st], #map .pill, #map [data-o]');
  var name = {}, circ = {}, of = {};
  [].forEach.call(pick.options, function (o) { if (o.value) name[o.value] = o.text; });
  all('#circs button').forEach(function (b) { circ[b.dataset.c] = b; });
  var area = {}; all('#areas button').forEach(function (b) { area[b.dataset.a] = b; });
  all('#map .p').forEach(function (p) { of[p.dataset.st] = p.dataset.c; });
  var f = { level: 'federal', c: '', st: '', topic: '', court: '', area: '' };

  function fromHash() {
    var a = /^#area-([a-z]+)$/.exec(location.hash);
    if (a && area[a[1]]) { f.area = a[1]; f.c = f.st = f.topic = f.court = ''; if (total('federal') < total('state')) f.level = 'state'; else f.level = 'federal'; return; }
    var m = /^#(circuit|state)-([A-Z0-9]+)$/.exec(location.hash);
    if (location.hash === '#states') f.level = 'state';
    else if (m && m[1] === 'circuit' && circ[m[2]]) { f.level = 'federal'; f.c = m[2]; f.st = ''; }
    else if (m && m[1] === 'state' && name[m[2]]) { f.level = 'state'; f.st = m[2]; f.c = of[m[2]]; }
  }
  function plural(n) { return n + (n === 1 ? ' entry' : ' entries'); }
  function the(c) { return 'the ' + circ[c].dataset.name; }
  function has(e, level, place) { return e.dataset.level === level && (level === 'federal' ? e.dataset.circuit === place : e.dataset.states.split(' ').indexOf(place) >= 0); }
  function inArea(e, a) { return !a || e.dataset.areas.split(' ').indexOf(a) >= 0; }
  function total(level) { return items.filter(function (e) { return e.dataset.level === level && fits(e); }).length; }
  function fits(e, a) { return inArea(e, a === undefined ? f.area : a) && (!f.topic || e.dataset.topic === f.topic) && (!f.court || e.dataset.court === f.court); }
  function count(level, place, filtered) { return items.filter(function (e) { return has(e, level, place) && (!filtered || fits(e)); }).length; }

  function draw() {
    var opt = $('court').querySelector('option[value="' + f.court + '"]');
    if (opt.dataset.level && opt.dataset.level !== f.level) f.court = '';
    var fed = f.level === 'federal', place = fed ? f.c : f.st, shown = 0;
    box.className = 'mapbox v-' + f.level;
    items.forEach(function (e) {
      e.hidden = !(e.dataset.level === f.level && fits(e) && (!place || has(e, f.level, place)));
      if (!e.hidden) shown++;
    });
    var say = { US: ['The whole country', 'The highest court of all'] }[fed ? place : ''];
    map.classList.toggle('whole', !!say);
    [].forEach.call(document.querySelectorAll('#banner text'), function (t, i) { t.textContent = say ? say[i] : ''; });
    map.classList.toggle('picked', !!place && place !== 'US');
    shapes.forEach(function (s) {
      var c = s.dataset.c || s.dataset.o, st = s.dataset.st, t = s.querySelector('title');
      s.classList.toggle('on', !!place && (fed ? c === place || place === 'US' : st === place));
      s.classList.toggle('mine', fed && !!st && st === f.st);
      if (st) { var n = count('state', st, true); s.setAttribute('data-n', n > 1 ? 2 : n); }
      if (t) t.textContent = !st ? circ[c].dataset.name : fed ? name[st] + ', ' + circ[c].dataset.name : name[st] + ': ' + plural(count('state', st, true));
    });
    Object.keys(circ).forEach(function (c) {
      circ[c].setAttribute('aria-pressed', String(c === f.c));
      circ[c].querySelector('.n').textContent = count('federal', c, true);
      circ[c].title = circ[c].dataset.name + ': ' + plural(count('federal', c, true));
    });
    Object.keys(area).forEach(function (a) {
      var n = items.filter(function (e) { return e.dataset.level === f.level && fits(e, a) && (!place || has(e, f.level, place)); }).length;
      area[a].setAttribute('aria-pressed', String(a === f.area));
      area[a].classList.toggle('none', !n);
      area[a].querySelector('.n').textContent = n;
    });
    $('areatext').textContent = f.area ? area[f.area].dataset.about : 'What kind of case was it? Choose one to see only those cases on the map and in the list.';
    all('.seg button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.level === f.level)); b.querySelector('.n').textContent = total(b.dataset.level); });
    pick.value = f.st; $('topic').value = f.topic; $('court').value = f.court; $('circs').hidden = !fed;
    [].forEach.call($('court').options, function (o) { o.hidden = o.disabled = !!o.dataset.level && o.dataset.level !== f.level; });

    $('sel').classList.toggle('has', !!place);
    var title, text, other = '';
    if (!place) {
      title = fed ? 'Choose a region' : 'Choose a state';
      text = fed ? 'Federal courts are grouped into regions called circuits. Click any state or territory to light up its circuit.' : 'Click any state or territory to light it up and see what its own courts have said about AI.';
    } else if (fed) {
      title = place === 'DC' ? 'Washington, D.C. Circuit' : (f.st ? name[f.st] + ': ' : '') + circ[place].dataset.name;
      text = circ[place].dataset.about;
      if (f.st) other = 'See ' + name[f.st] + '’s own courts (' + count('state', f.st) + ')';
    } else {
      title = name[place];
      text = (shown ? plural(shown) + ' from its own courts.' : 'Nothing in our list from its own courts. That does not mean there is no rule.') + ' Its federal courts belong to ' + the(of[place]) + '.';
      other = 'See ' + the(of[place]) + ' (' + count('federal', of[place]) + ')';
    }
    $('seltitle').textContent = title; $('seltext').textContent = text;
    $('other').hidden = !other; $('other').textContent = other;
    $('clear').hidden = !place;
    $('godown').hidden = !place || !shown; $('godown').textContent = 'Read ' + (shown === 1 ? 'the entry' : 'the ' + shown + ' entries') + ' below';
    $('maphint').textContent = fed ? 'Each button shows how many entries we have. Islands and Alaska are not drawn to scale.' : 'Darker states have more entries here. A pale state has none in our list, which does not mean it has no rule.';
    var where = !place ? (fed ? ' from federal courts' : ' from the states') : ' for ' + (fed ? the(place) : name[place]);
    $('count').textContent = shown ? plural(shown) + where + (f.area ? ' in ' + area[f.area].firstChild.textContent.trim().toLowerCase() : '') + ', newest first' : 'Nothing in our list' + where + ' with these choices. That does not mean there is no rule.';
    document.querySelector('.entries').scrollTop = 0;
    history.replaceState(null, '', place ? '#' + (fed ? 'circuit-' : 'state-') + place : f.area ? '#area-' + f.area : location.pathname + location.search + (fed ? '' : '#states'));
  }
  /* keep the highlighted map on the screen */
  function show() {
    var r = map.getBoundingClientRect(), h = window.innerHeight, wide = window.innerWidth > 1060;
    if (r.top < 0 || r.bottom > h) (wide ? $('circs').hidden ? box : $('circs') : $('sel')).scrollIntoView({ block: 'start' });
  }
  function choose(st, c) {
    var same = f.level === 'federal' ? f.c === c && f.st === st : f.st === st;
    f.st = same ? '' : st; f.c = same ? '' : c || of[st] || ''; draw(); show();
  }
  function hot(t, on) {
    var c = t.dataset.c, st = t.dataset.st;
    shapes.forEach(function (s) { if (f.level === 'federal' ? s.dataset.c === c : s.dataset.st === st) s.classList.toggle('hot', on); });
  }
  all('#map .p, #map .pill').forEach(function (s) {
    s.addEventListener('click', function () { choose(s.dataset.st || '', s.dataset.c); });
    s.addEventListener('mouseenter', function () { hot(s, true); });
    s.addEventListener('mouseleave', function () { hot(s, false); });
  });
  Object.keys(circ).forEach(function (c) { circ[c].addEventListener('click', function () { var same = f.c === c; f.st = ''; f.c = same ? '' : c; draw(); show(); }); });
  pick.addEventListener('change', function () { f.st = pick.value; f.c = of[f.st] || ''; draw(); show(); });
  Object.keys(area).forEach(function (a) { area[a].addEventListener('click', function () { f.area = f.area === a ? '' : a; draw(); }); });
  ['topic', 'court'].forEach(function (k) { $(k).addEventListener('change', function () { f[k] = $(k).value; draw(); }); });
  function level(l) { f.level = l; if (l === 'state' && !f.st) f.c = ''; draw(); }
  all('.seg button').forEach(function (b) { b.addEventListener('click', function () { level(b.dataset.level); }); });
  $('other').addEventListener('click', function () { level(f.level === 'federal' ? 'state' : 'federal'); });
  $('clear').addEventListener('click', function () { f.c = f.st = ''; draw(); });
  $('godown').addEventListener('click', function (ev) { ev.preventDefault(); $('list').scrollIntoView(); });
  window.addEventListener('hashchange', function () { fromHash(); draw(); });
  document.querySelector('.controls').hidden = $('areas').hidden = false;
  fromHash(); draw();
})();
