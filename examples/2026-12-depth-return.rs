use rayon::prelude::*;
use std::{
    fs,
    io::{BufWriter, Write},
    path::Path,
};
use turmite::{
    DIRS, Rule,
    first_passage::DepthField,
    walkers::{PatchedAnt, Walker},
};

#[derive(Debug, Default, PartialEq, Clone, Copy)]
struct Trip {
    t: u64,
    peak: u8,
    first: u64,
    hit: u64,
    deep: u64,
    layers: [u64; 3],
    last: [u64; 2],
}
impl Trip {
    fn push(&mut self, d: u8) {
        if d > self.peak {
            self.peak = d;
            self.first = self.t;
            if d == 16 {
                self.hit = self.t;
            }
        }
        self.deep += u64::from(d >= 128);
        for (i, h) in [32, 64, 96].into_iter().enumerate() {
            self.layers[i] += u64::from(d >= h)
        }
        if d == 16 {
            self.last[0] = self.t;
        }
        if d == 64 {
            self.last[1] = self.t;
        }
        self.t += 1;
    }
    fn back(self) -> u64 {
        self.t - self.first
    }
    fn from16(self) -> u64 {
        if self.peak >= 16 {
            self.t - self.hit
        } else {
            0
        }
    }
}

fn run<W: Walker>(
    mut w: W,
    n: usize,
    cap: u64,
    mut observe: impl FnMut(i64, i64, u8),
    mut emit: impl FnMut(u64, Trip),
) -> (&'static str, u64, u64) {
    let mut f = DepthField::new(n);
    let mut cells = vec![0; n * n];
    let (mut x, mut y, mut h) = (0i64, 0i64, 0u8);
    let mut trip = Trip::default();
    for t in 0..=cap {
        if x.abs().max(y.abs()) >= n as i64 / 2 - 3 {
            return ("edge", t, f.region.area);
        }
        let i = (y + n as i64 / 2) as usize * n + (x + n as i64 / 2) as usize;
        if !f.region.visited(i) {
            cells[i] = w.initial_cell(x, y);
            f.visit_observing::<255>(i, x, y, |_, _| {});
        }
        let d = f.depth(i);
        let area = f.region.area;
        observe(x, y, d);
        if d > 0 {
            trip.push(d)
        } else if trip.t > 0 {
            emit(area, std::mem::take(&mut trip));
        }
        if area == 131072 {
            assert_eq!(f.decreases, 0);
            return ("done", t, area);
        }
        if t == cap {
            return ("cap", t, area);
        }
        w.step(&mut cells[i], &mut h);
        let (dx, dy) = DIRS[h as usize];
        x += dx as i64;
        y += dy as i64;
    }
    unreachable!()
}

fn sample(dir: &Path, rule: &str, seed: u64) {
    let name = format!("{rule}_{seed}");
    let done = dir.join(format!("{name}.done"));
    if done.exists() {
        return;
    }
    let mut file = BufWriter::new(fs::File::create(dir.join(format!("{name}.csv"))).unwrap());
    let second = seed >= 202612240201;
    write!(file, "band,t,peak,back,from16,deep").unwrap();
    if second {
        write!(file, ",d32,d64,d96,last16,last64").unwrap()
    }
    writeln!(file).unwrap();
    let r: Rule = rule.parse().unwrap();
    let (status, t, a) = run(
        PatchedAnt::new(&r, seed, 2),
        4096,
        1 << 28,
        |_, _, _| {},
        |area, q| {
            let band = match area {
                16384..=32767 => 0,
                65536..=131071 => 1,
                _ => return,
            };
            if q.t >= 2048 || q.peak >= 16 {
                assert!(q.peak <= 127 || band == 1);
                write!(
                    file,
                    "{band},{},{},{},{},{}",
                    q.t,
                    q.peak,
                    q.back(),
                    q.from16(),
                    q.deep
                )
                .unwrap();
                if second {
                    let [a, b, c] = q.layers;
                    let leg = |i, h| if q.peak >= h { q.t - q.last[i] } else { 0u64 };
                    writeln!(file, ",{a},{b},{c},{},{}", leg(0usize, 16), leg(1usize, 64)).unwrap()
                } else {
                    writeln!(file).unwrap()
                }
            }
        },
    );
    file.flush().unwrap();
    let tmp = done.with_extension("tmp");
    fs::write(&tmp, format!("{rule},{seed},{status},{t},{a}\n")).unwrap();
    fs::rename(tmp, done).unwrap();
}
fn main() {
    let path = std::env::args().nth(1).unwrap();
    let p = Path::new(&path);
    let second = std::env::args().nth(2).as_deref() == Some("follow");
    let dir = p.join(if second {
        "scratch/follow"
    } else {
        "scratch/raw"
    });
    fs::create_dir_all(&dir).unwrap();
    let rules = fs::read_to_string(p.join("rules.txt")).unwrap();
    let jobs: Vec<_> = rules
        .lines()
        .flat_map(|r| {
            (if second {
                202612240201..=202612240216
            } else {
                202612240101..=202612240108
            })
            .map(move |s| (r, s))
        })
        .collect();
    jobs.par_iter().for_each(|&(r, s)| sample(&dir, r, s));
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::HashSet;
    use turmite::walkers::{RandomWalk, Rotor};
    fn check(w: impl Walker) {
        let mut seen = HashSet::new();
        let mut ds = vec![];
        let mut actual = vec![];
        run(
            w,
            512,
            20000,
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
                ds.push((d, seen.len() as u64));
            },
            |a, q| actual.push((a, q)),
        );
        let mut expected = vec![];
        for seg in ds.split_inclusive(|x| x.0 == 0) {
            if seg.len() < 2 || seg.last().unwrap().0 != 0 {
                continue;
            }
            let peak = seg.iter().map(|x| x.0).max().unwrap();
            let first = seg.iter().position(|x| x.0 == peak).unwrap() as u64;
            let hit = seg.iter().position(|x| x.0 == 16).unwrap_or(0) as u64;
            expected.push((
                seg[0].1,
                Trip {
                    t: seg.len() as u64 - 1,
                    peak,
                    first,
                    hit,
                    deep: 0,
                    layers: [32, 64, 96].map(|h| seg.iter().filter(|x| x.0 >= h).count() as u64),
                    last: [16, 64].map(|h| seg.iter().rposition(|x| x.0 == h).unwrap_or(0) as u64),
                },
            ));
        }
        assert!(!expected.is_empty());
        assert_eq!(expected, actual);
    }
    #[test]
    fn controls() {
        check(Rotor { seed: 20261224 });
        check(RandomWalk { state: 20261224 });
        check(PatchedAnt::new(&"RLRLRLLL".parse().unwrap(), 20261224, 2));
    }
    #[test]
    fn ties() {
        let mut q = Trip::default();
        for d in (1..=128).chain([127, 128]).chain((1..128).rev()) {
            q.push(d)
        }
        assert_eq!((q.t, q.back(), q.from16(), q.deep), (257, 130, 242, 2));
        assert_eq!(q.layers, [195, 131, 67]);
        assert_eq!(q.last, [241, 193]);
    }
}
