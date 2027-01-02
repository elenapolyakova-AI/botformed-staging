(function () {
  'use strict';
  var TO = 'info@botformed.com', API = 'https://api.web3forms.com/submit';
  var key = document.body.dataset.formKey;
  document.documentElement.classList.add('js');

  var menu = document.querySelector('.menu'), nav = document.getElementById('nav');
  menu.addEventListener('click', function () {
    menu.setAttribute('aria-expanded', String(nav.classList.toggle('open')));
  });

  function el(tag, text, cls) {
    var n = document.createElement(tag);
    if (text) n.textContent = text;
    if (cls) n.className = cls;
    return n;
  }

  // Share links carry only this page's address and title.
  document.querySelectorAll('[data-share] a').forEach(function (a) {
    var link = document.querySelector('link[rel=canonical]').href, u = encodeURIComponent(link);
    a.href = a.dataset.to === 'linkedin' ? 'https://www.linkedin.com/sharing/share-offsite/?url=' + u
      : 'https://x.com/intent/post?url=' + u + '&text=' + encodeURIComponent(document.querySelector('h1').textContent);
    a.target = '_blank'; a.rel = 'noopener';
  });

  // Forms: deliver through Web3Forms. If that is not possible, never lose the message:
  // show the text so the visitor can email it.
  document.querySelectorAll('form.form').forEach(function (form) {
    var status = form.querySelector('.status'), button = form.querySelector('button[type=submit]'), label = button.textContent;

    function read() {
      var data = {};
      new FormData(form).forEach(function (v, k) {
        v = String(v).trim();
        if (v && k !== 'botcheck') data[k] = data[k] ? data[k] + ', ' + v : v;
      });
      return data;
    }
    function mark(input, text) {
      var box = input.closest('.field'), old = box.querySelector('.err');
      if (old) old.remove();
      box.querySelectorAll('input,textarea').forEach(function (i) { text ? i.setAttribute('aria-invalid', 'true') : i.removeAttribute('aria-invalid'); });
      if (text) { var e = el('span', text, 'err'); e.id = form.id + '-' + input.name + '-e'; box.append(e); input.setAttribute('aria-errormessage', e.id); }
    }
    function check() {
      var first = null, seen = {};
      form.querySelectorAll('[required]').forEach(function (i) {
        if (seen[i.name]) return; seen[i.name] = 1;
        var text = '';
        if (i.type === 'radio') { if (!form.querySelector('[name="' + i.name + '"]:checked')) text = 'Please choose one.'; }
        else if (!i.value.trim()) text = 'Please fill this in.';
        else if (i.type === 'email' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(i.value.trim())) text = 'Please check the email address.';
        mark(i, text);
        if (text && !first) first = i;
      });
      if (first) first.focus();
      return !first;
    }
    function show(nodes) { status.replaceChildren.apply(status, nodes); status.hidden = false; status.focus(); }
    function fallback(data) {
      var text = Object.keys(data).map(function (k) { return k.replace(/_/g, ' ') + ': ' + data[k]; }).join('\n');
      var p = el('p'), a = el('a', 'Open it in your email app'), box = el('textarea');
      a.href = 'mailto:' + TO + '?subject=' + encodeURIComponent(form.dataset.subject) + '&body=' + encodeURIComponent(text);
      p.append(a, ' or copy the text below and send it to ' + TO + '.');
      box.readOnly = true; box.rows = 7; box.value = text; box.setAttribute('aria-label', 'Your message');
      show([el('strong', 'Your message has not been sent yet.'), p, box]);
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      status.hidden = true;
      if (!check() || form.elements.botcheck.checked) return;
      var data = read();
      if (!key) { fallback(data); return; }
      button.disabled = true; button.textContent = 'Sending…';
      var stop = new AbortController(), timer = setTimeout(function () { stop.abort(); }, 20000);
      fetch(API, {
        method: 'POST', signal: stop.signal,
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(Object.assign({}, data, { access_key: key, subject: form.dataset.subject, from_name: 'botformed.com', replyto: data.email }))
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (!j.success) throw new Error('not accepted');
        form.reset();
        show([el('strong', form.dataset.done ? 'Thank you.' : 'Thank you. Your message has been sent.'), el('p', form.dataset.done || 'We aim to reply within two working days.')]);
      }).catch(function () { fallback(data); }).then(function () {
        clearTimeout(timer); button.disabled = false; button.textContent = label;
      });
    });
  });

  // Ten questions: worked out in the browser, nothing is sent or stored.
  var list = document.getElementById('checklist');
  if (list) list.addEventListener('submit', function (e) {
    e.preventDefault();
    var out = document.getElementById('result'), no = [], partly = [], open = 0;
    list.querySelectorAll('li[data-fix]').forEach(function (li) {
      var c = li.querySelector('input:checked');
      if (!c) open++;
      else if (c.value === 'Partly') partly.push(li);
      else if (c.value !== 'Yes') no.push(li);
    });
    var fixes = no.concat(partly), nodes = [];
    if (open === 10) nodes.push(el('h2', 'No answers yet'), el('p', 'Choose an answer for at least one question.'));
    else {
      nodes.push(el('h2', fixes.length ? (fixes.length === 1 ? 'One thing to work on' : fixes.length + ' things to work on') : 'No gaps in your answers'));
      if (open) nodes.push(el('p', open === 1 ? 'You left one question open.' : 'You left ' + open + ' questions open.'));
      if (fixes.length) {
        var ol = el('ol');
        fixes.forEach(function (li) { var i = el('li'); i.append(el('strong', li.querySelector('legend').textContent), el('br'), li.dataset.fix); ol.append(i); });
        nodes.push(ol);
      } else nodes.push(el('p', 'Ask a colleague in another team to answer the same questions, and compare.'));
      var p = el('p', '', 'buttons'), print = el('button', 'Print or save as PDF', 'btn quiet'), a = el('a', 'Ask about the AI check', 'btn');
      print.type = 'button'; print.addEventListener('click', function () { window.print(); });
      a.href = 'contact.html#ai-check'; p.append(a, print); nodes.push(p);
    }
    out.replaceChildren.apply(out, nodes); out.hidden = false; out.focus();
  });
})();
