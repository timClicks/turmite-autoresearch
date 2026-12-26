#!/usr/bin/env python3
"""Deterministic, equivalence-class-fresh rule selection for 2026-12-fixed-exit-transfer.

Selects 6 fresh n=12 compact cube-root rules from
experiments/archive/2026-10-kappa-rule-space/results/rules_census.csv
(using census column `alpha`, not `alpha_w` or `alpha_rg`).

Excludes full cyclic-rotation and L/R-mirror equivalence classes of all prior
rules from 2026-12-fixed-exit, 2026-12-return-transfer,
2026-11-late-highway-1e8-board-check, and RLLRLRLLRLRR, and asserts zero
equivalence-class collisions within the selected 6-rule panel.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import polars as pl

EXP_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = EXP_DIR.parent.parent.parent
CENSUS_CSV = REPO_ROOT / 'experiments/archive/2026-10-kappa-rule-space/results/rules_census.csv'
def resolve_exp_file(study: str, rel: str) -> Path:
    for bucket in ('active', 'archive', 'proposed'):
        cand = REPO_ROOT / 'experiments' / bucket / study / rel
        if cand.exists():
            return cand
    raise FileNotFoundError(f'Could not find {study}/{rel} under experiments/{{active,archive,proposed}}/')


PRIOR_FIXED_EXIT = resolve_exp_file('2026-12-fixed-exit', 'rules.txt')
PRIOR_RETURN_TRANSFER = resolve_exp_file('2026-12-return-transfer', 'rules.txt')
PRIOR_LATE_HIGHWAY_CSV = resolve_exp_file('2026-11-late-highway-1e8-board-check', 'results/census_rows.csv')
PRIOR_EXTRA = ('RLLRLRLLRLRR',)
RULES_TXT = EXP_DIR / 'rules.txt'


def mirror_word(word: str) -> str:
    return word.translate(str.maketrans('LR', 'RL'))


def equiv_class(word: str) -> frozenset[str]:
    m = mirror_word(word)
    n = len(word)
    return frozenset(
        [word[i:] + word[:i] for i in range(n)]
        + [m[i:] + m[:i] for i in range(n)]
    )


def canonical_equiv(word: str) -> str:
    return min(equiv_class(word))


def count_runs(word: str) -> int:
    return 1 + sum(1 for a, b in zip(word, word[1:]) if a != b)


def read_rules_txt(path: Path) -> list[str]:
    out: list[str] = []
    for raw in path.read_text(encoding='utf-8').splitlines():
        line = raw.strip()
        if line and not line.startswith('#'):
            out.append(line)
    return out


def load_prior_rules() -> tuple[set[str], set[str]]:
    lh = pl.read_csv(PRIOR_LATE_HIGHWAY_CSV)['rule'].to_list()
    exact = set(
        read_rules_txt(PRIOR_FIXED_EXIT)
        + read_rules_txt(PRIOR_RETURN_TRANSFER)
        + lh
        + list(PRIOR_EXTRA)
    )
    classes = {canonical_equiv(w) for w in exact}
    return exact, classes


def select_panel() -> tuple[list[dict], dict[str, int]]:
    prior_exact, prior_classes = load_prior_rules()
    df = pl.read_csv(CENSUS_CSV)
    df = df.with_columns(
        pl.col('rule').str.len_chars().alias('len'),
        pl.col('rule').map_elements(count_runs, return_dtype=pl.Int64).alias('runs'),
        pl.col('rule').str.slice(2, 1).alias('rule2'),
        pl.col('rule').str.count_matches('R').alias('nR_calc'),
        pl.col('rule').map_elements(canonical_equiv, return_dtype=pl.Utf8).alias('canon'),
    )
    base = df.filter(
        (pl.col('len') == 12)
        & (pl.col('cls') == 'blob')
        & (~pl.col('bursty'))
        & (pl.col('alpha') >= 0.30)
        & (pl.col('alpha') <= 0.36)
        & (pl.col('fill') >= 0.85)
        & (pl.col('kappa') >= 0.40)
        & (pl.col('kappa') <= 2.00)
        & (pl.col('runs') >= 4)
    )
    exact_fresh = base.filter(~pl.col('rule').is_in(sorted(prior_exact)))
    class_fresh = base.filter(~pl.col('canon').is_in(sorted(prior_classes)))

    strata = {
        'A1': class_fresh.filter((pl.col('rule2') == 'L') & (pl.col('nR_calc') >= 7)).sort('rule'),
        'A2': class_fresh.filter((pl.col('rule2') == 'R') & (pl.col('nR_calc') <= 5)).sort('rule'),
        'B1': class_fresh.filter((pl.col('rule2') == 'L') & (pl.col('nR_calc') <= 4)).sort('rule'),
        'B2': class_fresh.filter((pl.col('rule2') == 'R') & (pl.col('nR_calc') >= 7)).sort('rule'),
    }

    picked: list[dict] = []
    used_classes: set[str] = set()
    used_prefixes_global: set[str] = set()
    used_prefixes_by_group: dict[str, set[str]] = {'A': set(), 'B': set()}

    def pick(stratum: str, group: str, count: int) -> None:
        rows = strata[stratum].to_dicts()
        chosen = 0
        # Prefer a globally distinct 4-prefix when one exists in the stratum;
        # fall back to within-group distinct 4-prefix only if the stratum has no
        # globally distinct candidate (needed for B2, which has 1 class-fresh rule).
        for require_global_prefix in (True, False):
            for row in rows:
                if chosen == count:
                    return
                canon = row['canon']
                pref = row['rule'][:4]
                if canon in used_classes:
                    continue
                if pref in used_prefixes_by_group[group]:
                    continue
                if require_global_prefix and pref in used_prefixes_global:
                    continue
                used_classes.add(canon)
                used_prefixes_global.add(pref)
                used_prefixes_by_group[group].add(pref)
                row['stratum'] = stratum
                row['group'] = group
                picked.append(row)
                chosen += 1
        if chosen != count:
            raise RuntimeError(f'Could not pick {count} rules for stratum {stratum} (got {chosen})')

    pick('A1', 'A', 2)
    pick('A2', 'A', 2)
    pick('B1', 'B', 1)
    pick('B2', 'B', 1)

    # Hard checks (never stripped by python -O): zero rotation/mirror collisions with prior rules or within panel
    panel_canons = [r['canon'] for r in picked]
    if len(panel_canons) != 6:
        raise RuntimeError(f'Expected 6 rules, got {len(panel_canons)}')
    if len(set(panel_canons)) != 6:
        raise RuntimeError('Equivalence-class collision within selected panel')
    if set(panel_canons) & prior_classes:
        raise RuntimeError('Equivalence-class collision with prior rules')
    if len({r['rule'][:4] for r in picked if r['group'] == 'A'}) != 4:
        raise RuntimeError('Group A 4-prefixes not distinct')
    if len({r['rule'][:4] for r in picked if r['group'] == 'B'}) != 2:
        raise RuntimeError('Group B 4-prefixes not distinct')

    stats = {
        'prior_exact': len(prior_exact),
        'prior_classes': len(prior_classes),
        'base_filtered': base.height,
        'exact_fresh': exact_fresh.height,
        'class_fresh': class_fresh.height,
        'A1_eligible': strata['A1'].height,
        'A2_eligible': strata['A2'].height,
        'B1_eligible': strata['B1'].height,
        'B2_eligible': strata['B2'].height,
    }
    return picked, stats


def format_rules_txt(picked: list[dict]) -> str:
    return '\n'.join(r['rule'] for r in picked) + '\n'


def format_markdown_table(picked: list[dict]) -> str:
    lines = [
        '| Rule | Stratum | 4-prefix | `rule[2]` | $n_R$ | $\\Delta_2$ | Polarity $s_2$ | Runs | Census `fill` | Census $\\alpha$ | Census $\\kappa$ |',
        '|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|',
    ]
    for r in picked:
        label = f"{r['stratum']} ({'transfer' if r['group'] == 'A' else 'comparator'})"
        d2 = (1.0 if r['rule2'] == 'R' else 0.0) - r['nR_calc'] / 12.0
        s2 = '+1' if r['rule2'] == 'L' else '-1'
        lines.append(
            f"| `{r['rule']}` | {label} | `{r['rule'][:4]}` | `{r['rule2']}` | {r['nR_calc']} | {d2:+.3f} | {s2} | {r['runs']} | {r['fill']:.4f} | {r['alpha']:.4f} | {r['kappa']:.4f} |"
        )
    return '\n'.join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Write rules.txt')
    parser.add_argument('--check', action='store_true', help='Verify rules.txt matches deterministic selection')
    parser.add_argument('--table', action='store_true', help='Print Markdown summary table')
    args = parser.parse_args()

    picked, stats = select_panel()
    expected = format_rules_txt(picked)

    if args.write:
        RULES_TXT.write_text(expected, encoding='utf-8')
        print(f'Wrote {RULES_TXT.relative_to(REPO_ROOT)}')

    if args.check:
        actual = RULES_TXT.read_text(encoding='utf-8')
        if actual != expected:
            print('ERROR: rules.txt does not match deterministic selection!', file=sys.stderr)
            print('Expected:\n' + expected, file=sys.stderr)
            print('Actual:\n' + actual, file=sys.stderr)
            return 1
        print('OK: rules.txt matches deterministic selection with 0 rotation/mirror collisions.')
        print('Stats:', stats)

    if args.table or (not args.write and not args.check):
        print(format_markdown_table(picked))
        print('Stats:', stats)

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
