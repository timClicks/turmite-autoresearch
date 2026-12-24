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
struct Event {
    start: u64,
    x: i64,
    y: i64,
    source: u8,
    right: bool,
    up: bool,
    diamond: u64,
    strip: u64,
    deep: bool,
    wait: u64,
    rw_wait: u64,
}

fn shadow(
    r: &mut RandomWalk,
    mut i: usize,
    n: usize,
    mid: u8,
    w: u8,
    depth: impl Fn(usize) -> u8,
) -> (u64, bool) {
    for t in 1.. {
        let mut h = 0;
        r.step(&mut 0, &mut h);
        let (a, b) = DIRS[h as usize];
        i = i.wrapping_add_signed(a as isize + b as isize * n as isize);
        let d = depth(i);
        if d.abs_diff(mid) == w {
            return (t, d > mid);
        }
    }
    unreachable!()
}

#[derive(Default)]
struct Clock {
    event: Option<Event>,
    control: (u64, bool),
}
impl Clock {
    fn tick(&mut self, t: u64, x: i64, y: i64, d: u8, mid: u8, w: u8) -> Option<Event> {
        let q = self.event.as_mut()?;
        if q.strip == 0 {
            if q.diamond == 0 && x.abs_diff(q.x) + y.abs_diff(q.y) == w as u64 {
                q.diamond = t - q.start
            }
            if d.abs_diff(mid) == w {
                assert!(q.diamond > 0);
                q.strip = t - q.start;
                q.deep = d > mid;
            }
        } else if d == mid || d == 0 {
            assert!(d != 0 || !q.deep);
            q.wait = t - q.start - q.strip;
            return self.event.take();
        }
        None
    }
}

fn windows(seed: u64) -> (u64, u64) {
    match seed {
        202612244201..=202612244216 => (49152, 196608),
        202612244301..=202612244316 => (49152, 110592),
        _ => (16384, 65536),
    }
}

fn run<W: Walker>(
    mut walker: W,
    n: usize,
    cap: u64,
    seed: u64,
    mids: &[u8],
    width: u8,
    mut observe: impl FnMut(i64, i64, u8),
    mut emit: impl FnMut(u64, u8, Event, (u64, bool)),
) -> (&'static str, u64, u64, usize) {
    let mut f = DepthField::new(n);
    let mut cells = vec![0; n * n];
    let (mut x, mut y, mut h) = (0i64, 0i64, 0u8);
    let mut clocks: Vec<_> = mids.iter().map(|_| Clock::default()).collect();
    let mut rw = RandomWalk {
        state: seed ^ 0xa14f2823,
    };
    let (small, large) = windows(seed);
    let follow = large == 196608;
    let mut back = RandomWalk {
        state: seed ^ 0x37b1492e,
    };
    for t in 0..=cap {
        if x.abs().max(y.abs()) >= n as i64 / 2 - 3 {
            return (
                "edge",
                t,
                f.region.area,
                clocks.iter().filter(|c| c.event.is_some()).count(),
            );
        }
        let i = (y + n as i64 / 2) as usize * n + (x + n as i64 / 2) as usize;
        if !f.region.visited(i) {
            cells[i] = walker.initial_cell(x, y);
            f.visit_observing::<255>(i, x, y, |_, _| {});
        }
        let d = f.depth(i);
        let area = f.region.area;
        observe(x, y, d);
        if area == 2 * large || t == cap {
            assert_eq!(f.decreases, 0);
            return (
                if area == 2 * large { "done" } else { "cap" },
                t,
                area,
                clocks.iter().filter(|c| c.event.is_some()).count(),
            );
        }
        let old = h;
        walker.step(&mut cells[i], &mut h);
        let (a, b) = DIRS[h as usize];
        if cfg!(test) || (small..2 * small).contains(&area) || (large..2 * large).contains(&area) {
            for (&mid, c) in mids.iter().zip(&mut clocks) {
                let mut source = 0;
                if let Some(q) = c.tick(t, x, y, d, mid, width) {
                    emit(area, mid, q, c.control);
                    source = 1 + q.deep as u8;
                }
                if follow && d == mid + width {
                    if let Some(q) = c.event.as_mut() {
                        if q.deep && q.start + q.strip == t {
                            q.rw_wait = shadow(&mut back, i, n, mid, 0, |j| f.depth(j)).0;
                        }
                    }
                }
                if d == mid && c.event.is_none() {
                    let j = i.wrapping_add_signed(a as isize + b as isize * n as isize);
                    c.event = Some(Event {
                        start: t,
                        x,
                        y,
                        source,
                        right: h == (old + 1) % 4,
                        up: f.depth(j) > mid,
                        ..Default::default()
                    });
                    if large != 110592 {
                        c.control = shadow(&mut rw, i, n, mid, width, |j| f.depth(j));
                    }
                }
            }
        }
        x += a as i64;
        y += b as i64;
    }
    unreachable!()
}

fn sample(dir: &Path, rule: &str, seed: u64) {
    let (_, large) = windows(seed);
    let name = format!("{rule}_{seed}");
    let done = dir.join(format!("{name}.done"));
    if done.exists() {
        return;
    }
    let mut file = BufWriter::new(fs::File::create(dir.join(format!("{name}.csv"))).unwrap());
    writeln!(
        file,
        "band,m,src,right,up,diamond,strip,deep,wait,rw,rdeep,rw_wait"
    )
    .unwrap();
    let r: Rule = rule.parse().unwrap();
    let (status, t, a, pending) = run(
        PatchedAnt::new(&r, seed, 2),
        4096,
        if large != 65536 { 1 << 29 } else { 1 << 28 },
        seed,
        match large {
            110592 => &[24, 72],
            196608 => &[72],
            _ => &[24, 48, 72],
        },
        16,
        |_, _, _| {},
        |area, m, q, (rw, rd)| {
            writeln!(
                file,
                "{},{m},{},{},{},{},{},{},{},{rw},{},{}",
                (area >= large) as u8,
                q.source,
                q.right as u8,
                q.up as u8,
                q.diamond,
                q.strip,
                q.deep as u8,
                q.wait,
                rd as u8,
                q.rw_wait
            )
            .unwrap()
        },
    );
    file.flush().unwrap();
    let tmp = done.with_extension("tmp");
    fs::write(&tmp, format!("{rule},{seed},{status},{t},{a},{pending}\n")).unwrap();
    fs::rename(tmp, done).unwrap();
}

fn main() {
    let mut args = std::env::args().skip(1);
    let path = args.next().unwrap();
    let p = Path::new(&path);
    let stage = args.next().unwrap();
    let seeds = match stage.as_str() {
        "pilot" => 202612244001..=202612244002,
        "hold" => 202612244301..=202612244316,
        "follow" => 202612244201..=202612244216,
        "confirm" => 202612244101..=202612244116,
        _ => panic!(),
    };
    let dir = p.join("scratch").join(stage);
    fs::create_dir_all(&dir).unwrap();
    let rules = fs::read_to_string(p.join("rules.txt")).unwrap();
    let jobs: Vec<_> = rules
        .lines()
        .flat_map(|r| seeds.clone().map(move |s| (r, s)))
        .collect();
    jobs.par_iter().for_each(|&(r, s)| sample(&dir, r, s))
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::HashSet;
    use turmite::walkers::Rotor;
    #[test]
    fn lower() {
        // Fold the planar interval about its centre. Both ends now have depth 72.
        let mut r = RandomWalk {
            state: 202612244200,
        };
        let total: u64 = (0..20000)
            .map(|_| {
                shadow(&mut r, 5000 * 10000 + 5000, 10000, 72, 0, |i| {
                    88 - (i % 10000).abs_diff(5000) as u8
                })
                .0
            })
            .sum();
        let mean = total as f64 / 20000.;
        println!("lower {mean}");
        assert!((mean - 512.).abs() < 25.6);
    }
    #[test]
    fn planar() {
        let mut r = RandomWalk {
            state: 202612244000,
        };
        let (mut total, mut deep) = (0, 0);
        for _ in 0..20000 {
            let (t, d) = shadow(&mut r, 5000 * 10000 + 48, 10000, 48, 16, |i| {
                (i % 10000) as u8
            });
            total += t;
            deep += d as u64;
        }
        let mean = total as f64 / 20000.;
        let p = deep as f64 / 20000.;
        println!("planar {mean} {p}");
        assert!((mean - 512.).abs() < 25.6 && (p - 0.5).abs() < 0.02)
    }
    fn check(w: impl Walker) {
        let mut seen = HashSet::new();
        let mut ds = vec![];
        let mut actual = vec![];
        run(
            w,
            1024,
            20000,
            42,
            &[2],
            1,
            |x, y, d| {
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
                ds.push((x, y, d));
            },
            |_, _, q, _| actual.push(q),
        );
        let mut expected = vec![];
        let mut pos = 0;
        let mut source = 0;
        let heading = |j: usize| {
            DIRS.iter()
                .position(|&(a, b)| {
                    ds[j].0 + a as i64 == ds[j + 1].0 && ds[j].1 + b as i64 == ds[j + 1].1
                })
                .unwrap()
        };
        while let Some(i) = (pos..ds.len()).find(|&i| ds[i].2 == 2) {
            let Some(j) = (i + 1..ds.len()).find(|&j| ds[j].2 != 2) else {
                break;
            };
            let Some(k) = (j + 1..ds.len() - 1).find(|&k| matches!(ds[k].2, 0 | 2)) else {
                break;
            };
            let deep = ds[j].2 == 3;
            expected.push(Event {
                start: i as u64,
                x: ds[i].0,
                y: ds[i].1,
                source,
                right: heading(i) == (heading(i - 1) + 1) % 4,
                up: ds[i + 1].2 > 2,
                diamond: 1,
                strip: (j - i) as u64,
                deep,
                wait: (k - j) as u64,
                rw_wait: 0,
            });
            source = if ds[k].2 == 0 { 0 } else { 1 + deep as u8 };
            pos = k;
        }
        assert!(!expected.is_empty());
        assert_eq!(actual, expected)
    }
    #[test]
    fn oracle() {
        check(Rotor { seed: 202612244000 });
        check(RandomWalk {
            state: 202612244000,
        });
        check(PatchedAnt::new(
            &"RLRLRLLL".parse().unwrap(),
            202612244000,
            2,
        ));
    }
    #[test]
    fn recross() {
        let mut c = Clock {
            event: Some(Event::default()),
            ..Default::default()
        };
        for (t, d) in [3, 4, 3, 4, 5, 4].into_iter().enumerate() {
            assert!(c.tick(t as u64, t as i64, 0, d, 3, 2).is_none())
        }
        let q = c.tick(6, 6, 0, 3, 3, 2).unwrap();
        assert_eq!((q.diamond, q.strip, q.deep, q.wait), (2, 4, true, 2));
    }
}
