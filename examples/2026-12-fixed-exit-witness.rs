//! Identify the exceptional sites independently of the rolling three-turn label.
use std::{collections::HashMap, fmt::Write, fs, path::PathBuf};
use turmite::{
    reference::Ant,
    walkers::{PatchedAnt, Walker},
};
const WORD: &str = "RLLLRRLRRRLR";
const H: u64 = 1 << 23;

fn start(seed: u64) -> Ant {
    let mut ant = Ant::new(WORD.parse().unwrap());
    let patch = PatchedAnt::new(&ant.rule, seed, 2);
    for x in -2..=2 {
        for y in -2..=2 {
            let c = patch.initial_cell(x as i64, y as i64);
            if c != 0 {
                ant.cells.insert((x, y), c);
            }
        }
    }
    ant
}

fn replay(seed: u64, expected: [usize; 2], label: &str, out: &mut String) {
    let mut ant = start(seed);
    let mut trace = Vec::new();
    let mut visits = HashMap::new();
    let mut stop = None;
    loop {
        let t = ant.steps;
        let times = visits.entry(ant.pos).or_insert([u64::MAX; 3]);
        if let Some(slot) = times.iter_mut().find(|s| **s == u64::MAX) {
            *slot = t;
        }
        if stop == Some(t) {
            break;
        }
        if stop.is_none() && visits.len() == 221184 {
            stop = Some(t + H);
        }
        assert!(t < 1 << 29);
        let before = ant.heading;
        ant.step();
        trace.push(if ant.heading == (before + 1) % 4 {
            b'R'
        } else {
            b'L'
        });
    }
    let mut births: Vec<_> = visits.values().map(|v| v[0]).collect();
    births.sort_unstable();
    let mut counts = [0; 2];
    let mut cases = vec![];
    for (&pos, &[birth, second, third]) in &visits {
        if !(births[110591]..births[221183]).contains(&second) {
            continue;
        }
        let end = second + 1;
        let bits = &trace[end as usize..end as usize + 3];
        if &bits[1..] != b"LR" {
            continue;
        }
        counts[usize::from(bits[0] == b'R')] += 1;
        if third > end + H {
            cases.push((pos, birth, end, std::str::from_utf8(bits).unwrap(), third));
        }
    }
    assert_eq!(counts, expected);
    assert_eq!(cases.len(), 1);
    let (pos, birth, end, turns, third) = cases[0];
    assert_eq!(turns, label);
    // Revisit this particular location with an independent geometric test.
    let mut a = start(seed);
    while a.steps < end - 1 {
        a.step();
    }
    assert_eq!(a.pos, pos);
    let vertical = a.heading % 2 == 0;
    a.step();
    let (mut near, mut misses, mut first, mut last) = (0, 0, None, None);
    while a.pos != pos && a.steps < end + (1 << 25) {
        let dx = (a.pos.0 - pos.0).abs();
        let dy = (a.pos.1 - pos.1).abs();
        if dx + dy == 1 && a.steps < end + H {
            near += 1;
            if (dx == 0) == vertical {
                misses += 1;
                let lag = a.steps + 1 - end;
                first.get_or_insert(lag);
                last = Some(lag);
            }
        }
        a.step();
    }
    assert!(a.steps > end + H);
    if third != u64::MAX {
        assert_eq!(a.steps, third);
    }
    let hit = (a.pos == pos).then_some(a.steps);
    let show = |x: Option<u64>| x.map(|v| v.to_string()).unwrap_or_default();
    writeln!(
        out,
        "{WORD},{seed},{},{},{birth},{end},{turns},{},{},{near},{misses},{},{},{},{},{}",
        pos.0,
        pos.1,
        counts[0],
        counts[1],
        show(first),
        show(last),
        show(hit),
        show(hit.map(|t| t - end)),
        a.steps
    )
    .unwrap();
}

fn main() {
    let root = PathBuf::from(std::env::args().nth(1).unwrap());
    let mut out = String::from(
        "rule,seed,x,y,birth,departure,turns,LLR_n,RLR_n,adjacent,misses,first_miss,last_miss,third,lag,stop\n",
    );
    replay(202612280307, [428, 218], "RLR", &mut out);
    replay(202612280314, [923, 366], "LLR", &mut out);
    let f = root.join("results/turn_witness.csv");
    if f.exists() {
        assert_eq!(fs::read_to_string(f).unwrap().replace("\r\n", "\n"), out);
    } else {
        fs::write(f, out).unwrap();
    }
}
