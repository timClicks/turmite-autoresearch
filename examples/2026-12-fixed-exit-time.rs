//! Measure available time and the first three writes without selecting successes.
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

const SIDE: usize = 4096;
const END: usize = 221184;
const NEVER: u32 = u32::MAX;

#[derive(Clone, Copy, Default)]
struct Clock {
    steps: u32,
    scaled: u64,
}

#[derive(Default)]
struct Site {
    index: usize,
    born: Clock,
    phase: u8,
    writes: [Clock; 3],
    count: usize,
    // First areas where depth reaches 1, 25 and 33.
    entry: [u32; 3],
}

// Depth >= k iff every cell of the closed L1 ball of radius k has been
// visited. Its last birth determines the crossing even when a hole closes.
// Include the centre in every dilation so parity never discards neighbours.
fn crossings(sites: &mut [Site], ranks: &[u32], side: usize) {
    let mut current: Vec<_> = (0..sites.len() as u32).collect();
    current[0] = NEVER;
    let mut next = vec![NEVER; sites.len()];
    let neighbours: Vec<_> = sites
        .iter()
        .map(|s| {
            let i = s.index;
            if i == 0 {
                return [0; 4];
            }
            [ranks[i - 1], ranks[i + 1], ranks[i - side], ranks[i + side]]
        })
        .collect();
    for radius in 1..=33 {
        for j in 1..sites.len() {
            next[j] = neighbours[j]
                .iter()
                .fold(current[j], |m, &k| m.max(current[k as usize]));
        }
        std::mem::swap(&mut current, &mut next);
        if let Some(k) = [1, 25, 33].iter().position(|&r| r == radius) {
            for (s, &a) in sites.iter_mut().zip(&current) {
                s.entry[k] = a;
            }
        }
    }
}

fn emit(out: &mut impl Write, sites: &[Site]) {
    for s in &sites[1..] {
        let [start, lo, hi] = s.entry;
        if lo >= END as u32 || hi <= 49152 || lo == hi {
            continue;
        }
        let b = sites[start as usize].born;
        let e = sites[lo as usize].born;
        let mut row = [u64::MAX; 10];
        row[0] = lo as u64;
        row[1] = hi as u64;
        row[2] = (e.steps - b.steps) as u64;
        row[6] = e.scaled - b.scaled;
        for (k, w) in s.writes[..s.count].iter().enumerate() {
            assert!(b.steps < w.steps && w.steps <= e.steps);
            assert!(b.scaled < w.scaled && w.scaled <= e.scaled);
            row[3 + k] = (w.steps - b.steps) as u64;
            row[7 + k] = w.scaled - b.scaled;
        }
        for v in row {
            out.write_all(&v.to_le_bytes()).unwrap();
        }
    }
}

fn sample(dir: &Path, word: &str, seed: u64) {
    let path = dir.join(format!("{word}_{seed}"));
    let done = path.with_extension("done");
    if done.exists() {
        return;
    }
    let rule: Rule = word.parse().unwrap();
    let mut ant = PatchedAnt::new(&rule, seed, 2);
    let mut field = DepthField::new(SIDE);
    let mut rank = vec![0u32; SIDE * SIDE];
    // Zero is the sentinel for cells still unvisited at the end of the run.
    let mut sites = vec![Site::default()];
    let (mut x, mut y, mut h) = (0i64, 0i64, 0u8);
    let mut clock = Clock::default();
    let mut unit = 0u64;
    let status = loop {
        if x.abs().max(y.abs()) >= SIDE as i64 / 2 - 3 {
            break "edge";
        }
        let i = (y + SIDE as i64 / 2) as usize * SIDE + (x + SIDE as i64 / 2) as usize;
        if rank[i] == 0 {
            rank[i] = sites.len() as u32;
            sites.push(Site {
                index: i,
                born: clock,
                phase: ant.initial_cell(x, y),
                ..Site::default()
            });
            field.visit(i, x, y);
            assert_eq!(field.region.area, rank[i] as u64);
            if rank[i] as usize == END {
                break "done";
            }
            unit = (1u64 << 32) / field.region.area;
        }
        if clock.steps == 1 << 29 {
            break "cap";
        }
        let s = &mut sites[rank[i] as usize];
        clock.steps += 1;
        clock.scaled += unit;
        if s.count < 3 && (1..25).contains(&field.depth(i)) {
            s.writes[s.count] = clock;
            s.count += 1;
        }
        ant.step(&mut s.phase, &mut h);
        let (dx, dy) = DIRS[h as usize];
        x += dx as i64;
        y += dy as i64;
    };
    assert_eq!(field.decreases, 0);
    crossings(&mut sites, &rank, SIDE);
    for s in &sites[1..] {
        for (&threshold, &a) in [1, 25, 33].iter().zip(&s.entry) {
            assert_eq!(a != NEVER, field.depth(s.index) >= threshold);
        }
    }
    let mut out = BufWriter::new(fs::File::create(path.with_extension("bin")).unwrap());
    emit(&mut out, &sites);
    out.flush().unwrap();
    let tmp = path.with_extension("tmp");
    fs::write(
        &tmp,
        format!(
            "{word},{seed},{status},{},{}",
            clock.steps, field.region.area
        ),
    )
    .unwrap();
    fs::rename(tmp, done).unwrap();
}
fn main() {
    let mut args = std::env::args().skip(1);
    let root = args.next().unwrap();
    let stage = args.next().unwrap();
    let seeds = match stage.as_str() {
        "timecheck" => 202612250201..=202612250202,
        "exposure" => 202612251101..=202612251116,
        _ => panic!("expected timecheck or exposure"),
    };
    let dir = Path::new(&root).join("scratch").join(stage);
    fs::create_dir_all(&dir).unwrap();
    let jobs: Vec<_> = ["RLLLRRLRRRLR", "RLRLLLLLLRLR"]
        .into_iter()
        .flat_map(|r| seeds.clone().map(move |s| (r, s)))
        .collect();
    jobs.par_iter().for_each(|&(r, s)| sample(&dir, r, s));
}

#[cfg(test)]
mod tests {
    use super::*;
    use proptest::prelude::*;

    proptest! {
        #![proptest_config(ProptestConfig::with_cases(12))]
        #[test]
        fn crossings_match_online_depth(seed in any::<u64>()) {
            // Fill a square in irregular order. The last few holes induce
            // many simultaneous crossings, including through both thresholds.
            let side=80;
            let mut indices:Vec<_>=(3..77).flat_map(|y|(3..77).map(move |x|y*side+x)).collect();
            let mut state=seed;
            for j in (1..indices.len()).rev() {
                state=state.wrapping_mul(6364136223846793005).wrapping_add(1);
                indices.swap(j,(state>>32) as usize%(j+1));
            }
            let mut f=DepthField::new(side);
            let mut sites=vec![Site::default()];
            let mut ranks=vec![0;side*side];
            let mut oracle=vec![[NEVER;3];side*side];
            for (j,&i) in indices.iter().enumerate() {
                ranks[i]=(j+1) as u32;
                sites.push(Site{index:i,..Site::default()});
                f.visit(i,(i%side) as i64-40,(i/side) as i64-40);
                for &p in &indices[..=j] {
                    for (k,d) in [1,25,33].into_iter().enumerate() {
                        if f.depth(p)>=d && oracle[p][k]==NEVER {oracle[p][k]=ranks[i];}
                    }
                }
            }
            crossings(&mut sites,&ranks,side);
            for s in &sites[1..] {prop_assert_eq!(s.entry,oracle[s.index]);}
        }
    }
}
