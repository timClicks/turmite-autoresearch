//! Ranked departures over larger area-doubling intervals; registration: experiments/active/2026-12-rlrlrlll-large-area.
use rayon::prelude::*;
use std::collections::HashMap;
use std::fmt::Write as _;
use std::fs;
use std::path::Path;
use turmite::walkers::{AntWalker, PatchedAnt, RandomWalk, Rotor, Walker};
use turmite::{DIRS, Rule};

const TILE: usize = 64;
// Below u32::MAX, so a per-cell departure count cannot overflow.
const CAP: u64 = 4_000_000_000;
const HEADER: &str = "walker,seed,a,tau_start,tau_end,duration,b,u0,u25,u50,u75,g,o,z,n,top,box";

#[derive(Clone)]
struct Cell {
    // Coordinates let the oracle check the final colour at every discovered cell.
    #[cfg_attr(not(test), allow(dead_code))]
    x: i32,
    #[cfg_attr(not(test), allow(dead_code))]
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

struct Band {
    a: usize,
    start: u64,
    end: u64,
    s: Stats,
    side: i32,
}

fn run<W: Walker>(
    board: &mut Board<W>,
    first: usize,
    last: usize,
    cap: u64,
    mut observe: impl FnMut(&Board<W>),
) -> (Vec<Band>, bool) {
    let mut bands = Vec::new();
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
                bands.push(Band {
                    a,
                    start,
                    end: board.t,
                    s,
                    side: (bb.1 - bb.0 + 1).max(bb.3 - bb.2 + 1),
                });
                a *= 2;
                if a > last {
                    return (bands, true);
                }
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

fn main() {
    let args: Vec<String> = std::env::args().collect();
    assert_eq!(args.len(), 3, "usage: 2026-12-rlrlrlll-large-area EXPERIMENT_DIR calibration|target");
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
        let (bands, complete) = run(&mut board, 1 << 10, 1 << 21, CAP, |_| {});
        let mut text = String::from(HEADER);
        text.push('\n');
        for b in &bands {
            let s = &b.s;
            writeln!(
                text,
                "{},{},{},{},{},{},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12},{:.12}",
                name, seed, b.a, b.start, b.end, s.duration, s.b,
                s.u[0], s.u[1], s.u[2], s.u[3], s.g, s.o, s.z, s.n, s.top,
                b.side as f64 / ((2 * b.a) as f64).sqrt()
            ).unwrap();
        }
        writeln!(
            text,
            "# status={},steps={},area={},cap={CAP},first=1024,last=2097152",
            if complete { "complete" } else { "capped" },
            board.t,
            board.cells.len()
        ).unwrap();
        fs::write(&file, &text).unwrap();
        fs::write(&done, fingerprint(text.as_bytes())).unwrap();
        eprintln!("{stem}: {} bands, {} steps", bands.len(), board.t);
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
                let (bands, complete) = run(&mut board, 16, 128, 1_000_000, |b| {
                    oracle.step();
                    assert_eq!((b.x, b.y), oracle.pos);
                    assert_eq!(b.heading, oracle.heading);
                    assert_eq!(b.t, oracle.steps);
                    assert_eq!(b.cells[b.current].colour, oracle.colour_at(oracle.pos));
                    path.push((oracle.pos, b.cells.len()));
                });
                assert!(complete, "{name} {seed}");
                for c in &board.cells {
                    assert_eq!(c.colour, oracle.colour_at((c.x, c.y)));
                }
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
}
