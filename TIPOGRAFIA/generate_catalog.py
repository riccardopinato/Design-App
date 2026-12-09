"""Regenerate embedded catalog data and filter options from canonical JSON."""
import json,re,html
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'CATALOGO.json').read_text(encoding='utf-8'))['records']
f=p/'index.html'
s=f.read_text(encoding='utf-8')
payload=json.dumps(rows,ensure_ascii=False).replace('<','\\u003c')
s,n=re.subn(r'const data=.*?;const q=',lambda _: 'const data='+payload+';const q=',s,count=1,flags=re.S)
assert n==1
for key,field in [('cat','category'),('lic','license')]:
    options=''.join('<option>'+html.escape(v)+'</option>' for v in sorted({x[field] for x in rows}))
    pattern=r'(<select id="'+key+r'"><option value="">Tutte</option>).*?(</select>)'
    s,n=re.subn(pattern,lambda m:m[1]+options+m[2],s,count=1,flags=re.S)
    assert n==1
f.write_text(s,encoding='utf-8')
