//! `LeakWalker` (leak-titration, gate T0) against an independent sparse reference written from the
//! README semantics, and the registered identities: base R = `HybridWalker` with ev = 0; ef = 0 =
//! `FreshTurnAnt` with the base turn (for every seed); ef = 1 with base L = base R = F1.
use proptest::prelude::*;
use std::collections::{HashMap, HashSet};
use turmite::probe::probe_walker;
use turmite::walkers::{FreshTurnAnt, HybridWalker, LeakWalker, Walker, splitmix_next};
use turmite::{DIRS, Rule};

struct RefLeak {
    rule: Rule,
    base: u8,
    ef: f64,
    colours: HashMap<(i32, i32), usize>,
    departed: HashSet<(i32, i32)>,
    pos: (i32, i32),
    heading: u8,
    rng: u64,
}

impl RefLeak {
    fn new(rule: Rule, base: u8, ef: f64, seed: u64) -> RefLeak {
        RefLeak { rule, base, ef, colours: HashMap::new(), departed: HashSet::new(), pos: (0, 0), heading: 0, rng: seed }
    }

    fn step(&mut self) {
        let r = splitmix_next(&mut self.rng);
        // leak iff the low 32 bits, as a fraction of 2^32, fall below floor(ef 2^32) / 2^32
        let low = (r & 0xFFFF_FFFF) as f64;
        let leak = low < (self.ef * 4294967296.0).floor();
        let right = (r >> 32) as f64 / 4294967296.0 < 0.5;
        let c = *self.colours.get(&self.pos).unwrap_or(&0);
        let turn = if self.departed.contains(&self.pos) {
            self.rule.0[c].delta()
        } else if leak {
            if right { 1 } else { 3 }
        } else {
            self.base
        };
        self.heading = (self.heading + turn) % 4;
        self.colours.insert(self.pos, (c + 1) % self.rule.len());
        self.departed.insert(self.pos);
        let (dx, dy) = DIRS[self.heading as usize];
        self.pos = (self.pos.0 + dx, self.pos.1 + dy);
    }
}

fn rule_strategy() -> impl Strategy<Value = Rule> {
    (2usize..=12).prop_flat_map(|n| (0u32..(1 << n)).prop_map(move |b| Rule::from_bits(b, n)))
}

fn ef_strategy() -> impl Strategy<Value = f64> {
    prop_oneof![Just(0.0), Just(0.05), Just(0.1), Just(0.35), Just(0.5), Just(0.95), Just(1.0), 0.0f64..=1.0]
}

/// Step two walkers on their own sparse boards; panic-free comparison of headings.
fn same_headings<A: Walker, B: Walker>(mut a: A, mut b: B, steps: usize) -> Result<(), TestCaseError> {
    let mut ca: HashMap<(i32, i32), u8> = HashMap::new();
    let mut cb: HashMap<(i32, i32), u8> = HashMap::new();
    let (mut pa, mut ha, mut pb, mut hb) = ((0i32, 0i32), 0u8, (0i32, 0i32), 0u8);
    for _ in 0..steps {
        a.step(ca.entry(pa).or_insert(0), &mut ha);
        b.step(cb.entry(pb).or_insert(0), &mut hb);
        prop_assert_eq!(ha, hb);
        let (dx, dy) = DIRS[ha as usize];
        pa = (pa.0 + dx, pa.1 + dy);
        pb = (pb.0 + dx, pb.1 + dy);
    }
    Ok(())
}

proptest! {
    #![proptest_config(ProptestConfig { cases: 96, rng_seed: proptest::test_runner::RngSeed::Fixed(20261028), ..ProptestConfig::default() })]

    #[test]
    fn matches_sparse_reference(rule in rule_strategy(), base in prop_oneof![Just(1u8), Just(3u8)], ef in ef_strategy(), seed in any::<u64>()) {
        let mut w = LeakWalker::new(&rule, base, ef, seed);
        let mut r = RefLeak::new(rule, base, ef, seed);
        let mut cells: HashMap<(i32, i32), u8> = HashMap::new();
        let (mut pos, mut h) = ((0i32, 0i32), 0u8);
        for _ in 0..20_000 {
            w.step(cells.entry(pos).or_insert(0), &mut h);
            r.step();
            prop_assert_eq!(h, r.heading);
            let (dx, dy) = DIRS[h as usize];
            pos = (pos.0 + dx, pos.1 + dy);
            prop_assert_eq!(pos, r.pos);
        }
    }

    #[test]
    fn base_r_is_hybrid_fresh_noise(rule in rule_strategy(), ef in ef_strategy(), seed in any::<u64>()) {
        // HybridWalker keeps rule[0] on unleaked fresh cells, so the identity needs rule[0] = R
        // (every canonical rule, and all six titration rules).
        prop_assume!(rule.0[0].delta() == 1);
        same_headings(LeakWalker::new(&rule, 1, ef, seed), HybridWalker::new(&rule, seed, 0.0, ef), 20_000)?;
    }

    #[test]
    fn no_leak_is_fresh_turn_ant(rule in rule_strategy(), base in prop_oneof![Just(1u8), Just(3u8)], seed in any::<u64>()) {
        same_headings(LeakWalker::new(&rule, base, 0.0, seed), FreshTurnAnt::new(&rule, base), 20_000)?;
    }

    #[test]
    fn full_leak_forgets_the_base(rule in rule_strategy(), seed in any::<u64>()) {
        same_headings(LeakWalker::new(&rule, 3, 1.0, seed), LeakWalker::new(&rule, 1, 1.0, seed), 20_000)?;
        same_headings(LeakWalker::new(&rule, 3, 1.0, seed), HybridWalker::new(&rule, seed, 0.0, 1.0), 20_000)?;
    }
}

#[test]
fn probe_rows_match_the_identities() {
    for (rule, seed) in [("RL", 1u64), ("RRLLLRLRRRLL", 2026102601), ("RRRLLLLR", 2026102602)] {
        let rule: Rule = rule.parse().unwrap();
        for ef in [0.0, 0.1, 0.45, 1.0] {
            let a = probe_walker(LeakWalker::new(&rule, 1, ef, seed), 1024, 8, 18);
            let b = probe_walker(HybridWalker::new(&rule, seed, 0.0, ef), 1024, 8, 18);
            assert_eq!(a.windows, b.windows, "{rule} ef {ef}");
            assert_eq!(a.escaped, b.escaped);
        }
        let a = probe_walker(LeakWalker::new(&rule, 3, 0.0, seed), 1024, 8, 18);
        let b = probe_walker(FreshTurnAnt::new(&rule, 3), 1024, 8, 18);
        assert_eq!(a.windows, b.windows, "{rule} base L ef 0");
    }
}

/// Non-vacuity: at 0 < ef < 1 base L differs from base R, and the leak changes the trajectory.
#[test]
fn intermediate_leaks_differ() {
    let rule: Rule = "RRLLLRLRRRLL".parse().unwrap();
    let r = probe_walker(LeakWalker::new(&rule, 1, 0.3, 2026102601), 1024, 8, 18);
    let l = probe_walker(LeakWalker::new(&rule, 3, 0.3, 2026102601), 1024, 8, 18);
    let r0 = probe_walker(LeakWalker::new(&rule, 1, 0.0, 2026102601), 1024, 8, 18);
    assert_ne!(r.windows, l.windows);
    assert_ne!(r.windows, r0.windows);
}
