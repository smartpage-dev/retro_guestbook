"""Regression for GitHub's old stray root QrTicket.java duplicate-class failure."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

R = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='retro-sourcepath-regression-') as d:
    target = Path(d)
    relevant = [
        'tools/test_native_core.py',
        'tests/java/TicketCoreTest.java',
        'tests/java/TicketUnicodeRasterTest.java',
    ]
    relevant.extend(str(p.relative_to(R)) for p in (R / 'android/app/src/main/java/studio/luce/retrobooth/printing').glob('*.java'))
    for name in relevant:
        dest = target / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(R / name, dest)
    # Exactly the wrong path seen in GitHub Actions. Older javac invocation
    # implicitly read it from '.' and collided with the correct package path.
    shutil.copyfile(R / 'android/app/src/main/java/studio/luce/retrobooth/printing/QrTicket.java', target / 'QrTicket.java')
    result = subprocess.run([sys.executable, str(target / 'tools/test_native_core.py')], cwd=target, text=True, capture_output=True)
    if result.returncode:
        print(result.stdout)
        print(result.stderr, file=sys.stderr)
        raise SystemExit('FAIL: stray root-level QrTicket.java affected the native-core JVM test.')
    assert 'TOTAL 85 PASSED' in result.stdout
    assert 'TOTAL 9 UNICODE TICKET TESTS PASSED' in result.stdout
print('PASS: Java core isolation; stray root QrTicket.java cannot shadow official Android source.')
