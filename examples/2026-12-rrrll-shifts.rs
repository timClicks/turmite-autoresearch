//! First hits for experiments/active/2026-12-rrrll-shifts.
//! The phase array stores the unrotated word's absolute phases.
use std::collections::BTreeMap;
use turmite::DIRS;

const N: usize = 512;
const WORDS: [&str; 5] = ["RRRLL", "RRLLR", "RLLRR", "LLRRR", "LRRRL"];
type Point = (i32, i32);

fn index((x, y): Point) -> usize {
    let (x, y) = ((x + 256) as usize, (y + 256) as usize);
    assert!(x < N && y < N, "increase the instrument grid");
    y * N + x
}

fn distance((x, y): Point, (u, v): Point) -> usize {
    (x.abs_diff(u).max(y.abs_diff(v))) as usize
}

struct Walk {
    phase: Vec<u8>,
    pos: Point,
    h: usize,
}
impl Walk {
    fn new(p: u8) -> Self {
        Self {
            phase: vec![p; N * N],
            pos: (0, 0),
            h: 0,
        }
    }
    fn face(&self) -> Point {
        let (x, y) = self.pos;
        (x - [0, 1, 1, 0][self.h], y - [0, 0, 1, 1][self.h])
    }
    fn step(&mut self) {
        let p = &mut self.phase[index(self.pos)];
        self.h = (self.h + if *p < 3 { 1 } else { 3 }) % 4;
        *p = (*p + 1) % 5;
        let (dx, dy) = DIRS[self.h];
        self.pos.0 += dx;
        self.pos.1 += dy;
    }
}

fn profile(counts: impl Iterator<Item = (Point, u64)>, hit: Point) -> Vec<(u64, u64)> {
    let m = distance(hit, (0, 0));
    let mut totals = vec![(0, 0); m + 1];
    for (f, n) in counts {
        let d = distance(f, (0, 0));
        let j = distance(f, hit);
        assert!(d < m);
        totals[d].0 += n;
        if j <= m {
            totals[j].1 += n;
        }
    }
    for i in 1..=m {
        totals[m - i].0 += totals[m - i + 1].0;
        totals[i].1 += totals[i - 1].1;
    }
    totals
}

struct Edges {
    reads: Vec<u64>,
    sites: Vec<Point>,
}
impl Edges {
    fn new() -> Self {
        Self {
            reads: vec![0; N * N],
            sites: vec![],
        }
    }
    fn read(&mut self, site: Point) {
        let n = &mut self.reads[index(site)];
        if *n == 0 {
            self.sites.push(site);
        }
        *n += 1;
    }
    fn totals(&self, hit: Point, k: usize, p: usize) -> [u64; 4] {
        let mut sums = [0; 4];
        let w = [0, 2, 4, 6, 3];
        for &(x, y) in &self.sites {
            let n = self.reads[index((x, y))];
            // 5C - 2I is a telescoping difference at each site.
            let c = (2 * n + w[p] - w[(p + n as usize) % 5]) / 5;
            let ends = if (x + y) % 2 == 0 {
                [(x, y), (x - 1, y - 1)]
            } else {
                [(x - 1, y), (x, y - 1)]
            };
            if ends.iter().any(|&v| distance(v, (0, 0)) >= k) {
                sums[0] += n;
                sums[1] += c;
            }
            if ends.iter().any(|&v| distance(v, hit) <= k) {
                sums[2] += n;
                sums[3] += c;
            }
        }
        sums
    }
}

fn main() {
    let edges = std::env::args().nth(1).as_deref() == Some("--edges");
    let suffix = if edges {
        ",home_reads,home_cross,hit_reads,hit_cross"
    } else {
        ""
    };
    println!("rule,m,t,x,y,k,home_tail,hit_ball{suffix}");
    for (p, word) in WORDS.iter().enumerate() {
        let mut a = Walk::new(p as u8);
        let mut sites = Edges::new();
        let mut visits = vec![0_u64; N * N];
        let mut seen = BTreeMap::new();
        let mut record = 0;
        for t in 1..=1_u64 << 28 {
            let f = a.face();
            let i = index(f);
            if visits[i] == 0 {
                seen.insert(f, i);
            }
            visits[i] += 1;
            if edges {
                sites.read(a.pos);
            }
            a.step();
            let hit = a.face();
            let m = distance(hit, (0, 0));
            if m > record {
                assert_eq!(m, record + 1);
                record = m;
                let rows = profile(seen.iter().map(|(&f, &i)| (f, visits[i])), hit);
                assert_eq!(rows[0], (t, 0));
                assert!(rows[1].1 >= 1 && rows[m - 1].0 >= 1);
                for (k, (h, b)) in rows.into_iter().enumerate() {
                    let extra = if edges {
                        let [i, c, r, l] = sites.totals(hit, k, p);
                        format!(",{i},{c},{r},{l}")
                    } else {
                        String::new()
                    };
                    println!("{word},{m},{t},{},{},{k},{h},{b}{extra}", hit.0, hit.1);
                }
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use turmite::reference::Ant;

    #[test]
    fn every_shift_matches_sparse_walk_and_direct_counts() {
        for (p, word) in WORDS.iter().enumerate() {
            let mut a = Walk::new(p as u8);
            let mut sites = Edges::new();
            let mut oracle = Ant::new(word.parse().unwrap());
            let mut history = Vec::new();
            let mut edges = Vec::new();
            let mut counts = BTreeMap::new();
            let mut f = (0, 0);
            let mut record = 0;
            for _ in 0..65536 {
                history.push(f);
                *counts.entry(a.face()).or_insert(0) += 1;
                let (x, y) = oracle.pos;
                sites.read((x, y));
                let old = oracle.heading;
                oracle.step();
                edges.push((
                    f,
                    (2 * x - 1 - f.0, 2 * y - 1 - f.1),
                    oracle.heading != (old + 1) % 4,
                ));
                // A left crosses at the current site to the opposite face.
                if oracle.heading == (old + 3) % 4 {
                    f = (2 * x - 1 - f.0, 2 * y - 1 - f.1);
                }
                a.step();
                assert_eq!(
                    (a.pos, a.h, a.face()),
                    (oracle.pos, oracle.heading as usize, f)
                );
                assert_eq!(
                    a.phase[index((x, y))],
                    (p as u8 + oracle.colour_at((x, y))) % 5
                );
                let m = distance(f, (0, 0));
                if m > record {
                    record = m;
                    for (k, row) in profile(counts.iter().map(|(&v, &n)| (v, n)), f)
                        .into_iter()
                        .enumerate()
                    {
                        let h = history
                            .iter()
                            .filter(|&&(u, v)| u.abs() >= k as i32 || v.abs() >= k as i32)
                            .count();
                        let b = history
                            .iter()
                            .filter(|&&(u, v)| {
                                (u - f.0).abs() <= k as i32 && (v - f.1).abs() <= k as i32
                            })
                            .count();
                        assert_eq!(row, (h as u64, b as u64));
                        let mut expected = [0; 4];
                        for &(u, v, left) in &edges {
                            if distance(u, (0, 0)).max(distance(v, (0, 0))) >= k {
                                expected[0] += 1;
                                expected[1] += left as u64;
                            }
                            if distance(u, f).min(distance(v, f)) <= k {
                                expected[2] += 1;
                                expected[3] += left as u64;
                            }
                        }
                        assert_eq!(sites.totals(f, k, p), expected);
                    }
                }
            }
        }
    }
}
