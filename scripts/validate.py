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
content = read('content/index.json')['documents']
assert len(content) == 21 and len({d['canonical_url'] for d in content}) == 21
assert len({d['path'] for d in content}) == 21
for d in content:
    md = (root/d['path']).read_text(encoding='utf-8')
    assert md.startswith('# ') and d['canonical_url'] in md and d['language']=='en'
    assert d['source_language']=='hu' and d['word_count']>30
faq_md = (root/'content/faq.md').read_text(encoding='utf-8')
import re
assert [int(n) for n in re.findall(r'^### (\d+)\.', faq_md, re.M)] == list(range(1,50))
manifest = read('manifest.json')
assert manifest['counts']['english_markdown_documents'] == len(content)
assert {item['path'] for item in manifest['files']} == {str(p.relative_to(root)) for p in files if p != root/'manifest.json'}
for item in manifest['files']:
    file = root/item['path']
    assert file.is_file(), item['path']
    assert hashlib.sha256(file.read_bytes()).hexdigest() == item['sha256'], item['path']
    assert file.stat().st_size == item['bytes']
print(f'Validated {len(nodes)} distinct graph nodes, {len(records)} JSONL records, 49 FAQ items, 8 service categories, 17 structured content records, 21 Markdown documents and manifest hashes.')
