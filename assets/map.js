/* The AI rulings map: highlights a circuit or state and filters the list on this page. Nothing is sent anywhere. */
(function () {
  'use strict';
  function $(id) { return document.getElementById(id); }
  function all(q) { return [].slice.call(document.querySelectorAll(q)); }
  var items = all('#rulings .entry'), map = $('map'), box = $('mapbox'), pick = $('state'), shapes = all('#map [data-st], #map .pill, #map [data-o]');
  var name = {}, circ = {}, of = {};
  [].forEach.call(pick.options, function (o) { if (o.value) name[o.value] = o.text; });
  all('#circs button').forEach(function (b) { circ[b.dataset.c] = b; });
  var area = {}; [].forEach.call($('area').options, function (o) { if (o.value) area[o.value] = o.text; });
  var view = {}; all('#views button').forEach(function (b) { view[b.dataset.v] = b; b.topics = b.dataset.topics.split(' '); });
  all('#map .p').forEach(function (p) { of[p.dataset.st] = p.dataset.c; });
  var f = { level: 'federal', c: '', st: '', topic: '', court: '', area: '', find: '', view: '' };
  items.forEach(function (e) { e.words = e.textContent.toLowerCase(); });

  /* address of a selection, for links: #for-science, #circuit-9, #state-TX, #area-criminal, or several joined with / */
  function fromHash() {
    var hash = location.hash.slice(1);
    f.view = f.area = f.c = f.st = ''; f.level = 'federal';
    hash.split('/').forEach(function (h) {
      var m = /^(for|area|circuit|state)-(\w+)$/.exec(h), k = m && m[2];
      if (h === 'states') f.level = 'state';
      if (!m) return;
      if (m[1] === 'for' && view[k]) { f.view = k; f.topic = f.court = ''; }
      else if (m[1] === 'area' && area[k]) { f.area = k; f.topic = f.court = ''; if (total('federal') < total('state')) f.level = 'state'; }
      else if (m[1] === 'circuit' && circ[k]) { f.level = 'federal'; f.c = k; }
      else if (m[1] === 'state' && name[k]) { f.level = 'state'; f.st = k; f.c = of[k]; }
    });
  }
  function the(c) { return 'the ' + circ[c].dataset.name; }
  function has(e, level, place) { return e.dataset.level === level && (level === 'federal' ? e.dataset.circuit === place : e.dataset.states.split(' ').indexOf(place) >= 0); }
  function inArea(e, a) { return !a || e.dataset.areas.split(' ').indexOf(a) >= 0; }
  function total(level) { return items.filter(function (e) { return e.dataset.level === level && fits(e); }).length; }
  function inView(topic) { return !f.view || view[f.view].topics.indexOf(topic) >= 0; }
  function fits(e) { return inArea(e, f.area) && inView(e.dataset.topic) && (!f.topic || e.dataset.topic === f.topic) && (!f.court || e.dataset.court === f.court) && (!f.find || e.words.indexOf(f.find) >= 0); }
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
      if (st) { var n = count('state', st, true); s.setAttribute('data-n', n ? 2 : 0); }
      if (t) t.textContent = !st ? circ[c].dataset.name : fed ? name[st] + ', ' + circ[c].dataset.name : name[st];
    });
    Object.keys(circ).forEach(function (c) {
      circ[c].setAttribute('aria-pressed', String(c === f.c));
      circ[c].title = circ[c].dataset.name;
    });
    Object.keys(view).forEach(function (v) { view[v].setAttribute('aria-pressed', String(v === f.view)); });
    $('viewtext').textContent = view[f.view].dataset.about;
    [].forEach.call($('topic').options, function (o) { o.hidden = o.disabled = !!o.value && !inView(o.value); });
    all('.seg button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.level === f.level)); });
    pick.value = f.st; $('topic').value = f.topic; $('area').value = f.area; $('court').value = f.court; $('circs').hidden = !fed;
    [].forEach.call($('court').options, function (o) { o.hidden = o.disabled = !!o.dataset.level && o.dataset.level !== f.level; });

    $('sel').classList.toggle('has', !!place);
    var title, text, other = '';
    if (!place) {
      title = fed ? 'Choose a region' : 'Choose a state';
      text = fed ? 'Federal courts are grouped into regions called circuits. Click any state or territory to light up its circuit.' : 'Click any state or territory to light it up and see what its own courts have said about AI.';
    } else if (fed) {
      title = place === 'DC' ? 'Washington, D.C. Circuit' : (f.st ? name[f.st] + ': ' : '') + circ[place].dataset.name;
      text = circ[place].dataset.about;
      if (f.st) other = 'See ' + name[f.st] + '’s own courts';
    } else {
      title = name[place];
      text = (shown ? 'Here is what its own courts have said.' : 'Nothing in our list from its own courts. That does not mean there is no rule.') + ' Its federal courts belong to ' + the(of[place]) + '.';
      other = 'See ' + the(of[place]) + '';
    }
    $('seltitle').textContent = title; $('seltext').textContent = text;
    $('other').hidden = !other; $('other').textContent = other;
    $('clear').hidden = !place;
    $('godown').hidden = !place || !shown; $('godown').textContent = 'Read ' + (shown === 1 ? 'the ruling or rule' : 'the rulings and rules') + ' below';
    $('maphint').textContent = fed ? 'Islands and Alaska are not drawn to scale.' : 'Shaded states have a ruling or rule in our list. A pale state may still have one that we have not added.';
    var where = !place ? (fed ? ' from federal courts' : ' from the states') : ' for ' + (fed ? the(place) : name[place]);
    $('count').textContent = shown ? 'Rulings and rules' + where + (f.area ? ' in ' + area[f.area].toLowerCase() : '') + (f.view ? ', chosen for ' + view[f.view].textContent.replace(/^[A-Z]/, function (x) { return x.toLowerCase(); }) : '') + ', newest first' : 'Nothing in our list' + where + ' with these choices. That does not mean there is no rule.';
    document.querySelector('.entries').scrollTop = 0;
    var address = [f.view && 'for-' + f.view, f.area && 'area-' + f.area, place ? (fed ? 'circuit-' : 'state-') + place : fed ? '' : 'states'].filter(Boolean).join('/');
    history.replaceState(null, '', address ? '#' + address : location.pathname + location.search);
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
  Object.keys(view).forEach(function (v) { view[v].addEventListener('click', function () { f.view = v; if (!inView(f.topic)) f.topic = ''; draw(); }); });
  ['topic', 'area', 'court'].forEach(function (k) { $(k).addEventListener('change', function () { f[k] = $(k).value; draw(); }); });
  $('find').addEventListener('input', function () { f.find = this.value.trim().toLowerCase(); draw(); });
  function level(l) { f.level = l; if (l === 'state' && !f.st) f.c = ''; draw(); }
  all('.seg button').forEach(function (b) { b.addEventListener('click', function () { level(b.dataset.level); }); });
  $('other').addEventListener('click', function () { level(f.level === 'federal' ? 'state' : 'federal'); });
  $('clear').addEventListener('click', function () { f.c = f.st = ''; draw(); });
  $('godown').addEventListener('click', function (ev) { ev.preventDefault(); $('list').scrollIntoView(); });
  window.addEventListener('hashchange', function () { fromHash(); draw(); });
  document.querySelector('.controls').hidden = $('views').hidden = false;
  fromHash(); draw();
})();
