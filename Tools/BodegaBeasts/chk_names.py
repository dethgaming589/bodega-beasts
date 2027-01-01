# finds function locals that share a name with a Blueprint variable, which the editor refuses
import re,json
m=json.load(open('pocket/meta.json')); names=set()
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items(): names.add(str(k)); walk(v)
    elif isinstance(o,(list,tuple)):
        for v in o: walk(v)
    elif isinstance(o,str) and len(o)<40: names.add(o)
walk(m); names|=set(json.load(open('pocket/tables.json')))
low={n.lower() for n in names}; bad=0
for f in('BP_PocketPawn','BP_PocketHUD'):
    s=open(f+'.dsl').read(); low2=low|{x.lower() for x in re.findall(r'self\.(\w+)`',s)}
    for fn in re.split(r'\n(?=\((?:fn|event) )',s):
        h=re.match(r'\((?:fn|event) `([^`]+)`',fn)
        if not h: continue
        for blk in re.findall(r'\((?:locals|params)((?: *\n? *\(\w+ :type [^()]*\))+)',fn):
            for n in re.findall(r'\((\w+) :type',blk):
                if n.lower() in low2: print(f,h[1],n); bad+=1
print('clashes',bad,'of',len(names))
# variables and tables whose names differ only by capital letters are the same thing to Unreal
import json as _j,collections as _c
_n=set(_j.load(open('pocket/meta.json'))['BP_PocketPawn']['vars'])|set(_j.load(open('pocket/tables.json')))|set(_j.load(open('pocket/dex.json')))
_d=_c.defaultdict(set); [_d[x.lower()].add(x) for x in _n]; print('SAME NAME',[v for v in _d.values() if len(v)>1])
