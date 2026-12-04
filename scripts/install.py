#!/usr/bin/env python3
"""Dry-run installer by default. Never overwrites existing files.
Explicit approval flags required to apply. Uses only Python stdlib.
"""
import argparse, pathlib, shutil, sys

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--target', required=True)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--confirm', default='')
    args = parser.parse_args()
    src = pathlib.Path(__file__).resolve().parent.parent
    dst = pathlib.Path(args.target).expanduser().resolve()
    if not dst.is_dir():
        print('Target must be an EXISTING directory:', dst)
        return 2
    candidates = [p for p in src.rglob('*') if p.is_file() and (
        p.relative_to(src).parts[0] in ('docs','.claude','templates','prompts') or p.name in ('CLAUDE.md','WORKFLOW_INDEX.md'))]
    conflicts = [p.relative_to(src) for p in candidates if (dst/p.relative_to(src)).exists()]
    print('DRY RUN' if not args.apply else 'APPLY MODE', '- target:',dst)
    print('New files:',len(candidates)-len(conflicts),'Conflicts:',len(conflicts))
    for p in sorted(conflicts): print('CONFLICT - skip',p)
    if not args.apply:
        for p in sorted(candidates):
            rel=p.relative_to(src)
            if rel not in conflicts: print('WOULD COPY',rel)
        print('No files changed. Use --apply --confirm I_APPROVE_INSTALL only after review.')
        return 0
    if args.confirm != 'I_APPROVE_INSTALL':
        print('No files changed: explicit confirmation is missing.')
        return 3
    # Strict no-conflict policy avoids partial accidental installation on existing configuration.
    if conflicts:
        print('No files changed: conflicts found. Merge existing configuration manually first.')
        return 4
    for p in candidates:
        dest=dst/p.relative_to(src)
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(p,dest)
    print('Copied',len(candidates),'files; no existing file overwritten.')
    return 0

if __name__=='__main__':sys.exit(main())
