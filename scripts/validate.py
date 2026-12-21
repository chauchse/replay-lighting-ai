import json,sys,re,unicodedata
from datetime import datetime
from pathlib import Path
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
SCHEMA=json.loads((ROOT/'schemas/scene.schema.json').read_text())
RESERVED=set(' __proto__ prototype constructor toString valueOf hasOwnProperty isPrototypeOf propertyIsEnumerable toLocaleString __defineGetter__ __defineSetter__ __lookupGetter__ __lookupSetter__'.split())
def require(ok,msg):
    if not ok: raise ValueError(msg)
def validate(d):
    Draft202012Validator(SCHEMA).validate(d)
    s=d['scene']; require(s['version']==2,'version 2 requise')
    require(s['base']['trigger']=='periodic','fond periodic requis')
    require(s['unit']!='hits' or type(s['interval']) is int,'interval entier requis')
    require(not s['id'].startswith(('factory-','rescue-')),'ID réservé')
    for key in [s['id'],*d['groups'],*d['palettes']]: require(key not in RESERVED,'ID réservé')
    for date in (s['created'],s['modified']):
        require(re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)',date),'date ISO requise')
        datetime.fromisoformat(date.replace('Z','+00:00'))
    require(all(t.strip() for t in s['tags']),'tag vide')
    groups=set(); palettes=set()
    for e in [s['base'],*s['effects']]:
        groups.update(e['targets']); palettes.update([e['palette']] if e['palette'] else [])
        require(e['high']>=e['low'] and e['maximum']>=e['minimum'],'seuils inversés')
        require(e['attack']+e['release']<=e['duration'],'enveloppe invalide')
        require(len(e['zone'])<=80,'zone trop longue')
    require(groups==set(d['groups']) and palettes==set(d['palettes']),'ressources incohérentes')
    def walk(v):
        if isinstance(v,str): require(not any(unicodedata.category(c).startswith('C') or unicodedata.category(c) in ('Zl','Zp') for c in v),'caractère interdit')
        elif isinstance(v,dict):
            for k,x in v.items(): walk(k); walk(x)
        elif isinstance(v,list):
            for x in v: walk(x)
    walk(d)
def load(path):
    raw=Path(path).read_bytes(); require(len(raw)<=200000,'fichier trop grand')
    def pairs(items):
        d={}
        for k,v in items: require(k not in d,'clé dupliquée'); d[k]=v
        return d
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
if __name__=='__main__':
    for f in sys.argv[1:]: validate(load(f)); print(f,'OK')
