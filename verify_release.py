"""Verify sealed evidence, independent oracles and a new empty-directory run."""
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parent
for manifest in ['SCIENTIFIC_SEAL.json','WEBSITE_RELEASE.json']:
    for name, digest in json.loads((root/manifest).read_text()).items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest, (manifest,name)
for command in [['python3','check_results.py'],['python3','check_trace_snapshot.py'],['python3','build_site_data.py','--check'],['node','check_browser_math.mjs']]:
    subprocess.run(command,cwd=root,check=True)
original_source = json.loads((root/'SOURCE_EXECUTION.json').read_text())
for name,digest in original_source['executed_source'].items():
    assert hashlib.sha256((root/'execution-source'/name).read_bytes()).hexdigest() == digest
with tempfile.TemporaryDirectory(prefix='cut-witness-fresh-') as d:
    target = Path(d)
    for name in ['energy.py','study.py']:
        shutil.copyfile(root/name,target/name)
    subprocess.run(['python3',str(target/'study.py')],check=True,capture_output=True)
    for name in ['manifest.json','summary.json','tables.json.gz','factors.json.gz']:
        first = (root/'results'/name).read_bytes()
        fresh = (target/'results'/name).read_bytes()
        if name.endswith('.gz'):
            first,fresh = gzip.decompress(first),gzip.decompress(fresh)
        assert first == fresh, name
runtime = {str(p.relative_to(root)) for p in (root/'site').rglob('*') if p.is_file()}
assert runtime == set(json.loads((root/'WEBSITE_RELEASE.json').read_text()))
print('PASS: scientific seals, archived original code, independent checks, fresh four-body reproduction and exact runtime set.')
