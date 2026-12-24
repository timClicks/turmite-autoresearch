// All geometry comes from the archived fits or the two checked double laps.
(() => {
  'use strict';

  function mount(selector, init) {
    for (const figure of document.querySelectorAll(selector)) {
      const get = s => figure.querySelector(s);
      const buttons = Array.from(figure.querySelectorAll('button'));
      const render = init(get, JSON.parse(get('script').textContent));
      let index = 0;
      const draw = () => render(index);
      buttons.forEach((button, i) => button.addEventListener('click', () => {
        index = i;
        buttons.forEach((b, j) => b.setAttribute('aria-pressed', String(j === i)));
        draw();
      }));
      figure.addEventListener('input', draw);
      get('[data-controls]').hidden = false;
      draw();
      get('[data-static]').hidden = true;
      if (selector === '[data-growth]' && window.ResizeObserver) {
        new ResizeObserver(draw).observe(get('svg'));
      }
    }
  }

  const moves = ['10⁷', '10⁸', '10⁹', '10¹⁰', '10¹¹'];
  const fmt = x => x.toFixed(2);
  const log = (row, i) => row.log_a + row.log_b * (7 + i);
  const power = (row, i) => row.pred1e7_power * 10 ** (i * row.alpha_hat);

  function plot(svg, row, errors) {
    const width = Math.max(svg.clientWidth || 600, 260);
    const height = width < 450 ? 236 : 272;
    const left = 33, dx = (width - left - 4) / 5;
    const x = i => left + dx * (i + 0.5);
    const top = 32, bottom = height - 29;
    const pairs = row.sides.map((v, i) => [log(row, i) - v, power(row, i) - v]);
    const limit = Math.ceil(Math.max(...pairs.flat().map(Math.abs)));
    const low = errors ? -limit : 30, high = errors ? limit : 80;
    const y = v => bottom - (v - low) / (high - low) * (bottom - top);
    const ticks = errors ? [-limit, -limit/2, 0, limit/2, limit] : [30, 40, 50, 60, 70, 80];
    const text = (a,b,t,cls='') => `<text x="${a}" y="${b}" class="${cls}">${t}</text>`;
    svg.setAttribute('viewBox', `0 0 ${width} ${height}`);
    svg.setAttribute('aria-label', row.rule + (errors ? ' fit errors in cells' : ' box side in cells') +
      ' at ten million through one hundred billion moves. Values in the table below.');
    let html = `<rect x="${left}" y="0" width="${dx}" height="${bottom}" fill="var(--panel)"/>`;
    html += text(x(0), 15, 'Test') + text(x(2.5), 15, errors ? 'Fit error (cells)' : 'Fitted range (cells)');
    for (const v of ticks) {
      html += `<path stroke="${v === 0 ? 'var(--ink)' : 'var(--line)'}" d="M${left} ${y(v)}H${width}"/>`;
      html += text(left - 7, y(v) + 4, v, 'tick');
    }
    moves.forEach((label, i) => { html += text(x(i), height - 7, label); });
    if (errors) {
      const bar = Math.min(dx * 0.25, 19);
      pairs.forEach((pair, i) => pair.forEach((v, j) => {
        html += `<rect x="${x(i) + (j ? 1 : -bar - 1)}" y="${Math.min(y(0), y(v))}"
          width="${bar}" height="${Math.abs(y(0) - y(v))}" class="${j ? 'power' : 'log'}">
          <title>${moves[i]} · ${j ? 'Power' : 'Log'} error ${fmt(v)}</title></rect>`;
      }));
    } else {
      for (const [curve, cls] of [[log, 'log'], [power, 'power']]) {
        const xy = Array.from({length: 101}, (_, j) => x(j/25) + ',' + y(curve(row, j/25)));
        html += `<polyline points="${xy.join(' ')}" class="${cls}"/>`;
      }
      row.sides.forEach((side, i) => {
        html += `<circle cx="${x(i)}" cy="${y(side)}" r="4"/>`;
        html += text(x(i), y(side) - 11, side, 'side');
      });
    }
    svg.innerHTML = html;
  }

  mount('[data-growth]', (get, rows) => index => {
    const row = rows[index], errors = get('input').checked;
    plot(get('svg'), row, errors);
    get('.seven-key').classList.toggle('errors', errors);
    get('.seven-result').textContent = errors
      ? 'Positive errors mean the model overestimates the box. Each pair shows log on the left and power on the right.'
      : `At 10⁷ moves ${row.rule} spans ${row.sides[0]} cells. Log predicted ${fmt(row.pred1e7_log)} and power predicted ${fmt(row.pred1e7_power)}.`;
    get('tbody').innerHTML = row.sides.map((v, i) =>
      `<tr><th scope="row">${moves[i]}</th><td>${v}</td><td>${fmt(log(row, i))}</td><td>${fmt(power(row, i))}</td></tr>`).join('');
    const mirror = row.rule === row.source ? '' : ` The census uses its mirror ${row.source}, with the same box side.`;
    get('.seven-fit').textContent = `${row.rule} · Log adds ${fmt(row.log_b)} cells per decade. The power exponent is ${row.alpha_hat}.${mirror}`;
  });

  // Deduplicate coincident images. Map (x, y) to (x, -y) for SVG only.
  const unique = cells => Array.from(new Map(cells.map(p => [p.join(), p])).values());
  const tiles = cells => cells.map(([x,y]) => `M${x-.5} ${-y-.5}h1v1h-1Z`).join('');
  mount('[data-fold]', (get, {reads, paths}) => {
    paths.sort((a, b) => b.length - a.length);
    const stages = [
      [reads[1], paths.map(p => p[0]), 'Second double lap. The marked differences lie off the path. Could a later lap reach them?'],
      [reads[0], unique(paths.map(p => p[1])), 'First double lap. Folding once maps several differences to the same site. None lands on the path.'],
      [reads[0], unique(paths.flatMap(p => p.slice(1))), 'First double lap. Even after every further fold, including the fixed points, the two sets stay disjoint.']
    ].map(([sites, marks, caption]) => {
      const seen = new Set(sites.map(p => p.join()));
      const overlap = marks.filter(p => seen.has(p.join())).length;
      return {sites: tiles(sites), marks: tiles(marks), n: sites.length, m: marks.length, overlap, caption};
    });
    const slider = get('input[type=range]');
    slider.max = paths.length;
    return index => {
      const stage = stages[index];
      get('.reads').setAttribute('d', stage.sites);
      get('.spots').setAttribute('d', stage.marks);
      get('.seven-tally').innerHTML = `<span>${stage.n.toLocaleString('en-NZ')} sites read</span>
        <span>${stage.m} ${index ? 'folded sites' : 'differences'}</span><strong>${stage.overlap} in common</strong>`;
      get('.seven-stage').textContent = stage.caption;
      const on = get('input[type=checkbox]').checked;
      get('.seven-picker').hidden = !on;
      get('.track').toggleAttribute('hidden', !on);
      const path = paths[slider.valueAsNumber - 1];
      const trail = index === 2 ? path : path.slice(0, index + 1);
      const [x, y] = trail.at(-1);
      get('.track circle').setAttribute('cx', x);
      get('.track circle').setAttribute('cy', -y);
      // The source belongs to the second footprint's coordinate frame.
      // Only positive images belong on the first footprint, with no intervening steps.
      get('.track path').setAttribute('d', index === 2 ? tiles(trail.slice(1, -1)) : '');
      get('output').textContent = slider.value + ' / ' + paths.length;
      const chain = trail.map(p => '(' + p.join(',\u00a0') + ')').join(' → ');
      slider.setAttribute('aria-valuetext', slider.value + ' of ' + paths.length + ', ' + chain);
      get('.seven-chain').textContent = chain;
    };
  });
})();
