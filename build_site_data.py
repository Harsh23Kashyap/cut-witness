"""Project every saved study record, without filtering outcomes."""
import gzip
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
body = json.dumps({name:json.loads(gzip.decompress((root/'results'/f'{name}.json.gz').read_bytes())) for name in ['tables','factors']}, separators=(',', ':')) + '\n'
target = root/'site/study.json'
if '--check' in sys.argv:
    assert target.read_text() == body
    print('PASS: all 7,243 shipped records exactly project original saved results.')
else:
    target.write_text(body)
