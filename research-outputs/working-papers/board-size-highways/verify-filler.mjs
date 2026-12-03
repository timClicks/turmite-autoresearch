// Independent blank-board replay for the filler in paper.md.
// It checks escape time and footprint, not the census highway detector.
// Run with: node verify-filler.mjs
import assert from 'node:assert/strict';

const rule = 'RLRRRRL';
const expected = [
  [1024, 4145548, 1020, 1021],
  [2048, 16678284, 2044, 2045],
  [4096, 66909580, 4092, 4093],
];
const dx = [0, 1, 0, -1];
const dy = [-1, 0, 1, 0];

function replay(size) {
  const cells = new Uint8Array(size * size);
  let x = size / 2, y = x, heading = 0;
  let left = x, right = x, top = y, bottom = y;
  for (let step = 1; step <= 100_000_000; step++) {
    const idx = y * size + x;
    const colour = cells[idx];
    heading = (heading + (rule[colour] === 'R' ? 1 : 3)) & 3;
    cells[idx] = (colour + 1) % rule.length;
    x += dx[heading];
    y += dy[heading];
    if (x < 0 || x >= size || y < 0 || y >= size) {
      return [size, step, right - left + 1, bottom - top + 1];
    }
    if (x < left) left = x;
    if (x > right) right = x;
    if (y < top) top = y;
    if (y > bottom) bottom = y;
  }
  throw new Error(`No escape within budget for width ${size}`);
}

console.log('board,escape_steps,footprint_width,footprint_height');
for (const row of expected) {
  const observed = replay(row[0]);
  assert.deepEqual(observed, row);
  console.log(observed.join(','));
}
