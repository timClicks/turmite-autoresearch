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
    if std::env::args().nth(1).as_deref() == Some("--contraction") {
        return contraction();
    }
    if std::env::args().nth(1).as_deref() == Some("--singleton") {
        return singleton();
    }
    if std::env::args().nth(1).as_deref() == Some("--prefixes") {
        return prefixes(&std::env::args().nth(2).expect("new path for prefix peaks"));
    }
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

#[derive(Clone, Copy, Default, Debug, PartialEq, Eq)]
struct Peak {
    t: u64,
    c: i64,
    reads: i64,
}
impl Peak {
    fn excess(&self) -> i64 {
        5 * self.c - 2 * self.reads
    }
    fn consider(&mut self, t: u64, c: i64, reads: i64) {
        let now = Peak { t, c, reads };
        if c > 0 && (self.t == 0 || now.excess() > self.excess()) {
            *self = now;
        }
    }
}

#[derive(Default)]
struct Tail {
    i: i64,
    u: i64,
    c: i64,
    incident: Peak,
    expanded: Peak,
}

fn update(tails: &mut [Tail], t: u64, f: Point, site: Point, left: bool) {
    let other = (2 * site.0 - 1 - f.0, 2 * site.1 - 1 - f.1);
    let r = distance(f, (0, 0));
    let last = r.max(distance(other, (0, 0)));
    // The edge touches precisely tails 1..=last. The expansion also
    // includes reads directed inward from the boundary at radius r.
    for tail in &mut tails[1..=last] {
        tail.u += 1;
        tail.i += 1;
        if left {
            tail.c += 1;
            // Right turns cannot make either excess increase.
            tail.incident.consider(t, tail.c, tail.i);
            tail.expanded.consider(t, tail.c, tail.u);
        }
    }
    if r + 1 > last {
        tails[r + 1].u += 1;
    }
}

fn prefixes(path: &str) {
    use std::io::{BufWriter, Write};
    let mut out = BufWriter::new(std::fs::File::create_new(path).unwrap());
    writeln!(out, "rule,budget,d,kind,t,crossings,reads,excess").unwrap();
    println!("rule,m,t,x,y,reads,crossings");
    for (p, power) in [(0, 20), (1, 30)] {
        let word = WORDS[p];
        let budget = 1u64 << power;
        let mut tails: Vec<_> = (0..N).map(|_| Tail::default()).collect();
        let mut sites = Edges::new();
        let mut crossings = vec![0u64; N * N];
        let mut a = Walk::new(p as u8);
        let mut record = 0;
        for t in 1..=budget {
            let f = a.face();
            let site = a.pos;
            sites.read(site);
            a.step();
            let hit = a.face();
            let left = hit != f;
            crossings[index(site)] += left as u64;
            update(&mut tails, t, f, site, left);
            let m = distance(hit, (0, 0));
            if m > record {
                assert_eq!(m, record + 1);
                record = m;
                for &(x, y) in &sites.sites {
                    let i = index((x, y));
                    println!("{word},{m},{t},{x},{y},{},{}", sites.reads[i], crossings[i]);
                }
            }
        }
        for (d, tail) in tails.iter().enumerate().filter(|(_, v)| v.c > 0) {
            for (kind, peak) in [("incident", tail.incident), ("expanded", tail.expanded)] {
                writeln!(
                    out,
                    "{word},{budget},{d},{kind},{},{},{},{}",
                    peak.t,
                    peak.c,
                    peak.reads,
                    peak.excess()
                )
                .unwrap();
            }
        }
    }
    out.flush().unwrap();
}

#[test]
fn peaks_match_every_reference_prefix() {
    use turmite::reference::Ant;
    for word in &WORDS[..2] {
        let mut a = Ant::new(word.parse().unwrap());
        let mut f = (0, 0);
        let mut tails: Vec<_> = (0..N).map(|_| Tail::default()).collect();
        let mut totals = [[0i64; 3]; 32];
        let mut expected = [[Peak::default(); 2]; 32];
        for t in 1..=65536 {
            let (x, y) = a.pos;
            let old = a.heading;
            a.step();
            let left = a.heading == (old + 3) % 4;
            update(&mut tails, t, f, (x, y), left);
            let corners = [(x, y), (x - 1, y), (x, y - 1), (x - 1, y - 1)];
            let radius = |&(u, v): &Point| u.abs().max(v.abs());
            let outer = corners
                .iter()
                .filter(|&&(u, v)| (u + v) % 2 == 0)
                .map(radius)
                .max()
                .unwrap();
            assert!(outer < 32);
            for d in 1..32 {
                let inc = outer >= d as i32;
                totals[d][0] += inc as i64;
                totals[d][1] += (radius(&f) >= d as i32 - 1) as i64;
                totals[d][2] += (inc && left) as i64;
                let [i, u, c] = totals[d];
                assert_eq!([tails[d].i, tails[d].u, tails[d].c], [i, u, c]);
                for (k, reads) in [i, u].into_iter().enumerate() {
                    let best = &mut expected[d][k];
                    if c > 0 && (best.t == 0 || 5 * (c - best.c) > 2 * (reads - best.reads)) {
                        *best = Peak { t, c, reads };
                    }
                }
                assert_eq!(expected[d], [tails[d].incident, tails[d].expanded]);
            }
            if left {
                f = (2 * x - 1 - f.0, 2 * y - 1 - f.1);
            }
        }
    }
}

// Include the centre. Its own supply is zero whenever we test its demand.
fn nearby((x, y): Point) -> Vec<Point> {
    let mut region = std::collections::BTreeSet::from([(x, y)]);
    for _ in 0..2 {
        let before = region.clone();
        for (u, v) in before {
            let faces = if (u + v) % 2 == 0 {
                [(u, v), (u - 1, v - 1)]
            } else {
                [(u - 1, v), (u, v - 1)]
            };
            for (a, b) in faces {
                region.extend([(a, b), (a + 1, b), (a, b + 1), (a + 1, b + 1)]);
            }
        }
    }
    region.into_iter().collect()
}

struct Ledger {
    z: Vec<i64>,
    available: Vec<i64>,
    a: i64,
    b: i64,
}

impl Ledger {
    fn new(a: i64, b: i64) -> Self {
        Self {
            z: vec![0; N * N],
            available: vec![0; N * N],
            a,
            b,
        }
    }
    fn change(&mut self, site: Point, left: bool, neighbours: &[Point]) -> Option<Point> {
        let i = index(site);
        let old = self.z[i];
        self.z[i] += self.a * (left as i64) - self.b;
        let delta = old.min(0) - self.z[i].min(0);
        // Only the changed site's demand and its neighbours' supply can change.
        // Until we stop, every other comparison was true at the previous step.
        if delta != 0 {
            for &other in neighbours {
                let j = index(other);
                self.available[j] += delta;
                if self.z[j] > self.available[j] {
                    return Some(other);
                }
            }
        }
        (self.z[i] > self.available[i]).then_some(site)
    }
}

fn singleton() {
    let mut walk = Walk::new(1);
    let mut links = vec![Vec::new(); N * N];
    let mut ledgers = [Ledger::new(5, 2), Ledger::new(99, 40)];
    let mut done = [false; 2];
    let mut reads = vec![0; N * N];
    let mut crossings = vec![0; N * N];
    println!("a,b,through,found,x,y,reads,crossings,demand,available");
    for t in 1..=1 << 24 {
        let site = walk.pos;
        let i = index(site);
        if links[i].is_empty() {
            links[i] = nearby(site);
        }
        let f = walk.face();
        walk.step();
        let left = f != walk.face();
        reads[i] += 1;
        crossings[i] += left as i32;
        for (k, l) in ledgers.iter_mut().enumerate() {
            if done[k] {
                continue;
            }
            if let Some((x, y)) = l.change(site, left, &links[i]) {
                let j = index((x, y));
                let supply: i64 = nearby((x, y))
                    .into_iter()
                    .map(|p| (-l.z[index(p)]).max(0))
                    .sum();
                assert_eq!(supply, l.available[j]);
                println!(
                    "{},{},{t},1,{x},{y},{},{},{},{}",
                    l.a, l.b, reads[j], crossings[j], l.z[j], supply
                );
                done[k] = true;
            }
        }
        if done == [true, true] {
            break;
        }
    }
    for (k, l) in ledgers.iter().enumerate() {
        if !done[k] {
            println!("{},{},{},0,,,,,,", l.a, l.b, 1 << 24);
        }
    }
}

#[test]
fn singleton_matches_full_recount() {
    use turmite::reference::Ant;
    let endpoints = |(x, y): Point| {
        [(x, y), (x - 1, y), (x, y - 1), (x - 1, y - 1)]
            .into_iter()
            .filter(|(u, v)| (u + v) % 2 == 0)
            .collect::<Vec<_>>()
    };
    for (a, b) in [(5, 2), (99, 40)] {
        let mut oracle = Ant::new("RRLLR".parse().unwrap());
        let mut ledger = Ledger::new(a, b);
        let mut history = BTreeMap::<Point, (i64, i64)>::new();
        for _ in 0..4096 {
            let site = oracle.pos;
            let old = oracle.heading;
            oracle.step();
            let left = oracle.heading != (old + 1) % 4;
            let pair = history.entry(site).or_default();
            pair.0 += 1;
            pair.1 += left as i64;
            let witness = ledger.change(site, left, &nearby(site));
            let mut failed = false;
            for (&p, &(i, c)) in &history {
                let z = a * c - b * i;
                if z <= 0 {
                    continue;
                }
                let faces = endpoints(p);
                let mut supply = 0;
                for (&q, &(j, d)) in &history {
                    if b * j <= a * d {
                        continue;
                    }
                    if endpoints(q)
                        .iter()
                        .any(|&v| faces.iter().any(|&u| distance(u, v) <= 1))
                    {
                        supply += b * j - a * d;
                    }
                }
                failed |= z > supply;
            }
            assert_eq!(witness.is_some(), failed);
            if failed {
                break;
            }
        }
    }
}

// P12--P15. All cross products fit i64 at 2^28, including |5C-2U|*B.
#[derive(Clone, Copy, Default, Debug, PartialEq, Eq)]
struct Layer {
    b: i64,
    v: i64,
    c: i64,
    f: i64,
}
#[derive(Clone, Copy, Default, Debug, PartialEq, Eq)]
struct Maximum {
    t: u64,
    num: i64,
    den: i64,
    at: Layer,
}
impl Maximum {
    fn offer(&mut self, t: u64, num: i64, den: i64, at: Layer) {
        if self.t == 0 || num * self.den > self.num * den {
            *self = Self { t, num, den, at };
        }
    }
}
#[derive(Default)]
struct Profile {
    total: Layer,
    best: [Maximum; 4],
}
impl Profile {
    fn observe(&mut self, t: u64) {
        let l = self.total;
        let u = l.b + l.v;
        self.best[0].offer(t, l.v, l.b, l);
        self.best[1].offer(t, l.f, l.b, l);
        self.best[2].offer(t, 5 * l.c - 2 * u, l.b, l);
        if 2 * l.c >= u && l.c > 0 {
            self.best[3].offer(t, l.v, l.c, l);
        }
    }
}

fn update_layers(rows: &mut [Profile], t: u64, old: Point, new: Point, fresh: bool) {
    let r = distance(old, (0, 0));
    let s = distance(new, (0, 0));
    // Deeper layers see no change, even on an outward crossing:
    // its new face is on their boundary or inside it.
    for (d, row) in rows[..=r].iter_mut().enumerate() {
        let l = &mut row.total;
        l.b += (r == d) as i64;
        l.v += (r > d) as i64;
        l.c += (old != new && r.max(s) > d) as i64;
        l.f += (fresh && s > d) as i64;
        row.observe(t);
    }
}

fn contraction() {
    println!("rule,d,ratio,t,numerator,denominator,B,V,C,F");
    for (p, word) in WORDS.iter().enumerate() {
        let mut ant = Walk::new(p as u8);
        let mut seen = vec![false; N * N];
        seen[index((0, 0))] = true;
        let mut rows: Vec<_> = (0..N).map(|_| Profile::default()).collect();
        for t in 1..=1u64 << 28 {
            let old = ant.face();
            ant.step();
            let new = ant.face();
            let i = index(new);
            update_layers(&mut rows, t, old, new, !seen[i]);
            seen[i] = true;
        }
        for (d, row) in rows.iter().enumerate().filter(|(_, x)| x.total.b > 0) {
            for (kind, m) in ["V/B", "F/B", "X/B", "V/C"].iter().zip(&row.best) {
                let l = m.at;
                println!(
                    "{word},{d},{kind},{},{},{},{},{},{},{}",
                    m.t, m.num, m.den, l.b, l.v, l.c, l.f
                );
            }
        }
    }
}

#[test]
fn layers_match_sparse_reference() {
    use std::collections::BTreeSet;
    for word in WORDS {
        let mut a = turmite::reference::Ant::new(word.parse().unwrap());
        let mut face = (0, 0);
        let mut seen = BTreeSet::from([face]);
        let mut rows: Vec<_> = (0..32).map(|_| Profile::default()).collect();
        let mut history = Vec::new();
        let mut visits = [0i64; 32];
        let mut exits = [0i64; 32];
        let mut check = [[Maximum::default(); 4]; 32];
        for t in 1..=16384 {
            let prev = face;
            let ((x, y), h) = (a.pos, a.heading);
            a.step();
            if a.heading == (h + 3) % 4 {
                face = (2 * x - 1 - face.0, 2 * y - 1 - face.1);
            }
            history.push((prev, face));
            let is_new = seen.insert(face);
            update_layers(&mut rows, t, prev, face, is_new);
            let radius = |(x, y): Point| x.abs().max(y.abs()) as usize;
            visits[radius(prev)] += 1;
            if face != prev {
                exits[radius(prev).max(radius(face))] += 1;
            }
            for d in 0..32 {
                let b = visits[d];
                let v = visits[d + 1..].iter().sum::<i64>();
                let c = exits[d + 1..].iter().sum::<i64>();
                let f = seen.iter().filter(|&&u| radius(u) > d).count() as i64;
                let at = Layer { b, v, c, f };
                assert_eq!(rows[d].total, at);
                if t % 2048 == 0 {
                    assert_eq!(
                        v,
                        history.iter().filter(|&&(u, _)| radius(u) > d).count() as i64
                    );
                    assert_eq!(
                        c,
                        history
                            .iter()
                            .filter(|&&(u, w)| u != w && (radius(u) > d || radius(w) > d))
                            .count() as i64
                    );
                }
                let valid = 2 * c >= b + v && c > 0;
                for (k, (num, den)) in [
                    (v, b),
                    (f, b),
                    (5 * c - 2 * (b + v), b),
                    (v, if valid { c } else { 0 }),
                ]
                .into_iter()
                .enumerate()
                {
                    let best = &mut check[d][k];
                    if den > 0
                        && (best.den == 0
                            || (num as f64) / (den as f64) > (best.num as f64) / (best.den as f64))
                    {
                        *best = Maximum { t, num, den, at };
                    }
                }
                assert_eq!(check[d], rows[d].best);
            }
        }
    }
}
