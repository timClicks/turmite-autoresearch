//! RLLRRLLLLLLL fast-front and paired defect study; registration: experiments/active/2027-01-rllrrlllllll-fast-front.
use rayon::prelude::*;
use std::collections::HashMap;
use std::fmt::Write as _;
use std::fs;
use std::path::Path;
use turmite::walkers::{AntWalker, PatchedAnt, RandomWalk, Rotor, Walker};
use turmite::{DIRS, Rule};

const TILE: usize = 64;
// Below u32::MAX, so a per-cell departure count cannot overflow.
const CAP: u64 = 1_000_000_000;
const HEADER: &str = "arm,walker,seed,a,tau_start,tau_end,duration,b,u0,u25,u50,u75,g,o,z,n,top,box,v2,q,qdx,qdy,top2,edit";
const SHIFTS: [(i32, i32); 12] = [
    (1, 0), (2, 0), (3, 0), (0, 1), (0, 2), (0, 3),
    (1, 1), (1, -1), (2, 1), (2, -1), (1, 2), (1, -2),
];

fn compact_fast(a: usize, duration: u64, z: f64, side: i32) -> bool {
    duration as f64 / a as f64 <= 4.0
        && z >= 0.30
        && side as f64 / ((2 * a) as f64).sqrt() <= 1.25
}

// The registered target word: R at colours 0, 3 and 4.
fn reversed_colour(colour: u8) -> u8 {
    if b"RLLRRLLLLLLL"[colour as usize] == b'R' { 1 } else { 0 }
}

#[derive(Clone)]
struct Cell {
    // Coordinates let the oracle check the final colour at every discovered cell.
    x: i32,
    y: i32,
    colour: u8,
    count: u32,
}

struct Board<W: Walker> {
    walker: W,
    tiles: Vec<Vec<u32>>,
    lookup: HashMap<(i32, i32), usize>,
    tile: usize,
    tile_key: (i32, i32),
    cells: Vec<Cell>,
    current: usize,
    x: i32,
    y: i32,
    heading: u8,
    t: u64,
    bounds: (i32, i32, i32, i32),
}

impl<W: Walker> Board<W> {
    fn new(walker: W) -> Self {
        let mut b = Board {
            walker,
            tiles: Vec::new(),
            lookup: HashMap::new(),
            tile: 0,
            tile_key: (0, 0),
            cells: Vec::new(),
            current: 0,
            x: 0,
            y: 0,
            heading: 0,
            t: 0,
            bounds: (0, 0, 0, 0),
        };
        b.arrive(0, 0);
        b
    }

    #[inline]
    fn arrive(&mut self, x: i32, y: i32) {
        let key = (x.div_euclid(TILE as i32), y.div_euclid(TILE as i32));
        if self.tiles.is_empty() || key != self.tile_key {
            let next = self.tiles.len();
            let id = *self.lookup.entry(key).or_insert(next);
            if id == next {
                self.tiles.push(vec![0; TILE * TILE]);
            }
            self.tile = id;
            self.tile_key = key;
        }
        let local = y.rem_euclid(TILE as i32) as usize * TILE + x.rem_euclid(TILE as i32) as usize;
        let mut id = self.tiles[self.tile][local];
        if id == 0 {
            let colour = self.walker.initial_cell(x as i64, y as i64);
            self.cells.push(Cell { x, y, colour, count: 0 });
            id = u32::try_from(self.cells.len()).unwrap();
            self.tiles[self.tile][local] = id;
            self.bounds.0 = self.bounds.0.min(x);
            self.bounds.1 = self.bounds.1.max(x);
            self.bounds.2 = self.bounds.2.min(y);
            self.bounds.3 = self.bounds.3.max(y);
        }
        self.current = id as usize - 1;
        self.x = x;
        self.y = y;
    }

    fn colour_at(&self, x: i32, y: i32) -> Option<u8> {
        let key = (x.div_euclid(TILE as i32), y.div_euclid(TILE as i32));
        let tile = if key == self.tile_key && !self.tiles.is_empty() {
            self.tile
        } else {
            *self.lookup.get(&key)?
        };
        let local = y.rem_euclid(TILE as i32) as usize * TILE + x.rem_euclid(TILE as i32) as usize;
        let id = self.tiles[tile][local];
        (id != 0).then(|| self.cells[id as usize - 1].colour)
    }

    fn front(&self, a: usize) -> Front {
        let mut v2 = 0usize;
        let mut hist = [0usize; 256];
        let mut equal = [0usize; 12];
        let mut pairs = [0usize; 12];
        for c in &self.cells[a..2 * a] {
            v2 += usize::from(c.count == 2);
            hist[c.colour as usize] += 1;
            for (j, &(dx, dy)) in SHIFTS.iter().enumerate() {
                if let Some(other) = self.colour_at(c.x + dx, c.y + dy) {
                    pairs[j] += 1;
                    equal[j] += usize::from(other == c.colour);
                }
            }
        }
        let mut q = 0.0;
        let mut shift = SHIFTS[0];
        for j in 0..SHIFTS.len() {
            if pairs[j] > 0 {
                let value = equal[j] as f64 / pairs[j] as f64;
                if value > q {
                    q = value;
                    shift = SHIFTS[j];
                }
            }
        }
        let mut sorted = hist;
        sorted.sort_unstable_by(|x, y| y.cmp(x));
        Front {
            v2: v2 as f64 / a as f64,
            q,
            shift,
            top2: (sorted[0] + sorted[1]) as f64 / a as f64,
        }
    }

    #[inline]
    fn step(&mut self) {
        let c = &mut self.cells[self.current];
        c.count += 1;
        self.walker.step(&mut c.colour, &mut self.heading);
        let (dx, dy) = DIRS[self.heading as usize];
        self.t += 1;
        self.arrive(self.x + dx, self.y + dy);
    }
}

#[derive(Clone, Debug, PartialEq)]
struct Stats {
    duration: u64,
    b: f64,
    u: [f64; 4],
    g: f64,
    o: f64,
    z: f64,
    n: f64,
    top: f64,
}

fn stats(counts: &[u32]) -> Stats {
    assert!(counts.len() >= 8 && counts.len().is_multiple_of(2));
    let a = counts.len() / 2;
    let mut sorted = counts.to_vec();
    sorted.sort_unstable_by(|x, y| y.cmp(x));
    let duration: u64 = counts.iter().map(|&v| v as u64).sum();
    assert!(duration > 0);
    let root = (a as f64).sqrt();
    let mut u = [0.0f64; 4];
    for (k, p) in [0.0, 0.25, 0.5, 0.75].iter().enumerate() {
        for (i, &v) in sorted.iter().enumerate() {
            let value = v as f64 / root / (a as f64 / (i + 1) as f64).powf(*p);
            u[k] = u[k].max(value);
        }
    }
    let sum = |s: &[u32]| s.iter().map(|&v| v as u64).sum::<u64>() as f64;
    Stats {
        duration,
        b: sorted[a / 2 - 1] as f64 / root,
        u,
        g: duration as f64 / (a as f64 * root),
        o: sum(&counts[..a / 4]) * 8.0 / duration as f64,
        z: counts.iter().filter(|&&v| v == 0).count() as f64 / counts.len() as f64,
        n: sum(&counts[a..]) / duration as f64,
        top: sum(&sorted[..(a / 64).max(1)]) / duration as f64,
    }
}

fn make(name: &str, seed: u64) -> WalkerKind {
    match name {
        "rotor" => WalkerKind::Rotor(Rotor { seed }),
        "rw" => WalkerKind::Rw(RandomWalk { state: seed }),
        _ if name.starts_with("blank:") => {
            let rule: Rule = name[6..].parse().unwrap();
            WalkerKind::Ant(AntWalker::new(&rule))
        }
        _ => {
            let rule: Rule = name.parse().unwrap();
            WalkerKind::Patch(PatchedAnt::new(&rule, seed, 2))
        }
    }
}

enum WalkerKind {
    Rotor(Rotor),
    Rw(RandomWalk),
    Ant(AntWalker),
    Patch(PatchedAnt),
}

impl Walker for WalkerKind {
    const RANDOM_INIT: bool = true;
    #[inline]
    fn initial_cell(&self, x: i64, y: i64) -> u8 {
        match self {
            Self::Rotor(w) => w.initial_cell(x, y),
            Self::Rw(w) => w.initial_cell(x, y),
            Self::Ant(w) => w.initial_cell(x, y),
            Self::Patch(w) => w.initial_cell(x, y),
        }
    }
    #[inline(always)]
    fn step(&mut self, cell: &mut u8, heading: &mut u8) {
        match self {
            Self::Rotor(w) => w.step(cell, heading),
            Self::Rw(w) => w.step(cell, heading),
            Self::Ant(w) => w.step(cell, heading),
            Self::Patch(w) => w.step(cell, heading),
        }
    }
}

#[derive(Clone, Debug, PartialEq)]
struct Front {
    v2: f64,
    q: f64,
    shift: (i32, i32),
    top2: f64,
}

struct Band {
    a: usize,
    start: u64,
    end: u64,
    s: Stats,
    side: i32,
    front: Front,
    edit: i16, // -1: no edit; otherwise the colour written
}

impl Band {
    fn fast(&self) -> bool {
        compact_fast(self.a, self.s.duration, self.s.z, self.side)
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum Mode {
    Base,
    FastDefect,
    MixedDefect,
    #[cfg(test)]
    Forced(usize),
    #[cfg(test)]
    Sham(usize),
}

impl Mode {
    fn label(&self) -> &'static str {
        match self {
            Mode::Base => "base",
            Mode::FastDefect => "fast_defect",
            Mode::MixedDefect => "mixed_defect",
            #[cfg(test)]
            Mode::Sham(_) => "base",
            #[cfg(test)]
            Mode::Forced(_) => "forced",
        }
    }
}

fn run<W: Walker>(
    board: &mut Board<W>,
    first: usize,
    last: usize,
    cap: u64,
    mut observe: impl FnMut(&Board<W>),
) -> (Vec<Band>, bool) {
    run_mode(board, first, last, cap, Mode::Base, |b| observe(b))
}

fn run_mode<W: Walker>(
    board: &mut Board<W>,
    first: usize,
    last: usize,
    cap: u64,
    mode: Mode,
    mut observe: impl FnMut(&Board<W>),
) -> (Vec<Band>, bool) {
    let mut bands: Vec<Band> = Vec::new();
    let mut a = first;
    let mut start = 0;
    let mut began = false;
    loop {
        let area = board.cells.len();
        if (!began && area == a) || (began && area == 2 * a) {
            if began {
                let counts: Vec<u32> = board.cells.iter().map(|c| c.count).collect();
                let s = stats(&counts);
                assert_eq!(s.duration, board.t - start);
                let bb = board.bounds;
                let front = board.front(a);
                let side = (bb.1 - bb.0 + 1).max(bb.3 - bb.2 + 1);
                let fast = compact_fast(a, s.duration, s.z, side);
                let previous_fast = bands.iter().any(|b| b.fast());
                let final_band = 2 * a > last;
                let trigger = !final_band
                    && match mode {
                        Mode::Base => false,
                        Mode::FastDefect => fast && !previous_fast && a <= (1 << 16),
                        Mode::MixedDefect => a == (1 << 12) && !fast && !previous_fast,
                        #[cfg(test)]
                        Mode::Forced(at) | Mode::Sham(at) => area == at,
                    };
                let mut edit = -1i16;
                #[cfg(test)]
                let apply = trigger && !matches!(mode, Mode::Sham(_));
                #[cfg(not(test))]
                let apply = trigger;
                if apply {
                    let c = board.current;
                    let colour = reversed_colour(board.cells[c].colour);
                    board.cells[c].colour = colour;
                    edit = colour as i16;
                }
                bands.push(Band {
                    a,
                    start,
                    end: board.t,
                    s,
                    side,
                    front,
                    edit,
                });
                if final_band {
                    return (bands, true);
                }
                a *= 2;
            }
            began = true;
            start = board.t;
            for c in &mut board.cells {
                c.count = 0;
            }
        }
        if board.t == cap {
            return (bands, false);
        }
        board.step();
        observe(board);
    }
}

fn append_run(text: &mut String, name: &str, seed: u64, mode: Mode, board: &Board<WalkerKind>, bands: &[Band], complete: bool) {
    for b in bands {
        let s = &b.s;
        writeln!(
            text,
            "{},{},{},{},{},{},{},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{},{},{:.12},{}",
            mode.label(), name, seed, b.a, b.start, b.end, s.duration, s.b,
            s.u[0], s.u[1], s.u[2], s.u[3], s.g, s.o, s.z, s.n, s.top,
            b.side as f64 / ((2 * b.a) as f64).sqrt(),
            b.front.v2, b.front.q, b.front.shift.0, b.front.shift.1, b.front.top2, b.edit
        ).unwrap();
    }
    writeln!(
        text,
        "# arm={},status={},steps={},area={},cap={CAP},first=1024,last=262144",
        mode.label(),
        if complete { "complete" } else { "capped" },
        board.t,
        board.cells.len()
    ).unwrap();
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    assert_eq!(args.len(), 3, "usage: 2027-01-rllrrlllllll-fast-front EXPERIMENT_DIR calibration|target");
    let dir = Path::new(&args[1]);
    let stage = args[2].as_str();
    assert!(stage == "calibration" || stage == "target");
    if stage == "target" {
        let gate = fs::read_to_string(dir.join("results/calibration_gate.txt"))
            .expect("calibration gate missing");
        assert_eq!(gate.trim(), "PASS", "calibration gate did not pass");
    }
    let spec = fs::read_to_string(dir.join("specs.csv")).unwrap();
    let out = dir.join("results").join(stage);
    fs::create_dir_all(&out).unwrap();
    let jobs: Vec<(String, u64)> = spec
        .lines()
        .skip(1)
        .filter(|l| !l.is_empty())
        .filter_map(|l| {
            let f: Vec<&str> = l.split(',').collect();
            assert_eq!(f.len(), 3);
            (f[0] == stage).then(|| (f[1].to_string(), f[2].parse().unwrap()))
        })
        .collect();
    jobs.par_iter().for_each(|(name, seed)| {
        let stem = format!("{}_{}", name.replace(':', "-"), seed);
        let file = out.join(format!("{stem}.csv"));
        let done = out.join(format!("{stem}.done"));
        if done.exists() {
            let marker = fs::read_to_string(&done).unwrap();
            let data = fs::read(&file).unwrap();
            assert_eq!(marker, fingerprint(&data), "checkpoint mismatch for {stem}");
            return;
        }
        let mut board = Board::new(make(name, *seed));
        let (bands, complete) = run(&mut board, 1 << 10, 1 << 18, CAP, |_| {});
        let mut text = String::from(HEADER);
        text.push('\n');
        append_run(&mut text, name, *seed, Mode::Base, &board, &bands, complete);
        let mut total_bands = bands.len();
        let mut total_steps = board.t;
        let mut modes = Vec::new();
        if name == "RLLRRLLLLLLL" {
            if let Some(first) = bands.iter().find(|b| b.fast()) {
                if first.a <= (1 << 16) {
                    modes.push(Mode::FastDefect);
                }
            }
            let early: Vec<&Band> = bands.iter().filter(|b| b.a <= (1 << 12)).collect();
            if early.len() == 3 && !early.iter().any(|b| b.fast()) {
                modes.push(Mode::MixedDefect);
            }
        }
        drop(board);
        for mode in modes {
            let mut branch = Board::new(make(name, *seed));
            let (bb, bc) = run_mode(&mut branch, 1 << 10, 1 << 18, CAP, mode, |_| {});
            let at = bb.iter().position(|b| b.edit >= 0).expect("eligible branch must edit");
            for i in 0..=at {
                assert_eq!(bb[i].end, bands[i].end, "branch prefix differs");
                assert_eq!(bb[i].s, bands[i].s, "branch prefix differs");
                assert_eq!(bb[i].front, bands[i].front, "branch prefix differs");
            }
            append_run(&mut text, name, *seed, mode, &branch, &bb, bc);
            total_bands += bb.len();
            total_steps += branch.t;
        }
        fs::write(&file, &text).unwrap();
        fs::write(&done, fingerprint(text.as_bytes())).unwrap();
        eprintln!("{stem}: {} bands, {} steps", total_bands, total_steps);
    });
}

// Checkpoint integrity only; committed provenance also records SHA-256.
fn fingerprint(data: &[u8]) -> String {
    let mut h = 0xcbf29ce484222325u64;
    for &b in data {
        h ^= b as u64;
        h = h.wrapping_mul(0x100000001b3);
    }
    format!("fnv1a64:{h:016x}\n")
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::BTreeMap;
    use turmite::reference;

    // Independent path-based reconstruction: scan departure positions for each interval.
    fn verify(path: &[((i32, i32), usize)], bands: &[Band]) {
        assert!(!bands.is_empty());
        for band in bands {
            let mut order = Vec::new();
            let mut index = BTreeMap::new();
            for &(p, _) in &path[..=band.end as usize] {
                if !index.contains_key(&p) {
                    index.insert(p, order.len());
                    order.push(p);
                }
            }
            assert_eq!(order.len(), 2 * band.a);
            let mut counts = vec![0u32; order.len()];
            for &(p, _) in &path[band.start as usize..band.end as usize] {
                counts[index[&p]] += 1;
            }
            let mut ranked = counts.clone();
            ranked.sort_by(|a, b| b.cmp(a));
            let a = band.a as f64;
            assert_eq!(band.s.duration, band.end - band.start);
            assert!((band.s.b - ranked[band.a / 2 - 1] as f64 / a.sqrt()).abs() < 1e-12);
            let mut u = [0.0f64; 4];
            for (j, &v) in ranked.iter().enumerate() {
                for (k, p) in [0.0, 0.25, 0.5, 0.75].into_iter().enumerate() {
                    u[k] = u[k].max(v as f64 / a.sqrt() * ((j + 1) as f64 / a).powf(p));
                }
            }
            for k in 0..4 {
                assert!((band.s.u[k] - u[k]).abs() < 1e-12);
            }
            let d = (band.end - band.start) as f64;
            let old: u32 = counts[..band.a / 4].iter().sum();
            let new: u32 = counts[band.a..].iter().sum();
            assert!((band.s.o - 8.0 * old as f64 / d).abs() < 1e-12);
            assert!((band.s.n - new as f64 / d).abs() < 1e-12);
            assert!((band.s.g - d / a.powf(1.5)).abs() < 1e-12);
            assert_eq!(band.s.z, counts.iter().filter(|&&c| c == 0).count() as f64 / counts.len() as f64);
            let top: u32 = ranked[..(band.a / 64).max(1)].iter().sum();
            assert!((band.s.top - top as f64 / d).abs() < 1e-12);
            let a = band.a;
            let twos = counts[a..].iter().filter(|&&c| c == 2).count();
            assert_eq!(band.front.v2, twos as f64 / a as f64);
        }
    }


    fn expected_front(order: &[(i32, i32)], cells: &HashMap<(i32, i32), u8>) -> Front {
        let a = order.len() / 2;
        let known: std::collections::HashSet<(i32, i32)> = order.iter().copied().collect();
        let colour = |p: (i32, i32)| cells.get(&p).copied().unwrap_or(0);
        let mut best = 0.0f64;
        let mut shift = (1, 0);
        for &(dx, dy) in &SHIFTS {
            let mut same = 0;
            let mut total = 0;
            for &p in &order[a..] {
                let other = (p.0 + dx, p.1 + dy);
                if known.contains(&other) {
                    total += 1;
                    if colour(p) == colour(other) {
                        same += 1;
                    }
                }
            }
            if total > 0 && same as f64 / total as f64 > best {
                best = same as f64 / total as f64;
                shift = (dx, dy);
            }
        }
        let mut frequencies = BTreeMap::new();
        for &p in &order[a..] {
            *frequencies.entry(colour(p)).or_insert(0usize) += 1;
        }
        let mut f: Vec<usize> = frequencies.into_values().collect();
        f.sort_unstable_by(|x, y| y.cmp(x));
        Front {
            v2: 0.0,
            q: best,
            shift,
            top2: (f[0] + f.get(1).copied().unwrap_or(0)) as f64 / a as f64,
        }
    }

    #[test]
    fn ants_match_reference_step_for_step() {
        for word in ["RL", "RRLLR", "RLRLRRL", "RLRLRLLL", "RLLLLRLLRLRL", "RLLLRRLRRRLR", "RLLRRLLLLLLL", "RLRLLLLLLRLR"] {
            for seed in 20261230000u64..=20261230002 {
                let rule: Rule = word.parse().unwrap();
                let mut oracle = reference::Ant::new(rule.clone());
                let name = if seed == 20261230000 {
                    format!("blank:{word}")
                } else {
                    for x in -2..=2 {
                        for y in -2..=2 {
                            let key = ((x as u32 as u64) << 32) | (y as u32 as u64);
                            let c = (turmite::walkers::mix64(
                                turmite::walkers::mix64(seed ^ 0x5851_F42D_4C95_7F2D) ^ key
                            ) % rule.len() as u64) as u8;
                            if c != 0 {
                                oracle.cells.insert((x, y), c);
                            }
                        }
                    }
                    word.to_string()
                };
                let mut board = Board::new(make(&name, seed));
                let mut path = vec![((0, 0), 1)];
                let mut snapshots = Vec::new();
                let mut order = vec![(0, 0)];
                let mut seen = std::collections::HashSet::from([(0, 0)]);
                let (bands, complete) = run(&mut board, 16, 128, 1_000_000, |b| {
                    oracle.step();
                    assert_eq!((b.x, b.y), oracle.pos);
                    assert_eq!(b.heading, oracle.heading);
                    assert_eq!(b.t, oracle.steps);
                    assert_eq!(b.cells[b.current].colour, oracle.colour_at(oracle.pos));
                    path.push((oracle.pos, b.cells.len()));
                    if seen.insert(oracle.pos) {
                        order.push(oracle.pos);
                        if order.len() >= 32 && order.len().is_power_of_two() {
                            snapshots.push(expected_front(&order, &oracle.cells));
                        }
                    }
                });
                assert!(complete, "{name} {seed}");
                for c in &board.cells {
                    assert_eq!(c.colour, oracle.colour_at((c.x, c.y)));
                }
                for (snap, band) in snapshots.iter_mut().zip(&bands) {
                    let mut c: BTreeMap<(i32, i32), u32> = BTreeMap::new();
                    for &(p, _) in &path[band.start as usize..band.end as usize] {
                        *c.entry(p).or_insert(0) += 1;
                    }
                    snap.v2 = order[band.a..2 * band.a].iter()
                        .filter(|p| c.get(p).copied().unwrap_or(0) == 2).count() as f64 / band.a as f64;
                }
                assert_eq!(snapshots, bands.iter().map(|b| b.front.clone()).collect::<Vec<_>>());
                verify(&path, &bands);
            }
        }
    }

    #[test]
    fn control_walkers_match_reference_step_for_step() {
        for seed in 20261230001u64..=20261230003 {
            let mut oracle = reference::Rotor::new(seed);
            let mut board = Board::new(make("rotor", seed));
            let mut path = vec![((0, 0), 1)];
            let (bands, complete) = run(&mut board, 16, 128, 1_000_000, |b| {
                oracle.step();
                assert_eq!((b.x, b.y), oracle.pos);
                assert_eq!(b.heading, oracle.arrows[&path.last().unwrap().0]);
                path.push((oracle.pos, b.cells.len()));
            });
            assert!(complete);
            for (&p, &arrow) in &oracle.arrows {
                let c = board.cells.iter().find(|c| (c.x, c.y) == p).unwrap();
                assert_eq!(c.colour, arrow);
            }
            verify(&path, &bands);

            let mut oracle = reference::RandomWalk::new(seed);
            let mut board = Board::new(make("rw", seed));
            let mut path = vec![((0, 0), 1)];
            let (bands, complete) = run(&mut board, 16, 512, 1_000_000, |b| {
                oracle.step();
                assert_eq!((b.x, b.y), oracle.pos);
                path.push((oracle.pos, b.cells.len()));
            });
            assert!(complete);
            verify(&path, &bands);
        }
    }

    #[test]
    fn synthetic_profiles() {
        let a = 64usize;
        let uniform = stats(&vec![8; 2 * a]);
        assert_eq!(uniform.b, 1.0);
        assert_eq!(uniform.u[0], 1.0);
        assert_eq!(uniform.o, 1.0);
        assert_eq!(uniform.g, 2.0);
        assert_eq!(uniform.z, 0.0);
        assert_eq!(uniform.n, 0.5);
        assert_eq!(uniform.top, 1.0 / 128.0);
        // Beyond j=A the p>0 envelope is below sqrt(A), so uniform counts
        // attain U_p at the final rank.
        for (k, p) in [0.25f64, 0.5, 0.75].into_iter().enumerate() {
            assert!((uniform.u[k + 1] - 2.0f64.powf(p)).abs() < 1e-12);
        }

        let mut hot = vec![0u32; 2 * a];
        hot[0] = 640;
        let h = stats(&hot);
        assert_eq!(h.b, 0.0);
        assert_eq!(h.u[0], 80.0);
        assert!((h.u[2] - 10.0).abs() < 1e-12);
        assert_eq!(h.top, 1.0);
        assert_eq!(h.z, 127.0 / 128.0);

        // New cells alone receive departures: the old interior is abandoned.
        let mut outer = vec![0u32; 2 * a];
        outer[a..].fill(8);
        let o = stats(&outer);
        assert_eq!(o.o, 0.0);
        assert_eq!(o.n, 1.0);
        assert_eq!(o.b, 1.0);

        let half = stats(&(1..=2 * a).map(|j| (64.0 / (j as f64).sqrt()).round() as u32).collect::<Vec<_>>());
        // rank 1: 64/8 / 8 = 1; later values remain near one under p=1/2.
        assert!((half.u[2] - 1.0).abs() < 0.1);
        let harmonic = stats(&(1..=2 * a).map(|j| (4096 / j) as u32).collect::<Vec<_>>());
        assert!((harmonic.u[0] - 512.0).abs() < 1e-12);
        assert!((harmonic.u[2] - 64.0).abs() < 1e-12);
    }

    #[test]
    fn capped_run_retains_completed_bands() {
        let mut board = Board::new(make("rw", 20261230001));
        let (bands, complete) = run(&mut board, 16, 512, 100, |_| {});
        assert!(!complete);
        assert_eq!(board.t, 100);
        assert!(!bands.is_empty());
        assert_eq!(bands[0].a, 16);
    }

    #[test]
    fn edited_and_unedited_branches_match_reference() {
        for seed in 20261230001u64..=20261230003 {
            let rule: Rule = "RLLRRLLLLLLL".parse().unwrap();
            for mode in [Mode::Base, Mode::Forced(32), Mode::Sham(32), Mode::Forced(64)] {
                let mut oracle = reference::Ant::new(rule.clone());
                for x in -2..=2 {
                    for y in -2..=2 {
                        let c = make("RLLRRLLLLLLL", seed).initial_cell(x, y);
                        if c != 0 {
                            oracle.cells.insert((x as i32, y as i32), c);
                        }
                    }
                }
                let mut board = Board::new(make("RLLRRLLLLLLL", seed));
                let mut path = vec![((0, 0), 1)];
                let (bands, complete) = run_mode(&mut board, 16, 128, 1_000_000, mode, |b| {
                    oracle.step();
                    // The observer sees the board before the next loop iteration applies an edit.
                    assert_eq!((b.x, b.y), oracle.pos);
                    assert_eq!(b.heading, oracle.heading);
                    assert_eq!(b.t, oracle.steps);
                    path.push((oracle.pos, b.cells.len()));
                    let at = match mode {
                        Mode::Forced(at) => Some(at),
                        _ => None,
                    };
                    if at == Some(b.cells.len()) && path.len() > 1 {
                                                // Apply the independent edit only on the first arrival at this area.
                        // A discovery is identified by comparing consecutive discovery counts.
                        if b.cells.len() != path[path.len() - 2].1 {
                            let old = oracle.cells.get(&oracle.pos).copied().unwrap_or(0);
                            let turns = "RLLRRLLLLLLL".as_bytes();
                            let new = if turns[old as usize] == b'R' { 1 } else { 0 };
                            assert_ne!(turns[old as usize], turns[new as usize]);
                            if new == 0 {
                                oracle.cells.remove(&oracle.pos);
                            } else {
                                oracle.cells.insert(oracle.pos, new);
                            }
                        }
                    }
                });
                assert!(complete);
                for c in &board.cells {
                    assert_eq!(c.colour, oracle.colour_at((c.x, c.y)));
                }
                verify(&path, &bands);
                if mode == Mode::Sham(32) {
                    let mut base = Board::new(make("RLLRRLLLLLLL", seed));
                    let (other, _) = run(&mut base, 16, 128, 1_000_000, |_| {});
                    assert_eq!(bands.len(), other.len());
                    for (x, y) in bands.iter().zip(&other) {
                        assert_eq!((x.start, x.end, &x.s, &x.front), (y.start, y.end, &y.s, &y.front));
                    }
                    assert!(bands.iter().all(|b| b.edit == -1));
                }
                if let Mode::Forced(at) = mode {
                    assert_eq!(bands.iter().filter(|b| b.edit >= 0).count(), 1);
                    assert!(bands.iter().find(|b| 2 * b.a == at).unwrap().edit >= 0);
                }
            }
        }
    }

    #[test]
    fn front_fixture_and_thresholds() {
        let mut board = Board::new(make("RLLRRLLLLLLL", 20261230001));
        board.cells.clear();
        board.tiles.clear();
        board.lookup.clear();
        // Sixteen cells in two rows, 0: alternating colour stripes in x.
        for i in 0..16 {
            let x = i % 8;
            let y = i / 8;
            board.arrive(x, y);
            let c = board.current;
            board.cells[c].colour = (x % 2) as u8 + 1;
            board.cells[c].count = if i >= 12 { 2 } else { 1 };
        }
        let f = board.front(8);
        assert_eq!(f.v2, 0.5);
        assert_eq!(f.q, 1.0);
        assert_eq!(f.shift, (2, 0));
        assert_eq!(f.top2, 1.0);
        assert_eq!(board.colour_at(-1, -1), None);
        assert_eq!(board.colour_at(100, 100), None);

        // A=64, so sqrt(2A) = 11.313...; side 14 gives 1.237, side 15 gives 1.326.
        assert!(compact_fast(64, 256, 0.30, 14));
        assert!(!compact_fast(64, 257, 0.30, 14));
        assert!(!compact_fast(64, 256, 0.299, 14));
        assert!(!compact_fast(64, 256, 0.30, 15));
        for c in 0..12 {
            let d = reversed_colour(c);
            let w = b"RLLRRLLLLLLL";
            assert_ne!(w[c as usize], w[d as usize]);
        }
    }
}
