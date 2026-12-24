use rayon::prelude::*;
use std::{
    fs,
    io::{BufWriter, Write},
    path::Path,
};
use turmite::{
    DIRS, Rule,
    first_passage::DepthField,
    walkers::{PatchedAnt, RandomWalk, Walker},
};

#[derive(Default, Debug, Clone, Copy, PartialEq)]
struct Visits {
    n: u64,
    inside: u64,
    entered: Option<u64>,
}
impl Visits {
    fn observe(&mut self, t: u64, d: u8, w: u8) {
        if d == 4 * w && self.entered.is_none() {
            self.entered = Some(t)
        }
        if d == 3 * w {
            if let Some(start) = self.entered.take() {
                self.n += 1;
                self.inside += t - start
            }
        }
    }
}

fn walk(
    r: &mut RandomWalk,
    mut i: usize,
    n: usize,
    w: u8,
    depth: impl Fn(usize) -> u8,
) -> (u64, Visits) {
    let mut v = Visits::default();
    for t in 1.. {
        let mut h = 0;
        r.step(&mut 0, &mut h);
        let (a, b) = DIRS[h as usize];
        i = i.wrapping_add_signed(a as isize + b as isize * n as isize);
        let d = depth(i);
        if d == 0 {
            assert!(v.entered.is_none());
            return (t, v);
        }
        v.observe(t, d, w);
    }
    unreachable!()
}

#[derive(Default, Debug, Clone, Copy, PartialEq)]
struct Passage {
    first: bool,
    t: u64,
    v: Visits,
    rw: u64,
    control: Visits,
}

fn run<W: Walker>(
    mut walker: W,
    n: usize,
    cap: u64,
    seed: u64,
    base: u8,
    w: u8,
    mut observe: impl FnMut(i64, i64, u8, u64),
    mut emit: impl FnMut(usize, Passage),
    mut attempt: impl FnMut(u64, u8, usize, &DepthField, &[usize], &[u8], u8, u64),
) -> (&'static str, u64, u64, bool, [u64; 2], u64) {
    let mut f = DepthField::new(n);
    let mut cells = vec![0; n * n];
    let mut sites = Vec::new();
    let (mut x, mut y, mut h) = (0i64, 0i64, 0u8);
    let mut rw = RandomWalk {
        state: seed ^ 0x812acbb714,
    };
    let mut active: Option<Passage> = None;
    let mut first = true;
    let mut steps = [0, 0];
    let mut index = 0;
    let mut armed = false;
    let mut prev = 0;
    let mut jumps = 0;
    for t in 0..=cap {
        if x.abs().max(y.abs()) >= n as i64 / 2 - 3 {
            return ("edge", t, f.region.area, active.is_some(), steps, jumps);
        }
        let i = (y + n as i64 / 2) as usize * n + (x + n as i64 / 2) as usize;
        if !f.region.visited(i) {
            sites.push(i);
            cells[i] = walker.initial_cell(x, y);
            f.visit_observing::<255>(i, x, y, |_, _| {});
        }
        let d = f.depth(i);
        let a = f.region.area;
        observe(x, y, d, a);
        if a == 221184 || t == cap {
            assert_eq!(f.decreases, 0);
            return (
                if a == 221184 { "done" } else { "cap" },
                t,
                a,
                active.is_some(),
                steps,
                jumps,
            );
        }
        if cfg!(test) || matches!(a,49152..=98303|110592..=221183) {
            let band = (a >= 110592) as usize;
            steps[band] += 1;
            if d == 0 {
                first = true
            }
            // Filling a hole can jump over the outer contour on the next step.
            if d == 0 {
                armed = false;
            }
            if prev == 0 && d > base {
                jumps += 1;
            }
            prev = d;
            if d == base {
                armed = true;
            }
            if let Some(q) = active.as_mut() {
                if matches!(d, 24 | 40 | 56 | 72 | 88) {
                    attempt(index, d, i, &f, &sites, &cells, h, t);
                }
                if d == base {
                    assert!(q.v.entered.is_none());
                    q.t = t - q.t;
                    emit(band, active.take().unwrap());
                    index += 1;
                } else {
                    q.v.observe(t, d - base, w)
                }
            } else if armed && d == base + w {
                let (rw_time, control) = walk(&mut rw, i, n, w, |j| f.depth(j) - base);
                active = Some(Passage {
                    first,
                    t,
                    v: Visits::default(),
                    rw: rw_time,
                    control,
                });
                first = false;
            }
        }
        walker.step(&mut cells[i], &mut h);
        let (dx, dy) = DIRS[h as usize];
        x += dx as i64;
        y += dy as i64;
    }
    unreachable!()
}

fn sample(dir: &Path, r: &str, seed: u64) {
    let path = dir.join(format!("{r}_{seed}"));
    let done = path.with_extension("done");
    if done.exists() {
        return;
    }
    let rule: Rule = r.parse().unwrap();
    let mut file = BufWriter::new(fs::File::create(path.with_extension("csv")).unwrap());
    writeln!(file, "band,first,t,n,inside,rw,rn,rinside").unwrap();
    let mut audit = BeforeOuter::default();
    let tracking = matches!(
        dir.file_name().unwrap().to_str().unwrap(),
        "verify"
            | "escape"
            | "tape"
            | "sham"
            | "extend"
            | "pool"
            | "predict"
            | "precheck"
            | "factor"
            | "factorcheck"
            | "fit"
            | "joint"
            | "jointcheck"
    );
    let mut tracker = Tracker::default();
    let mut forks = matches!(
        dir.file_name().unwrap().to_str().unwrap(),
        "sham"
            | "tape"
            | "extend"
            | "pool"
            | "predict"
            | "precheck"
            | "factor"
            | "factorcheck"
            | "fit"
            | "joint"
            | "jointcheck"
    )
    .then(|| Forks::new(&path, seed));
    let mut random = RandomWalk {
        state: seed ^ 0x874a51d2,
    };
    let mut attempts = tracking
        .then(|| BufWriter::new(fs::File::create(path.with_extension("attempts")).unwrap()));
    let (status, t, a, pending, [s, l], jumps) = run(
        PatchedAnt::new(&rule, seed, 2),
        4096,
        1 << 29,
        seed,
        24,
        16,
        |_, _, d, a| audit.tick(d, a),
        |band, q| {
            writeln!(
                file,
                "{band},{},{},{},{},{},{},{}",
                q.first as u8, q.t, q.v.n, q.v.inside, q.rw, q.control.n, q.control.inside
            )
            .unwrap()
        },
        |index, d, i, f, sites, cells, h, t| {
            if let Some(forks) = forks.as_mut() {
                if d == 40 && matches!(tracker.attempt, Some((1, _))) {
                    forks.launch(&rule, sites, cells, f, i, h, t);
                }
                if matches!(d, 24 | 88) && forks.pending.is_some() {
                    forks.finish(index, t, d);
                }
            }
            if let Some(out) = attempts.as_mut() {
                if let Some((stage, counts)) = tracker.tick(d, |target| {
                    probe(&mut random, i, 4096, target, |j| f.depth(j))
                }) {
                    writeln!(
                        out,
                        "{index},{stage},{},{},{},{}",
                        counts[0], counts[1], counts[2], counts[3]
                    )
                    .unwrap();
                }
            }
        },
    );
    file.flush().unwrap();
    if let Some(forks) = forks.as_mut() {
        forks.out.flush().unwrap();
    }
    if let Some(out) = attempts.as_mut() {
        out.flush().unwrap()
    }
    let mut out = fs::File::create(path.with_extension("holes")).unwrap();
    for (b, (n, time)) in audit.totals.iter().enumerate() {
        writeln!(out, "{b},{n},{time}").unwrap();
    }
    let tmp = path.with_extension("tmp");
    fs::write(
        &tmp,
        format!(
            "{r},{seed},{status},{t},{a},{},{s},{l},{jumps}",
            pending as u8
        ),
    )
    .unwrap();
    fs::rename(tmp, done).unwrap();
}
fn main() {
    let mut args = std::env::args().skip(1);
    let p = args.next().unwrap();
    let p = Path::new(&p);
    let stage = args.next().unwrap();
    let seeds = match stage.as_str() {
        "holes" | "audit" => 202612244301..=202612244316,
        "dev" => 202612244401..=202612244402,
        "escape" => 202612244501..=202612244516,
        "sham" => 202612244501..=202612244502,
        "extend" => 202612244601..=202612244602,
        "precheck" => 202612244701..=202612244702,
        "jointcheck" => 202612245201..=202612245202,
        "fit" => 202612245201..=202612245216,
        "joint" => 202612245301..=202612245316,
        "factorcheck" => 202612245101..=202612245102,
        "factor" => 202612245201..=202612245216,
        "predict" => 202612245101..=202612245116,
        "pool" => 202612244701..=202612244716,
        "tape" => 202612244601..=202612244616,
        "verify" => 202612244411..=202612244412,
        "core" => 202612244411..=202612244426,
        _ => panic!(),
    };
    let dir = p.join("scratch").join(&stage);
    fs::create_dir_all(&dir).unwrap();
    let rules = fs::read_to_string(p.join("rules.txt")).unwrap();
    let jobs: Vec<_> = rules
        .lines()
        .filter(|r| {
            !matches!(
                stage.as_str(),
                "verify"
                    | "escape"
                    | "tape"
                    | "sham"
                    | "extend"
                    | "pool"
                    | "predict"
                    | "precheck"
                    | "factor"
                    | "factorcheck"
                    | "fit"
                    | "joint"
                    | "jointcheck"
            ) || matches!(*r, "RLLLRRLRRRLR" | "RLRLLLLLLRLR")
        })
        .flat_map(|r| seeds.clone().map(move |s| (r, s)))
        .collect();
    jobs.par_iter().for_each(|&(r, s)| sample(&dir, r, s));
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::HashSet;
    use turmite::walkers::Rotor;
    fn check(w: impl Walker) {
        let mut seen = HashSet::new();
        let mut ds = vec![];
        let mut actual = vec![];
        run(
            w,
            1024,
            30000,
            202612244400,
            1,
            1,
            |x, y, d, _| {
                seen.insert((x, y));
                let k = (1i64..)
                    .find(|&r| {
                        (-r..=r).any(|i| {
                            let h = r - i.abs();
                            !seen.contains(&(x + i, y + h)) || !seen.contains(&(x + i, y - h))
                        })
                    })
                    .unwrap()
                    - 1;
                assert_eq!(k, d as i64);
                ds.push(d);
            },
            |_, q| actual.push((q.first, q.t, q.v.n, q.v.inside)),
            |_, _, _, _, _, _, _, _| {},
        );
        let mut expected = vec![];
        for trip in ds[..ds.len() - 1].split(|&d| d == 0) {
            let mut first = true;
            for piece in trip.split_inclusive(|&d| d == 1).skip(1) {
                if piece.len() < 2 || piece.last() != Some(&1) {
                    continue;
                }
                let mut n = 0;
                let mut inside = 0;
                for chunk in piece.split_inclusive(|&d| d == 4) {
                    if let Some(i) = chunk.iter().position(|&d| d == 5) {
                        n += 1;
                        inside += chunk.len() - 1 - i;
                    }
                }
                expected.push((first, (piece.len() - 1) as u64, n, inside as u64));
                first = false;
            }
        }
        assert!(!expected.is_empty());
        for (j, (a, b)) in actual.iter().zip(&expected).enumerate() {
            assert_eq!(a, b, "event {j}")
        }
        assert_eq!(actual.len(), expected.len());
    }
    #[test]
    fn oracle() {
        check(Rotor { seed: 202612244400 });
        check(RandomWalk {
            state: 202612244400,
        });
        check(PatchedAnt::new(
            &"RLRLRLLL".parse().unwrap(),
            202612244400,
            2,
        ));
    }
    #[test]
    fn folded() {
        let mut r = RandomWalk {
            state: 202612244400,
        };
        let (mut time, mut hits, mut count) = (0, 0, 0);
        for _ in 0..20000 {
            let (t, v) = walk(&mut r, 5000 * 10000 + 4936, 10000, 16, |j| {
                80 - (j % 10000).abs_diff(5000) as u8
            });
            time += t;
            hits += u64::from(v.n > 0);
            count += v.n;
        }
        let p = hits as f64 / 20000.;
        let m = count as f64 / hits as f64;
        let t = time as f64 / 20000.;
        println!("{p} {m} {t}");
        assert!((p - 0.25).abs() < 0.02 && (m - 4.).abs() < 0.2 && (t - 4608.).abs() < 230.4);
    }
}
// Independent milestone stream, including paths which never launched at 40.
#[derive(Default)]
struct BeforeOuter {
    t: u64,
    seen24: bool,
    seen72: bool,
    start: Option<u64>,
    totals: [(u64, u64); 2],
}
impl BeforeOuter {
    fn tick(&mut self, d: u8, a: u64) {
        self.t += 1;
        if !matches!(a,49152..=98303|110592..=221183) {
            return;
        }
        match d {
            0 => {
                self.seen24 = false;
                self.seen72 = false;
                assert!(self.start.is_none())
            }
            24 => self.seen24 = true,
            72 => {
                self.seen72 = true;
                if let Some(t) = self.start.take() {
                    let z = &mut self.totals[(a >= 110592) as usize];
                    z.0 += 1;
                    z.1 += self.t - t;
                }
            }
            88 if !self.seen24 && self.seen72 && self.start.is_none() => self.start = Some(self.t),
            _ => (),
        }
    }
}
#[test]
fn skipped_outer() {
    let mut a = BeforeOuter::default();
    for d in [0, 72, 88, 88, 72, 88, 72, 24, 40, 72, 88, 72, 24, 0, 88, 72] {
        a.tick(d, 49152)
    }
    assert_eq!(a.totals, [(2, 3), (0, 0)]);
}

fn probe(
    r: &mut RandomWalk,
    mut i: usize,
    n: usize,
    target: u8,
    depth: impl Fn(usize) -> u8,
) -> u8 {
    loop {
        let mut h = 0;
        r.step(&mut 0, &mut h);
        let (a, b) = DIRS[h as usize];
        i = i.wrapping_add_signed(a as isize + b as isize * n as isize);
        let d = depth(i);
        if d == target {
            return 1;
        }
        if d == 88 {
            return 0;
        }
    }
}

#[derive(Default)]
struct Tracker {
    hit: bool,
    attempt: Option<(u8, [u8; 4])>,
}
impl Tracker {
    fn tick(&mut self, d: u8, mut launch: impl FnMut(u8) -> u8) -> Option<(u8, [u8; 4])> {
        if d == 88 {
            self.hit = true;
            return self.attempt.take();
        }
        if d == 72 && self.hit {
            self.hit = false;
            self.attempt = Some((0, [launch(56) + launch(56), 0, 0, launch(24)]));
        } else if let Some((stage, counts)) = self.attempt.as_mut() {
            if d == 56 - 16 * (*stage) {
                *stage += 1;
                if *stage == 3 {
                    return self.attempt.take();
                }
                let target = d - 16;
                counts[*stage as usize] = launch(target) + launch(target);
            }
        }
        None
    }
}

#[test]
fn attempts() {
    let ds = [
        40, 72, 88, 88, 72, 72, 88, 72, 56, 72, 56, 88, 72, 56, 40, 56, 88, 88, 72, 56, 40, 24,
    ];
    let mut tracker = Tracker::default();

    let out: Vec<_> = ds.iter().filter_map(|&d| tracker.tick(d, |_| 1)).collect();
    let offline: Vec<_> = ds
        .split(|&d| d == 88)
        .skip(1)
        .filter(|s| s.contains(&72))
        .map(|s| [56, 40, 24].iter().filter(|x| s.contains(x)).count() as u8)
        .collect();
    assert_eq!(offline, vec![0, 1, 2, 3]);
    assert_eq!(out.iter().map(|x| x.0).collect::<Vec<_>>(), offline);
    assert_eq!(out[3].1, [2, 2, 2, 1]);
}

#[test]
fn split_flat() {
    let mut r = RandomWalk {
        state: 202612244500,
    };
    for (x, target) in [(72, 56), (56, 40), (40, 24), (72, 24)] {
        let sum: u64 = (0..20000)
            .map(|_| {
                probe(&mut r, 5000 * 10000 + x, 10000, target, |i| {
                    (i % 10000) as u8
                }) as u64
            })
            .sum();
        let p = sum as f64 / 20000.;
        println!("{x} {target} {p}");
        assert!((p - (88 - x) as f64 / (88 - target) as f64).abs() < 0.02)
    }
}

// Reveal a uniform within-class permutation only as the replay needs it.
// Unread sites need no draws. Swapping indices never changes the factual tape.
fn pick(seed: &mut u64, n: usize) -> usize {
    assert!(n > 0);
    let limit = u64::MAX - u64::MAX % (n as u64);
    loop {
        let x = turmite::walkers::splitmix_next(seed);
        if x < limit {
            return (x % n as u64) as usize;
        }
    }
}
fn draw(
    pool: &mut [usize],
    used: &mut usize,
    seed: &mut u64,
    allowed: impl Fn(usize) -> bool,
) -> usize {
    let remaining = &mut pool[*used..];
    let mut j = pick(seed, remaining.len());
    for _ in 0..16 {
        if allowed(remaining[j]) {
            break;
        }
        j = pick(seed, remaining.len());
    }
    if !allowed(remaining[j]) {
        let mut rank = pick(seed, remaining.iter().filter(|&&i| allowed(i)).count());
        for (k, &i) in remaining.iter().enumerate() {
            if allowed(i) {
                if rank == 0 {
                    j = k;
                    break;
                }
                rank -= 1;
            }
        }
    }
    remaining.swap(0, j);
    *used += 1;
    remaining[0]
}

struct Forks {
    out: BufWriter<fs::File>,
    pools: Vec<Vec<usize>>,
    area: usize,
    scratch: Vec<u8>,
    touched: Vec<usize>,
    extended: bool,
    forecast: bool,
    factor: bool,
    stage: String,
    counts: [usize; 4],
    fallback: u64,
    seeds: [u64; 34],
    pending: Option<(u64, [(u8, u64); 34])>,
}
impl Forks {
    fn new(path: &Path, seed: u64) -> Self {
        Self {
            out: BufWriter::new(fs::File::create(path.with_extension("forks")).unwrap()),
            pools: vec![vec![]; 88],
            area: 0,
            scratch: vec![255; 4096 * 4096],
            touched: vec![],
            extended: matches!(
                path.parent()
                    .unwrap()
                    .file_name()
                    .unwrap()
                    .to_str()
                    .unwrap(),
                "extend"
                    | "pool"
                    | "predict"
                    | "precheck"
                    | "factor"
                    | "factorcheck"
                    | "fit"
                    | "joint"
                    | "jointcheck"
            ),
            forecast: matches!(
                path.parent()
                    .unwrap()
                    .file_name()
                    .unwrap()
                    .to_str()
                    .unwrap(),
                "predict" | "precheck" | "factor" | "factorcheck" | "fit" | "joint" | "jointcheck"
            ),
            stage: path
                .parent()
                .unwrap()
                .file_name()
                .unwrap()
                .to_str()
                .unwrap()
                .to_owned(),
            counts: [0; 4],
            factor: matches!(
                path.parent()
                    .unwrap()
                    .file_name()
                    .unwrap()
                    .to_str()
                    .unwrap(),
                "factor" | "factorcheck" | "fit" | "joint" | "jointcheck"
            ),
            fallback: 0,
            seeds: {
                let mut streams =
                    std::array::from_fn(|i| turmite::walkers::mix64(seed ^ ((i as u64) << 48)));
                streams[..6].copy_from_slice(&[
                    0,
                    0,
                    seed ^ 0x4bc69a5,
                    seed ^ 0xf30762a1,
                    seed ^ 0x421320ac,
                    seed ^ 0x97322a48,
                ]);
                streams
            },
            pending: None,
        }
    }
    fn arms(&self) -> usize {
        match self.stage.as_str() {
            "fit" => 6,
            "joint" | "jointcheck" => 22,
            _ if self.factor => 34,
            _ if self.forecast => 18,
            _ if self.extended => 6,
            _ => 4,
        }
    }
    fn launch(
        &mut self,
        rule: &Rule,
        sites: &[usize],
        cells: &[u8],
        f: &DepthField,
        start: usize,
        heading: u8,
        t: u64,
    ) {
        assert!(self.pending.is_none());
        if self.area != sites.len() {
            self.area = sites.len();
            for p in &mut self.pools {
                p.clear()
            }
            for &i in sites {
                let d = f.depth(i);
                if (25..88).contains(&d) {
                    if self.extended {
                        self.pools[0].push(i)
                    }
                    if self.forecast {
                        self.pools[coarse(d as usize)].push(i);
                    }
                    self.pools[d as usize].push(i)
                }
            }
        }
        let joint = self.arms() == 22;
        if joint || self.stage == "fit" {
            for k in 0..2 {
                let pool = &self.pools[1 + k];
                self.counts[2 * k] = pool.len();
                self.counts[2 * k + 1] = pool
                    .iter()
                    .filter(|&&j| rule.0[cells[j] as usize].delta() == 1)
                    .count();
            }
            if self.stage == "jointcheck" {
                let mut direct = [0; 4];
                for &j in sites {
                    let d = f.depth(j);
                    if (25..=40).contains(&d) {
                        let k = if d <= 32 { 0 } else { 2 };
                        direct[k] += 1;
                        direct[k + 1] +=
                            usize::from(rule.0[cells[j] as usize] == turmite::rule::Turn::R);
                    }
                }
                assert_eq!(direct, self.counts);
            }
        }
        let mut outcomes = [(0, 1 << 20); 34];
        for (arm, outcome) in outcomes.iter_mut().take(self.arms()).enumerate() {
            let mut used = [0usize; 88];
            let mut i = start;
            let mut h = if arm == 1 { heading ^ 2 } else { heading };
            for step in 1..=1 << 20 {
                if self.scratch[i] == 255 {
                    let d = f.depth(i) as usize;
                    let j = if joint && matches!(arm,6..=9|14..=17) {
                        if (arm < 10) == (d <= 40) {
                            conditional_index(
                                &mut self.seeds[arm],
                                &self.pools[0],
                                &self.pools[coarse(d)],
                                true,
                                rule,
                                cells,
                                &mut self.fallback,
                            )
                        } else {
                            let pool = &self.pools[0];
                            pool[pick(&mut self.seeds[arm], pool.len())]
                        }
                    } else if (18..26).contains(&arm) {
                        conditional_index(
                            &mut self.seeds[arm],
                            &self.pools[0],
                            &self.pools[coarse(d)],
                            arm < 22,
                            rule,
                            cells,
                            &mut self.fallback,
                        )
                    } else if arm >= 6 {
                        let key = match arm {
                            6..=9 => d,
                            10..=13 => 0,
                            26..=29 if d > 40 => 0,
                            30..=33 if d <= 40 => 0,
                            _ => coarse(d),
                        };
                        let pool = &self.pools[key];
                        pool[pick(&mut self.seeds[arm], pool.len())]
                    } else if arm < 2 || arm == 5 {
                        i
                    } else {
                        draw(
                            &mut self.pools[if arm == 4 { 0 } else { d }],
                            &mut used[if arm == 4 { 0 } else { d }],
                            &mut self.seeds[arm],
                            |j| arm != 3 || rule.0[cells[j] as usize] == rule.0[cells[i] as usize],
                        )
                    };
                    self.scratch[i] = if arm == 5 {
                        pick(&mut self.seeds[arm], rule.len()) as u8
                    } else {
                        cells[j]
                    };
                    self.touched.push(i);
                }
                let c = self.scratch[i] as usize;
                h = (h + rule.0[c].delta()) & 3;
                self.scratch[i] = ((c + 1) % rule.len()) as u8;
                let (dx, dy) = DIRS[h as usize];
                i = i.wrapping_add_signed(dx as isize + 4096 * dy as isize);
                let d = f.depth(i);
                if d == 24 || d == 88 {
                    *outcome = (d, step);
                    break;
                }
            }
            for j in self.touched.drain(..) {
                self.scratch[j] = 255
            }
        }
        self.pending = Some((t, outcomes));
    }
    fn finish(&mut self, index: u64, t: u64, d: u8) {
        let (start, outcomes) = self.pending.take().unwrap();
        if outcomes[0].0 != 0 {
            assert_eq!(outcomes[0], (d, t - start))
        }
        write!(self.out, "{index},{d},{}", t - start).unwrap();
        for (exit, time) in outcomes.iter().take(self.arms()) {
            write!(self.out, ",{exit},{time}").unwrap()
        }
        if self.factor {
            write!(self.out, ",{}", self.fallback).unwrap();
            self.fallback = 0;
        }
        if self.arms() == 22 || self.stage == "fit" {
            let [a, b, c, d] = self.counts;
            write!(self.out, ",{},{a},{b},{c},{d}", self.area).unwrap();
        }
        writeln!(self.out).unwrap();
    }
}

#[test]
fn permutations() {
    for preserve in [false, true] {
        let mut seed = 202612244600;
        let mut hist = [0; 6];
        for _ in 0..12000 {
            let mut pool = [0, 1, 2, 3, 4, 5];
            let mut used = 0;
            let mut seen = [false; 6];
            for i in 0..6 {
                let j = draw(&mut pool, &mut used, &mut seed, |j| {
                    !preserve || j % 2 == i % 2
                });
                assert!(!seen[j]);
                seen[j] = true;
                if preserve {
                    assert_eq!(i % 2, j % 2)
                }
                if i == 0 {
                    hist[j] += 1
                }
            }
        }
        for (j, n) in hist.iter().enumerate() {
            let target = if !preserve {
                2000
            } else if j % 2 == 0 {
                4000
            } else {
                0
            };
            assert!(i32::abs(*n - target) < 250);
        }
    }
}

#[test]
fn uniform_phases() {
    for n in [7, 8, 12] {
        let mut seed = 202612244700;
        let mut hist = vec![0i32; n];
        for _ in 0..n * 10000 {
            hist[pick(&mut seed, n)] += 1
        }
        assert!(hist.iter().all(|x| (x - 10000).abs() < 500));
    }
}

// The aggregate pool is slot 0. Slots 1..8 cannot collide with exact depths.
fn coarse(d: usize) -> usize {
    1 + (d - 25) / 8
}

#[test]
fn empirical_pool() {
    assert_eq!([25, 32, 33, 87].map(coarse), [1, 1, 2, 8]);
    let mut seed = 202612245000;
    let phases = [0, 0, 0, 1];
    let mut hits = 0;
    for _ in 0..20000 {
        hits += phases[pick(&mut seed, 4)]
    }
    assert!((hits as i32 - 5000).abs() < 300);
}

// The first draw supplies only the immediate turn. The second supplies
// the whole phase, conditional on having that turn.
fn conditional_index(
    seed: &mut u64,
    global: &[usize],
    local: &[usize],
    local_turn: bool,
    rule: &Rule,
    cells: &[u8],
    fallback: &mut u64,
) -> usize {
    let (turn_pool, phase_pool) = if local_turn {
        (local, global)
    } else {
        (global, local)
    };
    let source = turn_pool[pick(seed, turn_pool.len())];
    let turn = rule.0[cells[source] as usize];
    let agrees = |i: usize| rule.0[cells[i] as usize] == turn;
    for _ in 0..24 {
        let i = phase_pool[pick(seed, phase_pool.len())];
        if agrees(i) {
            return i;
        }
    }
    let mut candidates = phase_pool.iter().copied().filter(|&i| agrees(i));
    let n = candidates.clone().count();
    if n == 0 {
        // Only H can miss. Its pooled source already has the conditional law.
        assert!(!local_turn);
        *fallback += 1;
        return source;
    }
    candidates.nth(pick(seed, n)).unwrap()
}

#[test]
fn conditional_laws() {
    let rule: Rule = "LLRR".parse().unwrap();
    let cells = [0, 1, 1, 2, 3, 3, 3, 3];
    let global = [0, 1, 2, 3, 4, 5, 6, 7];
    for (local, flag, expected) in [
        (&[0, 1, 3][..], true, [20., 40., 6., 24.]),
        (&[0, 1, 3][..], false, [16.875, 16.875, 56.25, 0.]),
        (&[0][..], false, [33.75, 0., 11.25, 45.]),
    ] {
        let mut fallback = 0;
        let mut seed = 202612245200;
        let mut counts = [0.; 4];
        for _ in 0..90000 {
            let i = conditional_index(
                &mut seed,
                &global,
                local,
                flag,
                &rule,
                &cells,
                &mut fallback,
            );
            counts[cells[i] as usize] += 1.;
        }
        for (c, e) in counts.into_iter().zip(expected) {
            assert!(f64::abs(c / 1000. - e) < 0.75)
        }
        assert_eq!(fallback > 0, local.len() == 1);
    }
}
