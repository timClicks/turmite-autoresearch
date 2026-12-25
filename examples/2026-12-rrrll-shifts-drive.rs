//! Check the boundary-driven construction in experiments/active/2026-12-rrrll-shifts/DRIVE.md.
//! Only the external pose is controlled. All reads and writes belong to reference::Ant.
use std::collections::BTreeMap;
use turmite::reference::Ant;

const N: u8 = 0;
const E: u8 = 1;
const S: u8 = 2;
const W: u8 = 3;

// East and north on the face graph point NE and NW in physical east/south coordinates.
fn site(x: i32, y: i32, port: u8) -> (i32, i32) {
    (
        x - y + i32::from(port == E || port == S),
        -x - y + i32::from(port == S || port == W),
    )
}

struct Drive {
    ant: Ant,
    first_left: u8,
    n: i32,
    outside: u64,
    visits: BTreeMap<(i32, i32), u64>,
}

impl Drive {
    fn inside(&self, x: i32, y: i32) -> bool {
        (0..self.n).contains(&x) && (0..self.n).contains(&y)
    }

    fn current(&self) -> (i32, i32) {
        let (dx, dy) = site(0, 0, self.ant.heading);
        let a = self.ant.pos.0 - dx;
        let b = self.ant.pos.1 - dy;
        assert_eq!((a - b) % 2, 0);
        ((a - b) / 2, (-a - b) / 2)
    }

    fn read(&mut self, x: i32, y: i32, port: u8, colour: u8) {
        let (u, v) = self.current();
        if self.inside(x, y) {
            *self.visits.entry((x, y)).or_default() += 1;
        } else {
            assert!(!self.inside(u, v));
            self.ant.pos = site(x, y, port);
            self.ant.heading = port;
            self.outside += 1;
        }
        assert_eq!((self.ant.pos, self.ant.heading), (site(x, y, port), port));
        assert_eq!(self.ant.colour_at(self.ant.pos), colour);
        self.ant.step();
        let (a, b) = [(0, 1), (1, 0), (0, -1), (-1, 0)][port as usize];
        let next = if colour == self.first_left || colour == self.first_left + 1 {
            (x + a, y + b, (port + 3) % 4)
        } else {
            (x, y, (port + 1) % 4)
        };
        assert_eq!(
            (self.current(), self.ant.heading),
            ((next.0, next.1), next.2)
        );
    }

    fn bounce(&mut self, x: i32, y: i32) {
        self.read(x, y, N, 2);
        self.read(x, y + 1, W, u8::from(x > 0));
        self.read(x, y + 1, N, 0);
        self.read(x, y + 1, E, 0);
        self.read(x, y + 1, S, 3);
    }
}

fn check(n: i32) {
    let mut ant = Ant::new("RRLLR".parse().unwrap());
    ant.pos = site(0, -1, N);
    let mut d = Drive {
        ant,
        first_left: 2,
        n,
        outside: 0,
        visits: BTreeMap::new(),
    };
    for x in 0..n {
        d.read(x, -1, N, 0);
        d.read(x, -1, N, 1);
        d.bounce(x, -1);
    }
    for y in 0..n - 1 {
        d.read(-1, y, E, 1);
        d.read(n, y, W, 1);
        for colour in [2, 3] {
            d.read(-1, y, E, colour);
            for x in 0..n {
                if colour == 2 {
                    d.read(x, y, N, 1);
                } else {
                    d.bounce(x, y);
                }
                d.read(x, y, E, colour);
            }
        }
    }
    assert_eq!(d.current(), if n == 1 { (0, -1) } else { (n, n - 2) });
    assert_eq!(d.outside, (7 * n - 4) as u64);
    for y in 0..n {
        for x in 0..n {
            assert_eq!(d.visits[&(x, y)], if y == n - 1 { 4 } else { 8 });
            assert_eq!(d.ant.colour_at(site(x, y, S)), 4);
            assert_eq!(
                d.ant.colour_at(site(x, y, N)),
                if y == n - 1 { 1 } else { 4 }
            );
            for port in [E, W] {
                let rim = (x == 0 && port == W) || (x == n - 1 && port == E);
                let expected = if y == n - 1 {
                    if rim { 1 } else { 2 }
                } else {
                    4
                };
                assert_eq!(d.ant.colour_at(site(x, y, port)), expected);
            }
        }
    }
    assert_eq!(d.ant.steps, (8 * n * n + 3 * n - 4) as u64);
}

fn reverse_rows(n: i32) {
    let mut ant = Ant::new("LLRRR".parse().unwrap());
    ant.pos = site(-1, n - 1, E);
    ant.heading = E;
    let mut d = Drive {
        ant,
        first_left: 0,
        n,
        outside: 0,
        visits: BTreeMap::new(),
    };
    for y in (0..n).rev() {
        for colour in [0, 1] {
            d.read(-1, y, E, colour);
            for x in 0..n {
                if colour == 0 {
                    d.read(x, y, N, 0);
                    if y + 1 < n {
                        d.read(x, y + 1, W, 2 + u8::from(x > 0));
                        d.read(x, y + 1, N, 3);
                        d.read(x, y + 1, E, 2);
                    }
                    d.read(x, y + 1, S, 1);
                } else {
                    d.read(x, y, N, 2);
                }
                d.read(x, y, E, colour);
            }
        }
    }
    assert_eq!(d.current(), (n, 0));
    assert_eq!(d.outside, (3 * n) as u64);
    for y in 0..n {
        for x in 0..n {
            assert_eq!(d.visits[&(x, y)], if y == 0 { 4 } else { 8 });
        }
    }
    assert_eq!(d.ant.steps, (8 * n * n - n) as u64);
}

fn main() {
    for n in 1..=32 {
        check(n);
        reverse_rows(n);
    }
}

#[test]
fn driven_boxes() {
    main();
}
