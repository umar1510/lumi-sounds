"""Run python verify.py before committing an updated catalog."""
from pathlib import Path
import hashlib, json, re, zipfile

root = Path(__file__).parent / 'v1'
catalog = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
assert type(catalog['version']) == int and catalog['version'] >= 1
seen, categories = set(), set()
next_id = 12
for pack in catalog['packs']:
    name = pack['file']
    assert re.fullmatch(r'[a-z0-9_-]+\.zip', name) and name not in seen
    seen.add(name)
    assert pack['category'].strip() and pack['category'] not in categories
    categories.add(pack['category'])
    assert pack['firstId'] == next_id
    tracks = pack['tracks']
    assert 1 <= len(tracks) <= 100 and all(0 < len(t.strip()) <= 80 for t in tracks)
    data = (root / name).read_bytes()
    assert len(data) == pack['size'] <= 16777216
    assert hashlib.sha256(data).hexdigest() == pack['sha256']
    with zipfile.ZipFile(root / name) as archive:
        assert archive.namelist() == [f'{i}.ogg' for i in range(next_id, next_id+len(tracks))]
        for entry in archive.infolist():
            assert 4 < entry.file_size <= 4194304
            assert archive.read(entry).startswith(b'OggS')
    next_id += len(tracks)
assert 12 < next_id <= 2012
assert seen == {f.name for f in root.glob('*.zip')}
print(f"Version {catalog['version']} verified. {len(seen)} packs, {next_id-12} audio files.")
