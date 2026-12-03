// Independent blank-board replay for the filler in paper.md.
// It checks escape time, footprint and a failed continuation of an archived tail.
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

// On the 2,048 board, test the period and onset reported on the 1,024 board.
const tailPeriod = 16;
const tailOnset = 4_141_534;
const smallExit = expected[0][1];
const tailDrift = [0, 4];

function replay(size) {
  const cells = new Uint8Array(size * size);
  let x = size / 2, y = x, heading = 0;
  let left = x, right = x, top = y, bottom = y;
  const history = size === 2048 ? new Int32Array(2 * tailPeriod) : null;
  let crossedSmall = null;
  let mismatch = null;
  for (let step = 1; step <= 100_000_000; step++) {
    const idx = y * size + x;
    const colour = cells[idx];
    heading = (heading + (rule[colour] === 'R' ? 1 : 3)) & 3;
    cells[idx] = (colour + 1) % rule.length;
    x += dx[heading];
    y += dy[heading];
    if (history && !mismatch) {
      const slot = 2 * (step % tailPeriod);
      const cx = x - size / 2, cy = y - size / 2;
      if (!crossedSmall && (cx < -512 || cx >= 512 || cy < -512 || cy >= 512)) {
        crossedSmall = [step, cx, cy];
      }
      if (step >= tailOnset + tailPeriod) {
        const shiftX = x - history[slot], shiftY = y - history[slot + 1];
        if (shiftX !== tailDrift[0] || shiftY !== tailDrift[1]) {
          mismatch = [step, shiftX, shiftY];
        }
      }
      history[slot] = x;
      history[slot + 1] = y;
    }
    if (x < 0 || x >= size || y < 0 || y >= size) {
      if (history) {
        assert.deepEqual(crossedSmall, [smallExit, -508, 512]);
        assert.deepEqual(mismatch, [smallExit + 4, 0, 2]);
      }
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
console.log('First period-16 drift mismatch at step 4145552: (0,2), expected (0,4)');
