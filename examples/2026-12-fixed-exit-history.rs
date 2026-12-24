//! Which turns did the current members bring into each strip?
use rayon::prelude::*;
use std::{
    fs,
    io::{BufWriter, Write},
    path::Path,
};
use turmite::{
    DIRS, Rule, Turn,
    first_passage::DepthField,
    walkers::{PatchedAnt, Walker},
};

const N: usize = 4096;

#[derive(Default, Clone, Copy)]
struct Cell {
    phase: u8,
    // Bits 0..4 are the turns just before crossing depths 1,9,17,25,33.
    entry: u8,
    touched: u8,
}
impl Cell {
    fn new(phase: u8, right: bool) -> Self {
        Self {
            phase,
            entry: if right { 31 } else { 0 },
            touched: 0,
        }
    }

    fn record(&mut self, d: u8, right: bool) {
        // Depth never decreases. Each write replaces only the still-future
        // snapshots, even if a subsequent hole fill crosses several at once.
        if d <= 32 {
            let keep = (1u8 << d.div_ceil(8)) - 1;
            self.entry = (self.entry & keep) | if right { 31 ^ keep } else { 0 };
        }
        if d >= 25 {
            self.touched |= if d >= 33 { 3 } else { 1 };
        }
    }
}

fn snapshot(sites: &[usize], cells: &[Cell], f: &DepthField, rule: &Rule) -> [[u32; 10]; 2] {
    let mut counts = [[0; 10]; 2];
    for &i in sites {
        let d = f.depth(i);
        if !(25..=40).contains(&d) {
            continue;
        }
        let strip = usize::from(d >= 33);
        let row = &mut counts[strip];
        let c = cells[i];
        let now = rule.0[c.phase as usize] == Turn::R;
        let entry = c.entry & (8 << strip) != 0;
        row[0] += 1;
        row[1] += u32::from(now);
        for k in 0..=3 + strip {
            row[k + 2] += u32::from((c.entry >> k) & 1);
        }
        row[7] += u32::from((c.touched >> strip) & 1);
        row[8] += u32::from(!entry && now);
        row[9] += u32::from(entry && !now);
    }
    counts
}

struct Observation {
    area: u64,
    trip: u64,
    t: u64,
    counts: [[u32; 10]; 2],
}
impl Observation {
    fn emit(self, out: &mut impl Write, target: u8, end: u64) {
        write!(
            out,
            "{},{},{},{}",
            self.area,
            self.trip,
            target,
            end - self.t
        )
        .unwrap();
        for n in self.counts.into_iter().flatten() {
            write!(out, ",{n}").unwrap();
        }
        writeln!(out).unwrap();
    }
}

fn sample(dir: &Path, word: &str, seed: u64) {
    let path = dir.join(format!("{word}_{seed}"));
    let done = path.with_extension("done");
    if done.exists() {
        return;
    }
    let mut out = BufWriter::new(fs::File::create(path.with_extension("csv")).unwrap());
    let rule: Rule = word.parse().unwrap();
    let right = |phase: u8| rule.0[phase as usize] == Turn::R;
    let mut ant = PatchedAnt::new(&rule, seed, 2);
    let mut cells = vec![Cell::default(); N * N];
    let mut sites = Vec::new();
    let mut f = DepthField::new(N);
    let (mut x, mut y, mut h) = (0i64, 0i64, 0u8);
    let mut armed = false;
    let mut inside = false;
    let mut trip = 0;
    let mut next = 88;
    let mut pending: Option<Observation> = None;
    let mut t = 0u64;
    let status = loop {
        if x.abs().max(y.abs()) >= N as i64 / 2 - 3 {
            break "edge";
        }
        let i = (y + N as i64 / 2) as usize * N + (x + N as i64 / 2) as usize;
        let birth = !f.region.visited(i);
        if birth {
            sites.push(i);
            let phase = ant.initial_cell(x, y);
            cells[i] = Cell::new(phase, right(phase));
            f.visit_observing::<255>(i, x, y, |_, _| {});
        }
        let d = f.depth(i);
        let area = f.region.area;
        if area == 221184 {
            break "done";
        }
        if t == 1 << 29 {
            break "cap";
        }
        if matches!(area,49152..=98303|110592..=221183) {
            let observe = || Observation {
                area,
                trip,
                t,
                counts: snapshot(&sites, &cells, &f, &rule),
            };
            if birth && area % 1024 == 0 {
                observe().emit(&mut out, 0, t);
            }
            // Independent implementation of the late-40 eligibility in core.
            if d == 0 {
                assert!(!inside);
                armed = false;
                trip += 1;
            } else if d == 24 {
                if let Some(o) = pending.take() {
                    o.emit(&mut out, d, t);
                }
                armed = true;
                inside = false;
                next = 88;
            } else if !inside {
                inside = armed && d == 40;
            } else if d == 88 {
                if let Some(o) = pending.take() {
                    o.emit(&mut out, d, t);
                }
                next = 72;
            } else if d == next {
                if d == 40 {
                    assert!(pending.replace(observe()).is_none());
                    next = 24;
                } else {
                    next -= 16;
                }
            }
        }
        let cell = &mut cells[i];
        ant.step(&mut cell.phase, &mut h);
        if d <= 40 {
            cell.record(d, right(cell.phase));
        }
        let (dx, dy) = DIRS[h as usize];
        x += dx as i64;
        y += dy as i64;
        t += 1;
    };
    assert_eq!(f.decreases, 0);
    assert!(status != "done" || pending.is_none());
    out.flush().unwrap();
    let tmp = path.with_extension("tmp");
    fs::write(
        &tmp,
        format!("{word},{seed},{status},{t},{}", f.region.area),
    )
    .unwrap();
    fs::rename(tmp, done).unwrap();
}

fn main() {
    let mut args = std::env::args().skip(1);
    let root = args.next().unwrap();
    let stage = args.next().unwrap();
    let seeds = match stage.as_str() {
        "historycheck" => 202612245301..=202612245302,
        "history" => 202612250101..=202612250116,
        _ => panic!("expected historycheck or history"),
    };
    let dir = Path::new(&root).join("scratch").join(stage);
    fs::create_dir_all(&dir).unwrap();
    let jobs: Vec<_> = ["RLLLRRLRRRLR", "RLRLLLLLLRLR"]
        .into_iter()
        .flat_map(|r| seeds.clone().map(move |s| (r, s)))
        .collect();
    jobs.par_iter()
        .for_each(|&(word, seed)| sample(&dir, word, seed));
}

#[cfg(test)]
mod tests {
    use super::*;
    use proptest::prelude::*;

    proptest! {
        #[test]
        fn history_matches_first_crossings(initial in any::<bool>(), events in prop::collection::vec((0u8..=40,any::<bool>()),0..150)) {
            let mut events = events;
            events.sort_by_key(|e|e.0);
            let mut cell = Cell::new(0,initial);
            let mut now = initial;
            let mut entry = [None;5];
            let mut touched = [false;2];
            for (d,write) in events.into_iter().chain([(40,false)]) {
                for (j,threshold) in [1,9,17,25,33].into_iter().enumerate() {
                    if d >= threshold {
                        let expected = *entry[j].get_or_insert(now);
                        prop_assert_eq!(cell.entry & (1<<j) != 0,expected);
                    }
                }
                for (k,threshold) in [25,33].into_iter().enumerate() {
                    prop_assert_eq!(cell.touched & (1<<k) != 0,touched[k]);
                    touched[k] |= d >= threshold;
                }
                cell.record(d,write);
                now = write;
            }
        }
    }
}
