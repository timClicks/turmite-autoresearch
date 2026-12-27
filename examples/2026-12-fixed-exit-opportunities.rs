//! Prospective third arrivals. A missed opportunity belongs to the site
//! opposite the chosen destination, even if neither has been visited lately.
use rayon::prelude::*;
use std::{fmt::Write, fs, path::Path};
use turmite::{
    DIRS, Rule,
    walkers::{PatchedAnt, Walker},
};

const WORDS: [&str; 2] = ["RLLLRRLRRRLR", "RLRLLLLLLRLR"];
const BANDS: [(usize, usize); 2] = [(49152, 98304), (110592, 221184)];
const NEVER: u32 = u32::MAX;
const LONG: u32 = 1 << 23;

#[derive(Default)]
struct Cell {
    i: usize,
    born: u32,
    phase: u8,
    departures: u8,
    waiting: usize,
}
#[derive(Debug, PartialEq, Eq)]
struct Wait {
    cell: usize,
    band: usize,
    start: u32,
    hit: u32,
    misses: Vec<u32>,
    adjacent: u32,
}

struct Run {
    cells: Vec<Cell>,
    rank: Vec<usize>,
    waits: Vec<Wait>,
    side: usize,
    time: u32,
    status: &'static str,
}

fn walk<const EARLY: u32, const LATE: u32>(
    word: &str,
    seed: u64,
    side: usize,
    bands: [(usize, usize); 2],
    cap: u32,
) -> Run {
    let rule: Rule = word.parse().unwrap();
    let mut ant = PatchedAnt::new(&rule, seed, 2);
    let mut cells = vec![Cell::default()];
    let mut rank = vec![0usize; side * side];
    let mut waits: Vec<Wait> = vec![];
    let (mut x, mut y, mut h) = (0i64, 0i64, 0u8);
    let mut time = 0;
    let mut stop = NEVER;
    let status = loop {
        let half = side as i64 / 2;
        if x.abs().max(y.abs()) >= half - 2 {
            break "edge";
        }
        let i = (y + half) as usize * side + (x + half) as usize;
        if rank[i] == 0 {
            rank[i] = cells.len();
            cells.push(Cell {
                i,
                born: time,
                phase: ant.initial_cell(x, y),
                ..Cell::default()
            });
            if rank[i] == bands[1].1 {
                stop = time + LONG;
            }
        }
        let area = cells.len() - 1;
        let c = &mut cells[rank[i]];
        if c.waiting != 0 {
            waits[c.waiting - 1].hit = time;
            c.waiting = 0;
        }
        if time == stop {
            break "done";
        }
        if time == cap {
            break "cap";
        }
        time += 1;
        c.departures = c.departures.saturating_add(1);
        if c.departures == 2 {
            if let Some(band) = bands.iter().position(|&(l, r)| (l..r).contains(&area)) {
                waits.push(Wait {
                    cell: rank[i],
                    band,
                    start: time,
                    hit: NEVER,
                    misses: vec![],
                    adjacent: 0,
                });
                c.waiting = waits.len();
            }
        }
        ant.step(&mut c.phase, &mut h);
        // Count all four directions independently of which turn was made.
        for j in [i - 1, i + 1, i - side, i + side] {
            let k = cells[rank[j]].waiting;
            if k != 0 {
                let w = &mut waits[k - 1];
                if time > w.start + EARLY && time <= w.start + LATE {
                    w.adjacent += 1;
                }
            }
        }
        let (dx, dy) = DIRS[h as usize];
        let other = (i as i64 - dx as i64 - dy as i64 * side as i64) as usize;
        let w = cells[rank[other]].waiting;
        if w != 0 {
            waits[w - 1].misses.push(time);
        }
        x += dx as i64;
        y += dy as i64;
    };
    Run {
        cells,
        rank,
        waits,
        side,
        time,
        status,
    }
}

impl Run {
    // Maximum birth time over the closed diamond. Index zero keeps
    // incomplete balls unresolved, even when a hole survives until stop.
    fn depth_time(&self, radius: usize) -> Vec<u32> {
        let mut a: Vec<_> = self.cells.iter().map(|c| c.born).collect();
        a[0] = NEVER;
        let mut b = vec![NEVER; a.len()];
        for _ in 0..radius {
            for (j, c) in self.cells.iter().enumerate().skip(1) {
                let i = c.i;
                b[j] = [i - 1, i + 1, i - self.side, i + self.side]
                    .into_iter()
                    .fold(a[j], |t, k| t.max(a[self.rank[k]]));
            }
            std::mem::swap(&mut a, &mut b);
        }
        a
    }
}

#[derive(Default)]
struct Bin {
    n: u64,
    already: u64,
    pending: u64,
    // Miss bins 0, 1, 2-3, 4+ for unresolved-at-deadline and returned.
    counts: [u64; 8],
    misses: [u64; 2],
}

impl Bin {
    fn add(&mut self, w: &Wait, deadline: u32) {
        self.n += 1;
        if deadline <= w.start {
            self.already += 1;
            return;
        }
        if deadline == NEVER {
            self.pending += 1;
            return;
        }
        let m = w.misses.partition_point(|&t| t <= deadline);
        let hit = usize::from(w.hit <= deadline);
        let bin = match m {
            0 => 0,
            1 => 1,
            2..=3 => 2,
            _ => 3,
        };
        self.counts[4 * hit + bin] += 1;
        self.misses[hit] += m as u64;
    }
}

const HEADER: &str = "rule,seed,status,steps,area,band,clock,n,already,pending,w0,w1,w23,w4,h0,h1,h23,h4,miss_wait,miss_hit\n";
fn sample(dir: &Path, word: &str, seed: u64) -> String {
    let path = dir.join(format!("{word}_{seed}"));
    let done = path.with_extension("done");
    if done.exists() {
        return fs::read_to_string(done).unwrap();
    }
    let run = walk::<{ 1 << 20 }, LONG>(word, seed, 4096, BANDS, 1 << 29);
    let depth = run.depth_time(25);
    let mut rows = String::new();
    for band in 0..2 {
        for (clock, h) in [("short", 1 << 20), ("long", LONG), ("depth", 0)] {
            let mut bin = Bin::default();
            for w in run.waits.iter().filter(|w| w.band == band) {
                let end = if h == 0 {
                    depth[w.cell]
                } else if w.start + h <= run.time {
                    w.start + h
                } else {
                    NEVER
                };
                bin.add(w, end);
            }
            assert_eq!(
                bin.n,
                bin.already + bin.pending + bin.counts.iter().sum::<u64>()
            );
            write!(
                rows,
                "{word},{seed},{},{},{},{band},{clock},{},{},{}",
                run.status,
                run.time,
                run.cells.len() - 1,
                bin.n,
                bin.already,
                bin.pending
            )
            .unwrap();
            for n in bin.counts.into_iter().chain(bin.misses) {
                write!(rows, ",{n}").unwrap();
            }
            rows.push('\n');
        }
    }
    assert_eq!(run.status, "done");
    for band in 0..2 {
        let mut delays = vec![];
        let (mut quiet, mut total, mut returned) = (0, 0u64, 0);
        for w in run.waits.iter().filter(|w| w.band == band) {
            let one =
                |h| w.hit > w.start + h && w.misses.partition_point(|&t| t <= w.start + h) == 1;
            if !one(1 << 20) {
                continue;
            }
            if w.hit <= w.start + LONG {
                returned += 1;
            }
            if one(LONG) {
                delays.push(w.misses[0] - w.start);
                quiet += usize::from(w.adjacent == 0);
                total += w.adjacent as u64;
            }
        }
        delays.sort_unstable();
        let n = delays.len();
        // Twice the median avoids rounding even-sized samples.
        let twice = if n == 0 {
            String::new()
        } else {
            (delays[(n - 1) / 2] + delays[n / 2]).to_string()
        };
        writeln!(
            rows,
            "+{word},{seed},{band},{n},{quiet},{total},{twice},{returned}"
        )
        .unwrap();
    }
    let tmp = path.with_extension("tmp");
    fs::write(&tmp, &rows).unwrap();
    fs::rename(tmp, done).unwrap();
    rows
}

fn main() {
    let root = std::env::args().nth(1).unwrap();
    let root = Path::new(&root);
    let dir = root.join("scratch/adjacent");
    fs::create_dir_all(&dir).unwrap();
    let jobs: Vec<_> = WORDS
        .into_iter()
        .flat_map(|word| (202612280101..=202612280116u64).map(move |seed| (word, seed)))
        .collect();
    let rows: Vec<_> = jobs
        .par_iter()
        .map(|&(word, seed)| sample(&dir, word, seed))
        .collect();
    let mut original = HEADER.to_string();
    let mut adjacent = String::from("rule,seed,band,both,quiet,departures,twice_median,returned\n");
    for block in rows {
        for line in block.lines() {
            if let Some(s) = line.strip_prefix('+') {
                writeln!(adjacent, "{s}").unwrap();
            } else {
                writeln!(original, "{line}").unwrap();
            }
        }
    }
    save(root, "opportunities", original);
    save(root, "adjacent", adjacent);
}
fn save(root: &Path, name: &str, out: String) {
    let dest = root.join(format!("results/{name}.csv"));
    if dest.exists() {
        assert_eq!(fs::read_to_string(dest).unwrap().replace("\r\n", "\n"), out);
    } else {
        fs::write(dest, out).unwrap();
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use proptest::prelude::*;
    use turmite::reference::Ant;

    #[test]
    fn deadlines() {
        let w = Wait {
            cell: 1,
            band: 0,
            start: 10,
            hit: 30,
            adjacent: 0,
            misses: vec![11, 14, 20, 25],
        };
        let mut b = Bin::default();
        for t in [10, NEVER, 11, 14, 20, 25, 30] {
            b.add(&w, t);
        }
        assert_eq!((b.n, b.already, b.pending), (7, 1, 1));
        assert_eq!(b.counts, [0, 1, 2, 1, 0, 0, 0, 1]);
        assert_eq!(b.misses, [10, 4]);
    }

    proptest! {
        #![proptest_config(ProptestConfig::with_cases(32))]
        #[test]
        fn compare_trace(seed in any::<u64>(),rule in 0..2usize,cap in 500..4000u32){
            let word=WORDS[rule];
            let side=256;
            let r=walk::<8,128>(word,seed,side,[(1,25),(30,5000)],cap);
            let mut a=Ant::new(word.parse().unwrap());
            let patch=PatchedAnt::new(&a.rule,seed,2);
            for x in -2..=2 {for y in -2..=2{
                a.cells.insert((x,y),patch.initial_cell(x as i64,y as i64));
            }}
            let mut path=vec![a.pos];
            let mut area=vec![1];
            let mut seen=std::collections::HashSet::from([a.pos]);
            for _ in 0..cap{
                a.step();
                path.push(a.pos);
                seen.insert(a.pos);
                area.push(seen.len());
            }
            prop_assert_eq!(r.time,cap);
            prop_assert_eq!(seen.len()+1,r.cells.len());
            let mut expected=vec![];
            for (cell,c) in r.cells.iter().enumerate().skip(1){
                let pos=((c.i%side) as i32-128,(c.i/side) as i32-128);
                let visits:Vec<_>=path.iter().enumerate().filter(|&(_,p)|*p==pos).map(|(t,_)|t).collect();
                prop_assert_eq!(visits[0],c.born as usize);
                prop_assert_eq!(a.colour_at(pos),c.phase);
                if visits.len()<2 || visits[1]>=cap as usize {continue;}
                let t=visits[1];
                let band=match area[t] {1..=24=>0,30..=4999=>1,_=>continue};
                let hit=visits.get(2).map_or(NEVER,|&j|j as u32);
                let mut misses=vec![];
                let mut adjacent=0;
                // Infer the approach axis from the previous arrival,
                // independently of the simulated heading or turn table.
                let vertical=path[t-1].0==pos.0;
                for j in t+1..(hit.min(cap) as usize) {
                    let (x,y)=path[j];
                    if (x-pos.0).abs()+(y-pos.1).abs()==1 && (t+9..=t+128).contains(&j) {adjacent+=1;}
                    let eligible=if vertical {x==pos.0 && (y-pos.1).abs()==1}
                                 else {y==pos.1 && (x-pos.0).abs()==1};
                    if eligible && path[j+1]!=pos {misses.push(j as u32+1);}
                }
                expected.push(Wait{cell,band,start:t as u32+1,hit,misses,adjacent});
            }
            expected.sort_by_key(|w|w.start);
            prop_assert_eq!(&r.waits,&expected);
            for radius in [2,25]{
                let times=r.depth_time(radius);
                for (j,c) in r.cells.iter().enumerate().skip(1){
                    let mut time=0;
                    'ball:for dx in -(radius as i32)..=radius as i32{
                        let y=radius as i32-dx.abs();
                        for dy in -y..=y {
                            let x0=(c.i%side) as i32+dx;
                            let y0=(c.i/side) as i32+dy;
                            if !(0..256).contains(&x0)||!(0..256).contains(&y0){time=NEVER;break 'ball;}
                            let k=r.rank[(y0*256+x0) as usize];
                            if k==0 {time=NEVER;break 'ball;}
                            time=time.max(r.cells[k].born);
                        }
                    }
                    prop_assert_eq!(times[j],time);
                }
            }
        }
    }
}
