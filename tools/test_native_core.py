"""Compile and execute only explicitly listed platform-independent ticket classes.

The sourcepath is deliberately empty: javac's default ('.') would discover a
stray root-level QrTicket.java left behind by an old GitHub repository import,
then report a confusing duplicate-class error. Android/printing sources are
compiled explicitly, not discovered from the repository root.
"""
from pathlib import Path
import subprocess
import tempfile

R = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='retro-java-') as tmp:
    work = Path(tmp)
    empty_sourcepath = work / 'empty-sourcepath'
    empty_sourcepath.mkdir()
    classes = work / 'classes'
    classes.mkdir()
    sources = sorted((R / 'android/app/src/main/java/studio/luce/retrobooth/printing').glob('*.java'))
    sources += [R / 'tests/java/TicketCoreTest.java', R / 'tests/java/TicketUnicodeRasterTest.java']
    if len(sources) != 6 or not all(p.is_file() for p in sources):
        raise SystemExit('Missing/extra Android ticket core source; restore the complete release ZIP.')
    subprocess.run([
        'javac', '--release', '17',
        '-sourcepath', str(empty_sourcepath),
        '-d', str(classes), *map(str, sources)
    ], check=True, cwd=R)
    subprocess.run(['java', '-cp', str(classes), 'TicketCoreTest'], check=True, cwd=R)
    subprocess.run(['java', '-cp', str(classes), 'TicketUnicodeRasterTest'], check=True, cwd=R)
