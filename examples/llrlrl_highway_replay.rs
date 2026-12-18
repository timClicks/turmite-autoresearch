//! Verify the archived exit tree by growing ordered lists of nonzero cells.
//! Each list is replayed from time zero, with all omitted cells initially zero.
use std::collections::BTreeSet;
use turmite::reference::Ant;

type Seed = Vec<((i32, i32), u8)>;

fn replay(seed: &Seed) -> (u64, Vec<(i32, i32)>) {
    let mut ant = Ant::new("LLRLRL".parse().unwrap());
    ant.cells.extend(seed.iter().copied());
    let mut pending = seed.iter().peekable();
    let mut seen = BTreeSet::new();
    let mut extensions = Vec::new();
    while ant.pos.1 <= 0 {
        assert!(ant.steps < 7922, "counterexample {seed:?}");
        // Even a cell whose colour wraps to zero is no longer fresh.
        if (pending.peek().is_some() || seed.len() < 5) && seen.insert(ant.pos) {
            if seed.iter().any(|&(p, _)| p == ant.pos) {
                assert_eq!(pending.next().unwrap().0, ant.pos);
            } else if pending.peek().is_none() {
                extensions.push(ant.pos);
            }
        }
        ant.step();
    }
    assert!(pending.next().is_none());
    (ant.steps, extensions)
}

fn main() {
    let mut stack = vec![Seed::new()];
    let mut rows = [(0_u64, 0_u64); 6];
    while let Some(seed) = stack.pop() {
        let (exit, fresh) = replay(&seed);
        let row = &mut rows[seed.len()];
        row.0 += 1;
        row.1 = row.1.max(exit);
        for p in fresh {
            for c in 1..=5 {
                let mut child = seed.clone();
                child.push((p, c));
                stack.push(child);
            }
        }
    }
    let mut table =
        String::from("coloured cells encountered | effective exits | maximum updates to exit\n");
    for (k, (count, longest)) in rows.iter().enumerate() {
        table.push_str(&format!("{k} | {count} | {longest}\n"));
    }
    print!("{table}");
    assert_eq!(
        table.trim_end(),
        include_str!(
            "../experiments/archive/2026-12-05-llrlrl-highway/results/enumerate_half_plane.txt"
        )
        .replace("\r\n", "\n")
        .trim_end()
    );
}

#[test]
fn extremal_exit() {
    let seed = vec![
        ((-1, 0), 4),
        ((-1, -2), 2),
        ((-3, -2), 2),
        ((0, -5), 4),
        ((-1, -7), 1),
    ];
    assert_eq!(replay(&seed), (7922, vec![]));
}
