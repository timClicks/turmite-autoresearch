//! experiments/active/2026-12-highway-exact-footprint: oracle replay of a finite board with `reference::Ant`.
//! usage: highway_exact_footprint_trace RULE BOARD X Y H STEPS TRACE_OUT [DUMP_TIMES P DUMPDIR]
//!   BOARD: text file, one `x y c` line per non-zero cell (repo frame, y down); `-` = blank board.
//!   (X, Y, H): ant pose (heading 0 = N, 1 = E, 2 = S, 3 = W).
//!   TRACE_OUT: one line `t x y h c` per update t in 0..STEPS (pose and read colour BEFORE update t); `-` = no trace.
//!   DUMP_TIMES (comma separated, increasing, <= STEPS): at each, write DUMPDIR/dump_T.txt in the format of
//!   examples/highway_decider_dump.rs (the `ref` line is a separate `reference::Ant` loaded from the dump and stepped P).
//! The oracle is `reference::Ant` itself; this program only loads, steps and prints.
use std::io::{BufRead, Write};
use turmite::Rule;
use turmite::reference::Ant;

fn mix(x: i64, y: i64, c: u8) -> u64 {
    let mut z = (x as u64).wrapping_mul(0x9E37_79B9_7F4A_7C15)
        ^ (y as u64).wrapping_mul(0xC2B2_AE3D_27D4_EB4F)
        ^ (c as u64).wrapping_mul(0x1656_67B1_9E37_79F9);
    z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
    z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
    z ^ (z >> 31)
}

fn hash(a: &Ant) -> u64 {
    a.cells.iter().fold(0u64, |s, (&(x, y), &c)| s.wrapping_add(mix(x as i64, y as i64, c)))
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let rule: Rule = a[1].parse().unwrap();
    let mut ant = Ant::new(rule.clone());
    if a[2] != "-" {
        let f = std::io::BufReader::new(std::fs::File::open(&a[2]).unwrap());
        for ln in f.lines() {
            let ln = ln.unwrap();
            let v: Vec<i64> = ln.split_whitespace().map(|s| s.parse().unwrap()).collect();
            if v.len() == 3 && v[2] != 0 {
                ant.cells.insert((v[0] as i32, v[1] as i32), v[2] as u8);
            }
        }
    }
    ant.pos = (a[3].parse().unwrap(), a[4].parse().unwrap());
    ant.heading = a[5].parse().unwrap();
    let steps: u64 = a[6].parse().unwrap();
    let mut trace = if a[7] != "-" { Some(std::io::BufWriter::new(std::fs::File::create(&a[7]).unwrap())) } else { None };
    let (times, p, dir): (Vec<u64>, u64, Option<std::path::PathBuf>) = if a.len() > 10 {
        (a[8].split(',').map(|v| v.parse().unwrap()).collect(), a[9].parse().unwrap(), Some(a[10].clone().into()))
    } else {
        (vec![], 0, None)
    };
    if let Some(d) = &dir {
        std::fs::create_dir_all(d).unwrap();
    }
    println!("initial nonzero {} hash {:016x}", ant.cells.len(), hash(&ant));
    let mut ti = 0;
    for t in 0..=steps {
        while ti < times.len() && times[ti] == t {
            let d = dir.as_ref().unwrap();
            let mut r = ant.clone();
            r.run(p);
            let mut list: Vec<(i32, i32, u8)> = ant.cells.iter().map(|(&(x, y), &c)| (x, y, c)).collect();
            list.sort();
            let mut f = std::io::BufWriter::new(std::fs::File::create(d.join(format!("dump_{t}.txt"))).unwrap());
            writeln!(f, "{rule} {t} {p}").unwrap();
            writeln!(f, "ant {} {} {}", ant.pos.0, ant.pos.1, ant.heading).unwrap();
            writeln!(f, "ref {} {} {} {:016x} {}", r.pos.0, r.pos.1, r.heading, hash(&r), r.cells.len()).unwrap();
            writeln!(f, "cells {:016x} {}", hash(&ant), list.len()).unwrap();
            for (x, y, c) in list {
                writeln!(f, "{x} {y} {c}").unwrap();
            }
            ti += 1;
        }
        if t == steps {
            break;
        }
        if let Some(w) = trace.as_mut() {
            writeln!(w, "{} {} {} {} {}", t, ant.pos.0, ant.pos.1, ant.heading, ant.colour_at(ant.pos)).unwrap();
        }
        ant.step();
    }
    println!("final pos {} {} heading {} nonzero {} hash {:016x}", ant.pos.0, ant.pos.1, ant.heading, ant.cells.len(), hash(&ant));
}
