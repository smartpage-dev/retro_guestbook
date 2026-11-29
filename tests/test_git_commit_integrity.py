#!/usr/bin/env python3
"""Regress full release commitment, not just working tree/index staging.

No network: clones no repository. Builds a disposable Git commit from this
release's canonical allowlist and verifies that missing-commit manifest files
cannot be mistaken for success. Requires Node 22 and local Git.
"""
from __future__ import annotations
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = list(json.loads((ROOT / 'RELEASE_SOURCE_SHA256.json').read_text())['files'])
NAMES += ['RELEASE_SOURCE_SHA256.json', 'MANIFEST_SHA256.json']


def run(*args, cwd: Path, expected=0) -> subprocess.CompletedProcess[str]:
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if (p.returncode == 0) != (expected == 0):
        raise AssertionError(f'Unexpected exit {p.returncode}, expected {expected}: {args}\n{p.stdout}\n{p.stderr}')
    return p


def check(directory: Path, *, success: bool, error: str='') -> None:
    p=run('node', str(directory/'tools/check-release-integrity.mjs'), '--require-head', cwd=directory, expected=0 if success else 1)
    output=p.stdout+p.stderr
    if success and 'all committed to HEAD' not in output:
        raise AssertionError('Missing PASS: HEAD confirmation\n'+output)
    if error and error not in output:
        raise AssertionError('Expected missing-HEAD filename not identified\n'+output)


def main() -> int:
    with tempfile.TemporaryDirectory(prefix='retrobooth-commit-guard-') as t:
        dest=Path(t)
        for name in NAMES:
            target=dest/name
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(ROOT/name,target)
        run('git','init','-b','main',cwd=dest)
        run('git','config','user.name','RetroBooth CI Test',cwd=dest)
        run('git','config','user.email','ci-test@example.invalid',cwd=dest)
        run('git','add','-A',cwd=dest)
        run('git','commit','-qm','full canonical source',cwd=dest)
        check(dest,success=True)
        print('PASS: complete release commit accepted')

        run('git','rm','--cached','-q','RELEASE_SOURCE_SHA256.json',cwd=dest)
        run('git','commit','-qm','incorrect partial commit missing release ledger',cwd=dest)
        check(dest,success=False,error='MISSING FROM LATEST GIT COMMIT (HEAD): RELEASE_SOURCE_SHA256.json')
        print('PASS: missing release manifest in committed HEAD rejected')

        run('git','add','-f','RELEASE_SOURCE_SHA256.json',cwd=dest)
        check(dest,success=False,error='MISSING FROM LATEST GIT COMMIT (HEAD): RELEASE_SOURCE_SHA256.json')
        print('PASS: staging without committing is rejected')

        run('git','commit','-qm','restore release ledger',cwd=dest)
        check(dest,success=True)
        print('PASS: complete follow-up commit accepted')

        run('git','rm','--cached','-q','MANIFEST_SHA256.json',cwd=dest)
        run('git','commit','-qm','incorrect partial commit missing package manifest',cwd=dest)
        check(dest,success=False,error='MISSING FROM LATEST GIT COMMIT (HEAD): MANIFEST_SHA256.json')
        print('PASS: missing package manifest in committed HEAD rejected')

    print('PASS: Git commit manifest guard regression (5 scenarios)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
