from pathlib import Path
import json, hashlib
root = Path(__file__).resolve().parents[1]
def read(p): return json.loads((root / p).read_text(encoding='utf-8'))
files = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts]
for p in files:
    if p.suffix in ('.json', '.jsonld'): read(p.relative_to(root))
graph = read('entity-graph.jsonld')
assert graph['@context'] == 'https://schema.org'
nodes = graph['@graph']
ids = {n['@id'] for n in nodes}
assert len(ids) == len(nodes), 'Duplicate graph IDs'
def walk(v):
    if isinstance(v, dict):
        if set(v) == {'@id'} and v['@id'].startswith('https://www.debrecenbiztosito.hu/'):
            assert v['@id'] in ids, 'Unresolved graph reference: ' + v['@id']
        for x in v.values(): walk(x)
    elif isinstance(v, list):
        for x in v: walk(x)
walk(graph)
records = [json.loads(line) for line in (root/'knowledge-base.jsonl').read_text(encoding='utf8').splitlines() if line.strip()]
assert len(records) == len({r['id'] for r in records})
for r in records: assert r['language'] == 'en' and r['text'] and r['source_urls']
assert len(read('faq.json')['items']) == 49
assert len(read('services.json')['services']) == 8
assert len(read('data/pages.json')['pages']) == 17
for item in read('manifest.json')['files']:
    file = root/item['path']
    assert file.is_file(), item['path']
    assert hashlib.sha256(file.read_bytes()).hexdigest() == item['sha256'], item['path']
    assert file.stat().st_size == item['bytes']
print(f'Validated {len(nodes)} distinct graph nodes, {len(records)} JSONL records, 49 FAQ items, 8 service categories, 17 content records and manifest hashes.')
