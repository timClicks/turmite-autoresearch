"""Compile Fieldnotes working papers and technical notes from committed assets."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SLUGS = ('growth-census', 'boundary-transport', 'ant-rotor-boundaries',
         'board-size-highways', 'llrlrl-blank-start', 'speed-and-memory')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('--font-path', type=Path, default=Path('/usr/share/fonts/truetype/lato'))
    parser.add_argument('--paper', choices=SLUGS, help='Build one issue with its own build.json')
    args = parser.parse_args()
    version = subprocess.check_output(['typst', '--version'], text=True).strip()
    records = {}
    notes = HERE.parent / 'technical-notes'
    folders = [HERE / args.paper] if args.paper else [
        *(HERE / slug for slug in SLUGS), *sorted(p.parent for p in notes.glob('*/main.typ'))]
    for folder in folders:
        slug = folder.name
        is_note = folder.parent == notes
        command = ['typst', 'compile', '--root', str(ROOT)]
        if args.font_path.is_dir():
            command += ['--font-path', str(args.font_path)]
        command += [str(folder/'main.typ'), str(folder/'main.pdf')]
        run = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
        (folder/'compile.log').write_text(run.stdout+run.stderr, encoding='utf-8')
        if run.returncode:
            raise RuntimeError(f'{slug}: compilation failed: {run.stderr}')
        source = (folder/'main.typ').read_text(encoding='utf-8-sig')
        paths = {folder/'main.typ', HERE.parent/'press.typ'}
        if is_note:
            paths.add(notes/'series.typ')
        elif slug == 'speed-and-memory':
            paths.update([HERE/'editorial.typ', folder/'figures.typ'])
        elif (folder/'paper.md').exists():
            paths.update([HERE/'editorial.typ', folder/'paper.md'])
        else:
            paths.update([HERE/'editorial.typ', HERE/'plates.py', HERE/'provenance/synthesis-source.typ.txt'])
        if slug == 'growth-census':
            paths.add(HERE/'cover.py')
        if slug == 'edge-occupation':
            evidence = ROOT/'experiments/archive/2026-10-kappa-uniform-baseline/results'
            paths.update([evidence/'analysis.txt', evidence/'census_spread.txt'])
        if slug == 'boundary-transport':
            paths.add(HERE/'control.typ')
            paths.add(ROOT/'experiments/archive/2026-10-kappa-prefix-family-holdout/README.md')
            paths.add(ROOT/'experiments/archive/2026-10-kappa-prefix-family-holdout/results/holdout.json')
        for value in re.findall(r'(?:json|image|bibliography|csv|read)\("([^"]+)"', source):
            paths.add((folder/value).resolve())
        # The hero path is relative to Typst's project root.
        for value in re.findall(r'hero: "([^"]+)"', source):
            paths.add(ROOT/value.lstrip('/'))
        inputs = {str(p.relative_to(ROOT)): sha(p) for p in sorted(paths)}
        font_hashes = {}
        if args.font_path.is_dir():
            for p in sorted(args.font_path.glob('Lato*.ttf')):
                font_hashes[p.name] = sha(p)
        key = f'technical-notes/{slug}' if is_note else slug
        # Keep the single-issue recipe usable from any clean checkout.
        recipe = [arg.replace(str(ROOT), '.', 1) for arg in command] if args.paper else command
        records[key] = {'command': recipe, 'inputs_sha256': inputs,
                         'lato_fonts_sha256': font_hashes,
                         'pdf_sha256': sha(folder/'main.pdf'),
                         'diagnostics': run.stderr}
        print(f'{key}: compiled', flush=True)
        if is_note or not (folder/'provenance.json').exists():
            continue
        provenance = json.loads((folder/'provenance.json').read_text())
        provenance['draft_sha256'] = sha(folder/'main.typ')
        provenance['additional_qualification'] = ('The transport draft also references the 2026-10-20 family hold-out README and ACTIVE.md; no new result was computed.')
        (folder/'provenance.json').write_text(json.dumps(provenance, indent=2)+'\n')
    manifest = {'typst': version, 'git_commit_at_build': subprocess.check_output(
        ['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip(),
        'note': 'Sources may be uncommitted; content hashes identify actual inputs.', 'papers': records}
    output = HERE / args.paper if args.paper else HERE
    (output/'build.json').write_text(json.dumps(manifest, indent=2)+'\n')

if __name__ == '__main__':
    main()

