/* Viewer for the Academy's interactive lesson figures.

   The Academy draws one finished picture per step (frames) and the sync writes the steps of a figure into the
   page as data-interactive on its <figure>. This script draws nothing and computes nothing: it adds one control
   (a slider for an ordered quantity, a row of buttons for named states), exchanges the picture and shows the
   texts of the step. Nothing is fetched until the reader touches the control. Without script, or when the data
   is not what this viewer knows, the plain figure stands. */
(function () {
  'use strict';
  var KNOWN_VERSION = '1.0';
  var zh = (document.documentElement.lang || '').toLowerCase().indexOf('zh') === 0;

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined) node.textContent = text;          // always as text, never as markup
    return node;
  }

  // The file of a step: the name the page shows for the plain figure, with the leading figure name replaced.
  function frameUrl(url, figure, frame) {
    var cut = url.lastIndexOf('/') + 1, name = url.slice(cut);
    if (name.indexOf(figure + '.') !== 0) return null;
    return url.slice(0, cut) + frame + name.slice(figure.length);
  }

  function setUp(figure, index) {
    var data;
    try { data = JSON.parse(figure.getAttribute('data-interactive')); } catch (e) { return; }
    var img = figure.querySelector('picture img'), source = figure.querySelector('picture source');
    if (!data || data.version !== KNOWN_VERSION || !img || !Array.isArray(data.steps) || data.steps.length < 2) return;
    if (data.kind !== 'range' && data.kind !== 'steps') return;
    var plainSrc = img.getAttribute('src'), plainSet = source ? source.getAttribute('srcset') : null;
    if (!frameUrl(plainSrc, data.figure, data.figure)) return;

    var id = 'afig-' + data.id + '-' + index, current = data.default, token = 0, touched = false;
    var box = el('div', 'afig-control');
    var row = el('div', 'afig-control-row');
    var value = el('output', 'afig-control-value', data.steps[current].value);
    var readouts = el('dl', 'afig-readouts');
    var live = el('p', 'afig-control-live');
    live.setAttribute('aria-live', 'polite');
    live.setAttribute('aria-atomic', 'true');
    var control, buttons = [];

    function wide() { return !(source && img.currentSrc && /\.narrow\.svg(\?|$)/.test(img.currentSrc)); }
    function urlOf(step, narrow) { return frameUrl(narrow ? plainSet : plainSrc, data.figure, data.steps[step].frame); }
    function preload(step) {
      if (step < 0 || step >= data.steps.length) return;
      var probe = new Image();
      probe.src = urlOf(step, !wide());
    }
    function describe(step) {
      var s = data.steps[step];
      return [data.label + (zh ? '：' : ': ') + s.value].concat(s.readouts.map(function (r) { return r[0] + ' ' + r[1]; })).join(zh ? '；' : '; ');
    }
    function showTexts(step) {
      var s = data.steps[step];
      value.textContent = s.value;
      var cells = readouts.querySelectorAll('dd');
      s.readouts.forEach(function (r, i) { if (cells[i]) cells[i].textContent = r[1]; });
      if (control) control.setAttribute('aria-valuetext', s.value);
      buttons.forEach(function (b, i) { b.setAttribute('aria-pressed', i === step ? 'true' : 'false'); });
    }
    function show(step) {
      if (step === current) return;
      var mine = ++token, narrow = !wide(), probe = new Image();
      figure.classList.add('afig-loading');
      probe.onload = function () {
        if (mine !== token) return;                              // a later step was asked for meanwhile
        if (source) source.setAttribute('srcset', urlOf(step, true));
        img.setAttribute('src', urlOf(step, false));
        img.setAttribute('alt', data.steps[step].alt);
        current = step;
        showTexts(step);
        live.textContent = describe(step);
        figure.classList.remove('afig-loading');
        preload(step - 1); preload(step + 1);
      };
      probe.onerror = function () {                              // the picture that was shown stays
        if (mine !== token) return;
        figure.classList.remove('afig-loading');
        showTexts(current);
        if (control) control.value = String(current);
      };
      probe.src = urlOf(step, narrow);
    }
    function firstTouch() {
      if (touched) return;
      touched = true;
      img.removeAttribute('loading');
      preload(current - 1); preload(current + 1);
    }

    if (data.kind === 'range') {
      var label = el('label', 'afig-control-label', data.label);
      label.setAttribute('for', id);
      control = el('input', 'afig-control-range');
      control.type = 'range'; control.id = id; control.min = '0'; control.max = String(data.steps.length - 1);
      control.step = '1'; control.value = String(current);
      control.setAttribute('aria-valuetext', data.steps[current].value);
      value.setAttribute('for', id);
      control.addEventListener('input', function () {
        var s = data.steps[Number(control.value)];
        value.textContent = s.value;                             // the value follows the thumb at once
        control.setAttribute('aria-valuetext', s.value);
        show(Number(control.value));
      });
      var ends = el('span', 'afig-control-ends');
      ends.setAttribute('aria-hidden', 'true');
      ends.appendChild(el('span', '', data.steps[0].value));
      ends.appendChild(el('span', '', data.steps[data.steps.length - 1].value));
      var track = el('div', 'afig-control-track');
      track.appendChild(control); track.appendChild(ends);
      row.appendChild(label); row.appendChild(track); row.appendChild(value);
    } else {
      var group = el('div', 'afig-control-steps');
      group.setAttribute('role', 'group');
      group.setAttribute('aria-label', data.label);
      row.appendChild(el('span', 'afig-control-label', data.label));
      data.steps.forEach(function (s, i) {
        var b = el('button', 'afig-control-step', s.value);
        b.type = 'button';
        b.setAttribute('aria-pressed', i === current ? 'true' : 'false');
        b.addEventListener('click', function () { show(i); });
        buttons.push(b); group.appendChild(b);
      });
      row.appendChild(group);
      value = el('span');                                        // the pressed button already names the state
    }
    ['pointerdown', 'focusin', 'keydown'].forEach(function (type) { box.addEventListener(type, firstTouch, { passive: true }); });

    data.steps[current].readouts.forEach(function (r) {
      var cell = el('div', 'afig-readout');
      cell.appendChild(el('dt', '', r[0])); cell.appendChild(el('dd', '', r[1]));
      readouts.appendChild(cell);
    });
    box.appendChild(row);
    if (data.steps[current].readouts.length) box.appendChild(readouts);
    box.appendChild(live);
    figure.appendChild(box);
    figure.classList.add('afig-interactive');
  }

  function start() {
    Array.prototype.forEach.call(document.querySelectorAll('figure[data-interactive]'), setUp);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
