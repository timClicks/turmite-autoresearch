//! Q36 occupation replay. Feed rev4_ants.csv on stdin.
use rayon::prelude::*;
use std::io::Read;
use turmite::{
    DIRS, Rule,
    first_passage::DepthField,
    walkers::{PatchedAnt, Walker},
};

// A/P can exceed four times the first-passage instrument's 65-cell limit.
const CLAMP: u8 = u8::MAX;

#[derive(Default, Debug)]
struct Count {
    expected: [f64; 2],
    fixed: u64,
    interior: u64,
    deep: u64,
    reached: u64,
    pending: u64,
    hit: bool,
}
impl Count {
    fn sample(&mut self, d: u8, h: u64, inside: bool, available: [f64; 2]) {
        self.observe(d, h, inside);
        if inside && d > 0 {
            self.fixed += u64::from(d >= 8);
            for (sum, share) in self.expected.iter_mut().zip(available) {
                *sum += share;
            }
        }
    }
    fn observe(&mut self, d: u8, h: u64, inside: bool) {
        if d == 0 {
            self.pending = 0;
            self.hit = false;
            return;
        }
        self.hit |= d as u64 >= h;
        if !inside {
            return;
        }
        self.interior += 1;
        self.deep += u64::from(d as u64 >= h);
        if self.hit {
            self.reached += self.pending + 1;
            self.pending = 0
        } else {
            self.pending += 1
        }
    }
}

struct Geometry([u64; CLAMP as usize + 1]);

impl Geometry {
    fn insert(&mut self, f: &mut DepthField, i: usize, x: i64, y: i64) -> [f64; 2] {
        f.visit_observing::<CLAMP>(i, x, y, |old, new| {
            if let Some(d) = old {
                self.0[d as usize] -= 1;
            }
            self.0[new as usize] += 1;
        });
        let a = f.region.area;
        let p = f.region.perimeter;
        assert_eq!(self.0[0], p);
        assert_eq!(self.0.iter().sum::<u64>(), a);
        if a == p {
            return [0.; 2];
        }
        let h = a.div_ceil(4 * p);
        assert!(h <= CLAMP as u64);
        [h, 8].map(|k| self.0[k as usize..].iter().sum::<u64>() as f64 / (a - p) as f64)
    }

    fn check(&self, f: &DepthField, sites: &[usize]) {
        let mut direct = [0; CLAMP as usize + 1];
        let n = f.size as isize;
        for &i in sites {
            let r = (1..=CLAMP as isize).find(|&r| {
                (-r..=r).any(|x| {
                    let y = r - x.abs();
                    [y, -y]
                        .iter()
                        .any(|z| !f.region.visited((i as isize + x + n * z) as usize))
                })
            });
            direct[r.map_or(CLAMP as usize, |k| k as usize - 1)] += 1;
        }
        assert_eq!(self.0, direct);
    }
}

fn replay(mut w: impl Walker, n: usize, steps: usize, oracle: bool) -> (Count, u64, u64) {
    let mut f = DepthField::new(n);
    let mut grid = vec![0u8; n * n];
    let (mut x, mut y, mut heading) = (0i64, 0i64, 0u8);
    let mut i = n / 2 * (n + 1);
    let mut geo = Geometry([0; CLAMP as usize + 1]);
    let mut available = geo.insert(&mut f, i, x, y);
    let mut sites = vec![i];
    if oracle {
        geo.check(&f, &sites);
    }
    grid[i] = w.initial_cell(x, y);
    let mut c = Count::default();
    for t in 0..steps {
        let h = f.region.area.div_ceil(4 * f.region.perimeter);
        assert!(h <= CLAMP as u64);
        let d = f.depth(i);
        if oracle {
            // The first empty diamond shell is one beyond the closest boundary.
            let empty = (1..n as isize / 2)
                .find(|&r| {
                    (-r..=r).any(|a| {
                        let b = r - a.abs();
                        [b, -b]
                            .iter()
                            .any(|z| !f.region.visited((i as isize + a + n as isize * z) as usize))
                    })
                })
                .unwrap();
            assert_eq!(d, (empty - 1).min(CLAMP as isize) as u8);
        }
        c.sample(d, h, t >= steps / 2, available);
        w.step(&mut grid[i], &mut heading);
        let (dx, dy) = DIRS[heading as usize];
        x += dx as i64;
        y += dy as i64;
        assert!(x.abs().max(y.abs()) < n as i64 / 2 - 2);
        i = ((n as i64 / 2 + y) * n as i64 + n as i64 / 2 + x) as usize;
        if !f.region.visited(i) {
            available = geo.insert(&mut f, i, x, y);
            if oracle {
                sites.push(i);
                geo.check(&f, &sites);
            }
            grid[i] = w.initial_cell(x, y)
        }
    }
    // The endpoint flag is known even though its next step isn't counted.
    c.observe(
        f.depth(i),
        f.region.area.div_ceil(4 * f.region.perimeter),
        false,
    );
    if c.hit {
        c.reached += c.pending;
        c.pending = 0
    }
    assert_eq!(f.decreases, 0);
    (c, f.region.area, f.region.perimeter)
}

fn main() {
    let extend = std::env::args().any(|a| a == "--extend");
    let paired = extend || std::env::args().any(|a| a == "--paired");
    let size = if extend && std::env::args().any(|a| a == "--double") {
        8192
    } else {
        4096
    };
    let geometry = paired || std::env::args().any(|a| a == "--geometry");
    let mut csv = String::new();
    std::io::stdin().read_to_string(&mut csv).unwrap();
    let rows: Vec<_> = csv
        .lines()
        .filter(|l| paired || l.split(',').nth(6) == Some("24"))
        .collect();
    if extend {
        assert!(!rows.is_empty());
    } else if paired {
        assert!(matches!(rows.len(), 104 | 224));
    } else {
        assert_eq!(rows.len(), 48);
    }
    let out: Vec<_> = rows
        .par_iter()
        .map(|line| {
            let v: Vec<_> = line.split(',').collect();
            let (r, s) = v[0].split_once('@').unwrap();
            let rule: Rule = r.parse().unwrap();
            let (c, a, p) = replay(
                PatchedAnt::new(&rule, s.parse().unwrap(), 2),
                size,
                if extend { 1 << 26 } else { 1 << 24 },
                false,
            );
            if paired {
                assert!(c.interior > 0);
            } else {
                assert_eq!(a.to_string(), v[3]);
                assert_eq!(p.to_string(), v[9]);
                assert_eq!(c.interior.to_string(), v[5]);
                assert!(c.reached > 0);
            }
            let mut row = format!(
                "{},{a},{p},{},{},{},{}",
                v[0], c.interior, c.deep, c.reached, c.pending
            );
            if geometry {
                let [g, g8] = c.expected.map(|s| s / c.interior as f64);
                row.push_str(&format!(",{g:.12},{},{g8:.12}", c.fixed));
            }
            row
        })
        .collect();
    println!(
        "spec,area,perimeter,interior,D,R,U{}",
        if geometry { ",G,D8,G8" } else { "" }
    );
    for row in out {
        println!("{row}")
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use turmite::walkers::{RandomWalk, Rotor};
    #[test]
    fn beyond_first_passage_limit() {
        let mut f = DepthField::new(160);
        let mut geo = Geometry([0; CLAMP as usize + 1]);
        for y in -75..=75 {
            for x in -75..=75 {
                geo.insert(&mut f, ((80 + y) * 160 + 80 + x) as usize, x, y);
            }
        }
        assert_eq!(f.depth(80 * 161), 75);
        for d in 0..=75 {
            assert_eq!(geo.0[d..].iter().sum::<u64>(), (151 - 2 * d as u64).pow(2));
        }
    }
    #[test]
    fn square_with_hole() {
        let mut f = DepthField::new(64);
        let mut geo = Geometry([0; CLAMP as usize + 1]);
        let mut sites = vec![];
        let centre = 32 * 65;
        for y in -10i64..=10 {
            for x in -10i64..=10 {
                if (x, y) == (0, 0) {
                    continue;
                }
                let i = (centre as i64 + x + 64 * y) as usize;
                geo.insert(&mut f, i, x, y);
                sites.push(i);
            }
        }
        geo.check(&f, &sites);
        let shares = geo.insert(&mut f, centre, 0, 0);
        sites.push(centre);
        geo.check(&f, &sites);
        // ceil(441 / (4*80)) = 2, leaving 17² out of 19² interior sites.
        assert_eq!(shares, [289. / 361., 25. / 361.]);
    }
    #[test]
    fn unequal_times() {
        let mut c = Count::default();
        c.sample(8, 2, false, [1., 1.]);
        c.sample(0, 2, true, [1., 1.]);
        for _ in 0..3 {
            c.sample(1, 2, true, [0.5, 0.25]);
        }
        c.sample(0, 2, true, [0., 0.]);
        c.sample(8, 2, true, [1., 0.5]);
        assert_eq!(c.expected, [2.5, 1.25]);
        assert_eq!((c.interior, c.deep, c.fixed), (4, 1, 1));
    }
    #[test]
    fn controls() {
        let seed = 20261218;
        replay(RandomWalk { state: seed }, 512, 4096, true);
        replay(Rotor { seed }, 512, 4096, true);
    }
    #[test]
    fn laps() {
        for k in [1, 8] {
            let path = "NESE".repeat(k)
                + &"NWSE".repeat(64)
                + &"NESE".repeat(8 - k)
                + &"NWSW".repeat(8)
                + "NW";
            let mut c = Count::default();
            let (mut x, mut y) = (1, 0);
            for b in path.bytes() {
                c.observe(x.min(17 - y), 9, true);
                match b {
                    b'N' => y += 1,
                    b'S' => y -= 1,
                    b'E' => x += 1,
                    _ => x -= 1,
                }
            }
            assert_eq!((x, y), (0, 1));
            assert_eq!(
                (c.interior, c.reached, c.deep),
                (322, 322, if k == 1 { 34 } else { 290 })
            );
        }
    }
    #[test]
    fn cuts() {
        let mut c = Count::default();
        c.observe(2, 2, false);
        for d in [1, 0, 1, 1, 2, 1, 0, 1] {
            c.observe(d, 2, true)
        }
        assert_eq!((c.interior, c.deep, c.reached, c.pending), (6, 1, 5, 1));
        c.observe(0, 2, false);
        assert_eq!(c.pending, 0);
    }
}
