//! Q36 occupation replay. Feed rev4_ants.csv on stdin.
use rayon::prelude::*;
use std::io::Read;
use turmite::{
    DIRS, Rule,
    first_passage::{CLAMP, DepthField},
    walkers::{PatchedAnt, Walker},
};

#[derive(Default, Debug)]
struct Count {
    interior: u64,
    deep: u64,
    reached: u64,
    pending: u64,
    hit: bool,
}
impl Count {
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

fn replay(mut w: impl Walker, n: usize, steps: usize, oracle: bool) -> (Count, u64, u64) {
    let mut f = DepthField::new(n);
    let mut grid = vec![0u8; n * n];
    let (mut x, mut y, mut heading) = (0i64, 0i64, 0u8);
    let mut i = n / 2 * (n + 1);
    f.visit(i, x, y);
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
        c.observe(d, h, t >= steps / 2);
        w.step(&mut grid[i], &mut heading);
        let (dx, dy) = DIRS[heading as usize];
        x += dx as i64;
        y += dy as i64;
        assert!(x.abs().max(y.abs()) < n as i64 / 2 - 2);
        i = ((n as i64 / 2 + y) * n as i64 + n as i64 / 2 + x) as usize;
        if !f.region.visited(i) {
            f.visit(i, x, y);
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
    let mut csv = String::new();
    std::io::stdin().read_to_string(&mut csv).unwrap();
    let rows: Vec<_> = csv
        .lines()
        .filter(|l| l.split(',').nth(6) == Some("24"))
        .collect();
    assert_eq!(rows.len(), 48);
    let out: Vec<_> = rows
        .par_iter()
        .map(|line| {
            let v: Vec<_> = line.split(',').collect();
            let (r, s) = v[0].split_once('@').unwrap();
            let rule: Rule = r.parse().unwrap();
            let (c, a, p) = replay(
                PatchedAnt::new(&rule, s.parse().unwrap(), 2),
                4096,
                1 << 24,
                false,
            );
            assert_eq!(a.to_string(), v[3]);
            assert_eq!(p.to_string(), v[9]);
            assert_eq!(c.interior.to_string(), v[5]);
            assert!(c.reached > 0);
            format!(
                "{},{a},{p},{},{},{},{}",
                v[0], c.interior, c.deep, c.reached, c.pending
            )
        })
        .collect();
    println!("spec,area,perimeter,interior,D,R,U");
    for row in out {
        println!("{row}")
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use turmite::walkers::{RandomWalk, Rotor};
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
