import json
from pathlib import Path
p=Path(__file__).parent
r=json.loads((p/'CATALOGO.json').read_text())['records']
u=json.loads((p/'UID_REGISTRY.json').read_text())
assert len({x['id'] for x in r})==len(r)
assert len({x['name'].casefold() for x in r})==len(r)
assert u['records']==[{'id':x['id'],'name':x['name']} for x in r]
assert u['next_id']>max(int(x['id'].split('-')[1]) for x in r)
assert all(x['previews'] for x in r)
print('Catalog structure OK')
