//! Independent departure counts for the two selected long paths.
use turmite::{
    DIRS, Rule,
    walkers::{PatchedAnt, Walker},
};

fn run(spec: &str, side: usize, k: u32, target: u32, check: bool) {
    let (r, s) = spec.split_once('@').unwrap();
    let rule: Rule = r.parse().unwrap();
    let w = PatchedAnt::new(&rule, s.parse().unwrap(), 2);
    let mut oracle = turmite::reference::Ant::new(rule.clone());
    for y in -2..=2 {
        for x in -2..=2 {
            oracle
                .cells
                .insert((x, y), w.initial_cell(x as i64, y as i64));
        }
    }
    let mut counts = vec![0u32; side * side];
    let mut idx = side / 2 * (side + 1);
    let (mut x, mut y, mut h) = (0i32, 0i32, 0u8);
    let mut area = 1u64;
    let mut prior = area;
    let mut block = 0;
    let mut exact = 0i64;
    let mut arrivals = std::collections::HashSet::new();
    if check {
        arrivals.insert((0, 0));
    }
    for t in 1..=1u32 << k {
        let n = counts[idx];
        // Starting colours offset the turn index but are not departures.
        let colour = ((n + w.initial_cell(x as i64, y as i64) as u32) % rule.len() as u32) as usize;
        h = (h + rule.0[colour].delta()) % 4;
        exact += i64::from(n + 1 == target) - i64::from(n == target);
        counts[idx] += 1;
        let (dx, dy) = DIRS[h as usize];
        x += dx;
        y += dy;
        assert!(x.abs().max(y.abs()) < side as i32 / 2 - 2);
        idx = (idx as isize + dx as isize + dy as isize * side as isize) as usize;
        area += u64::from(counts[idx] == 0);
        if check {
            oracle.step();
            arrivals.insert((x, y));
            assert_eq!(
                (oracle.pos, oracle.heading, arrivals.len() as u64),
                ((x, y), h, area)
            );
        }
        if t % (1 << 20) == 0 {
            if t > 1 << 25 && block == 0 && 10 * (area - prior) > 1 << 20 {
                block = t - (1 << 20);
            }
            prior = area;
        }
        if t.is_power_of_two() && t >= 1 << 24 {
            println!("{spec},{},{area},{target},{exact},{block}", t.ilog2());
        }
    }
    assert_eq!(
        counts.iter().filter(|&&n| n == target).count() as i64,
        exact
    );
    assert_eq!(counts.iter().map(|&v| v as u64).sum::<u64>(), 1u64 << k);
}
fn main() {
    println!("spec,k,area,target,exact,first_block_start");
    run("RLLLRLLLLL@2026121814", 32768, 30, 2, false);
    run("RLLRLLLLLL@2026121811", 16384, 30, 6, false);
}
#[cfg(test)]
mod tests {
    use super::*;
    use proptest::prelude::*;
    proptest! {
    #[test]
        fn against_sparse_reference(seed in any::<u64>(), rule in "[LR]{2,10}", target in 1u32..10) {
            run(&format!("{rule}@{seed}"), 520, 8, target, true)
        }
    }
}
