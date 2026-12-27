//! Third-arrival forecasts using the field *before* the L in an LR pair.
use rayon::prelude::*;
use std::{fmt::Write, fs, path::Path};
use turmite::{
    DIRS, Rule, Turn,
    walkers::{PatchedAnt, Walker},
};

const WORDS: [&str; 2] = ["RLLLRRLRRRLR", "RLRLLLLLLRLR"];
const BANDS: [(usize, usize); 2] = [(49152, 98304), (110592, 221184)];
const LONG: u32 = 1 << 23;
const NEVER: u32 = u32::MAX;

#[derive(Default)]
struct Site {
    phase: u8,
    birth: u32,
    writes: u8,
    open: usize,
}

#[derive(Debug, PartialEq, Eq)]
struct Event {
    band: usize,
    area: usize,
    end: u32,
    age: u32,
    inside: bool,
    right: bool,
    field: [u8; 25],
    lag: u32,
}

struct Run {
    events: Vec<Event>,
    status: &'static str,
    time: u32,
    area: usize,
}

fn sample(word: &str, seed: u64, side: usize, bands: [(usize, usize); 2], cap: u32) -> Run {
    let rule: Rule = word.parse().unwrap();
    let mut ant = PatchedAnt::new(&rule, seed, 2);
    let mut rank = vec![0u32; side * side];
    let mut sites = vec![Site::default()];
    let mut events: Vec<Event> = vec![];
    let mut due = [None; 2];
    let (mut x, mut y, mut h) = (0i64, 0i64, 0u8);
    let (mut time, mut stop, mut previous_right) = (0u32, NEVER, false);
    let half = side as i64 / 2;
    let index = |x: i64, y: i64| (y + half) as usize * side + (x + half) as usize;
    let status = loop {
        if x.abs().max(y.abs()) >= half - 2 {
            break "edge";
        }
        let i = index(x, y);
        if rank[i] == 0 {
            rank[i] = sites.len() as u32;
            sites.push(Site {
                phase: ant.initial_cell(x, y),
                birth: time,
                ..Site::default()
            });
            if rank[i] as usize == bands[1].1 {
                stop = time + LONG;
            }
        }
        let k = rank[i] as usize;
        if sites[k].open != 0 {
            let event = &mut events[sites[k].open - 1];
            event.lag = time - event.end;
            sites[k].open = 0;
        }
        // A departure at t finishes at t+1. At t+2 one further turn
        // has been read and the two LR sites are both still untouched
        // by the suffix. The latter is left of the incoming heading.
        let slot = time as usize % 2;
        if let Some((target, band, area, inside)) = due[slot].take() {
            let (dx, dy) = DIRS[h as usize];
            let read = |forward: i64, right: i64| {
                let u = x + forward * dx as i64 - right * dy as i64;
                let v = y + forward * dy as i64 + right * dx as i64;
                let j = rank[index(u, v)] as usize;
                if j == 0 {
                    ant.initial_cell(u, v)
                } else {
                    16 + sites[j].phase
                }
            };
            if rule.0[sites[k].phase as usize] == Turn::L
                && rule.0[(read(0, -1) % 16) as usize] == Turn::R
            {
                let field = std::array::from_fn(|j| read(2 - (j / 5) as i64, (j % 5) as i64 - 2));
                let target: usize = target;
                events.push(Event {
                    band,
                    area,
                    inside,
                    end: time - 1,
                    age: time - 2 - sites[target].birth,
                    right: previous_right,
                    field,
                    lag: NEVER,
                });
                sites[target].open = events.len();
            }
        }
        if time == stop {
            break "done";
        }
        if time == cap {
            break "cap";
        }
        let area = sites.len() - 1;
        let site = &mut sites[k];
        site.writes = site.writes.saturating_add(1);
        if site.writes == 2 {
            if let Some(band) = bands.iter().position(|&(a, b)| (a..b).contains(&area)) {
                let inside = [i - 1, i + 1, i - side, i + side]
                    .iter()
                    .all(|&j| rank[j] != 0);
                due[slot] = Some((k, band, area, inside));
            }
        }
        let before = h;
        ant.step(&mut site.phase, &mut h);
        previous_right = h == (before + 1) % 4;
        let (dx, dy) = DIRS[h as usize];
        x += dx as i64;
        y += dy as i64;
        time += 1;
    };
    Run {
        events,
        status,
        time,
        area: sites.len() - 1,
    }
}

fn emit(dir: &Path, word: &str, seed: u64) {
    let path = dir.join(format!("{word}_{seed}"));
    let done = path.with_extension("done");
    if done.exists() {
        return;
    }
    let run = sample(word, seed, 4096, BANDS, 1 << 29);
    let mut meta = String::from("rule,seed,status,steps,final_area,band,first,n,w64,w16,w20,w23\n");
    let mut raw = String::from("band,first,area,end,age,inside,lag");
    for j in 0..25 {
        write!(raw, ",p{j}").unwrap();
    }
    raw.push('\n');
    for band in 0..2 {
        let mut totals = [[0u32; 5]; 2];
        let stride = if word == WORDS[0] { 1 } else { 32 };
        for (j, e) in run.events.iter().filter(|e| e.band == band).enumerate() {
            if run.status == "done" {
                assert!(run.time >= e.end + LONG);
            }
            let first = usize::from(e.right);
            totals[first][0] += 1;
            for (q, h) in [64, 1 << 16, 1 << 20, LONG].iter().enumerate() {
                totals[first][q + 1] += u32::from(e.lag > *h);
            }
            if j % stride != 0 {
                continue;
            }
            write!(
                raw,
                "{band},{first},{},{},{},{},{}",
                e.area,
                e.end,
                e.age,
                u8::from(e.inside),
                e.lag.min(LONG + 1)
            )
            .unwrap();
            for v in e.field {
                write!(raw, ",{v}").unwrap();
            }
            raw.push('\n');
        }
        for (first, row) in totals.iter().enumerate() {
            write!(
                meta,
                "{word},{seed},{},{},{},{band},{first}",
                run.status, run.time, run.area
            )
            .unwrap();
            for n in row {
                write!(meta, ",{n}").unwrap();
            }
            meta.push('\n');
        }
    }
    fs::write(path.with_extension("csv"), raw).unwrap();
    let tmp = path.with_extension("tmp");
    fs::write(&tmp, meta).unwrap();
    fs::rename(tmp, done).unwrap();
}

fn main() {
    let mut args = std::env::args().skip(1);
    let root = args.next().unwrap();
    let stage = args.next().unwrap();
    let dir = Path::new(&root).join("scratch/colours").join(&stage);
    fs::create_dir_all(&dir).unwrap();
    let mut jobs = vec![];
    for word in WORDS {
        let blocks = match stage.as_str() {
            "train" if word == WORDS[0] => vec![2, 3],
            "train" => vec![2],
            "test" => vec![4],
            _ => panic!("expected train or test"),
        };
        for block in blocks {
            for i in 1..=16 {
                jobs.push((word, 202612280000u64 + 100 * block + i));
            }
        }
    }
    jobs.par_iter()
        .for_each(|&(word, seed)| emit(&dir, word, seed));
}
#[cfg(test)]
mod tests {
    use super::*;
    use proptest::prelude::*;
    use std::collections::HashSet;
    use turmite::reference::Ant;

    proptest! {
        #![proptest_config(ProptestConfig::with_cases(32))]
        #[test]
        fn snapshots(seed in any::<u64>(),r in 0..2usize,cap in 800..4000u32){
            let word=WORDS[r];
            let mut a=Ant::new(word.parse().unwrap());
            let patch=PatchedAnt::new(&a.rule,seed,2);
            for x in -2..=2 {for y in -2..=2{
                a.cells.insert((x,y),patch.initial_cell(x as i64,y as i64));
            }}
            let mut path=vec![a.pos];
            let mut turns=vec![];
            for _ in 0..cap+2 {
                let old=a.heading;
                a.step();
                turns.push((a.heading+4-old)%4);
                path.push(a.pos);
            }
            let run=sample(word,seed,256,[(1,30),(35,5000)],cap);
            prop_assert_eq!(run.time,cap);
            let mut expected=vec![];
            let mut visited=HashSet::new();
            for t in 0..cap as usize-1{
                let pos=path[t];
                visited.insert(pos);
                let area=visited.len();
                let band=match area{1..=29=>0,35.. =>1,_=>continue};
                if turns[t+2..t+4]!=[3,1]{continue;}
                let arrivals:Vec<_>=path[..t].iter().enumerate().filter(|&(_,p)|*p==pos).map(|(j,_)|j).collect();
                if arrivals.len()!=1{continue;}
                let inside=DIRS.iter().all(|&(dx,dy)|visited.contains(&(pos.0+dx,pos.1+dy)));
                let centre=path[t+2];
                let forward=(centre.0-path[t+1].0,centre.1-path[t+1].1);
                let mut field=[0;25];
                for (j,v) in field.iter_mut().enumerate(){
                    let mut point=(j as i32%5-2,j as i32/5-2);
                    for _ in 0..DIRS.iter().position(|&d|d==forward).unwrap(){point=(-point.1,point.0);}
                    let p=(centre.0+point.0,centre.1+point.1);
                    let writes=path[..t+2].iter().filter(|&&x|x==p).count();
                    let initial=patch.initial_cell(p.0 as i64,p.1 as i64);
                    *v=((initial as usize+writes)%12) as u8+16*u8::from(writes>0||p==centre);
                }
                let lag=path[t+1..=cap as usize].iter().position(|&x|x==pos).map_or(NEVER,|n|n as u32);
                expected.push(Event{band,area,end:t as u32+1,age:(t-arrivals[0]) as u32,inside,right:turns[t+1]==1,field,lag});
            }
            prop_assert_eq!(run.events,expected);
        }
    }
}
