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

import re
s=(p/'index.html').read_text(encoding='utf-8')
m=re.search(r'const data=(.*?);const q=',s,re.S)
assert m and json.loads(m.group(1))==r, 'HTML catalog out of sync'
assert all(x.get('license_evidence',{}).get('blob_sha') for x in r if x['license']=='OFL-1.1')
print('HTML synchronization and OFL evidence OK')
