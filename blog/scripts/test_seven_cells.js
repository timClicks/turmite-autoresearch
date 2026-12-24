// After the Jekyll build, from the repository root: node blog/scripts/test_seven_cells.js
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { JSDOM } = require('../../web/node_modules/jsdom');
const site = path.resolve(__dirname, '../_site');
const read = name => fs.readFileSync(path.join(site, name), 'utf8');
const html = read('2026/12/25/seven-cells-a-decade/index.html');
const { window } = new JSDOM(html, { runScripts: 'outside-only' });
const get = s => window.document.querySelector(s);
const click = s => get(s).click();
const growth = get('[data-growth]');
const fold = get('[data-fold]');
const payload = require('../_data/seven_cells.json');
for (const [figure, data] of [[growth, payload.shifts], [fold, payload.spiral]]) {
  assert.ok(figure.querySelector('[data-controls]').hidden);
  assert.ok(!figure.querySelector('[data-static]').hidden);
  assert.deepEqual(JSON.parse(figure.querySelector('script').textContent), data);
}
assert.ok(get('script[src$="/seven-cells.js"]'));
assert.ok(get('link[href$="/seven-cells.css"]'));
assert.ok(!read('index.html').includes('seven-cells.js'));
window.eval(read('assets/seven-cells.js'));
for (const figure of [growth, fold]) {
  assert.ok(!figure.querySelector('[data-controls]').hidden);
  assert.ok(figure.querySelector('[data-static]').hidden);
}

const rules = [...growth.querySelectorAll('button')];
assert.deepEqual(rules.map(b => b.textContent), ['RRRLL','RRLLR','RLLRR','LLRRR','LRRRL']);
for (const [i, button] of rules.entries()) {
  button.click();
  const row = payload.shifts[i];
  assert.equal(growth.querySelectorAll('[aria-pressed=true]').length, 1);
  assert.equal(button.getAttribute('aria-pressed'), 'true');
  assert.deepEqual([...growth.querySelectorAll('tbody tr')].map(tr => +tr.cells[1].textContent), row.sides);
  assert.equal(growth.querySelectorAll('circle').length, 5);
  assert.equal(growth.querySelectorAll('polyline').length, 2);
  assert.ok(!growth.querySelector('svg').innerHTML.includes('NaN'));
  if (i === 0) {
    assert.match(get('.seven-result').textContent, /35 cells.*34\.63.*36\.67/);
    assert.equal(get('tbody tr:last-child td:nth-child(3)').textContent, '63.61');
  }
  click('.seven-key input');
  assert.equal(growth.querySelectorAll('svg rect.log,svg rect.power').length, 10);
  if (i === 0) {
    assert.match(get('rect.log title').textContent, /-0\.37/);
    assert.match(get('rect.power title').textContent, /1\.67/);
  }
  click('.seven-key input');
}

// Independent check of the fold in north-positive coordinates, including fixed points.
const images = new Set();
const step = (a, lo, hi) => a < lo ? a + 4 : a > hi ? a - 4 : a;
for (const chain of payload.spiral.paths) {
  const next = ([x,y]) => [step(x,-19,17), step(y,-13,18)];
  for (let i = 1; i < chain.length; i++) {
    assert.deepEqual(chain[i], next(chain[i-1]));
    images.add(chain[i].join());
  }
  assert.deepEqual(next(chain.at(-1)), chain.at(-1));
}
assert.equal(payload.spiral.paths.length, 283);
assert.equal(images.size, 361);
assert.ok(payload.spiral.reads[0].every(p => !images.has(p.join())));
const stages = [...fold.querySelectorAll('button')];
const count = cls => fold.querySelector(cls).getAttribute('d').split('M').length - 1;
click('.seven-follow input');
for (const [i, button] of stages.entries()) {
  button.click();
  assert.equal(count('.reads'), [1792,1600,1600][i]);
  assert.equal(count('.spots'), [283,276,361][i]);
  assert.equal(get('.seven-tally strong').textContent, '0 in common');
  assert.equal(+get('.track circle').getAttribute('cy'), [32,28,12][i]);
}
// The unshifted source must not appear in the folded footprint.
assert.equal(count('.track path'), 4);
assert.ok(!get('.track path').getAttribute('d').includes('M14.5 31.5'));
const slider = get('.seven-picker input');
slider.value = '283';
slider.dispatchEvent(new window.Event('input', {bubbles:true}));
assert.equal(get('.seven-picker output').textContent, '283 / 283');
assert.ok(!get('.track').hasAttribute('hidden'));
click('.seven-follow input');
assert.ok(get('.track').hasAttribute('hidden'));
assert.match(get('.seven-result').textContent, /LRRRL/);
console.log('Seven cells: five fits, errors, fold sets, trace controls and fallbacks OK');
