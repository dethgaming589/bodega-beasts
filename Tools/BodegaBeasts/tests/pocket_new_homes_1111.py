src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio,time
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[g('Coins')]; import json; R=json.load(open(src+'pocket/rooms.json')); out.append(sorted({q[3] for q in R['spots']}))
N=D["Names"].index
# every painted home and office: picture, then the door
EST=json.load(open(src+'pocket/estates.json')); res=[]; H=g('Homes'); old=list(H)
for a,x,y,k,t in EST:
    if not LO<=a<HI: continue
    await ns['ready'](b,g,p); p.go(a,x+2,y+1,3); await S(.8); await ns['ready'](b,g,p); await b.shot('es_%d_%s'%(a,k))
    i=3+[q for q in range(10) if T['EsA'][q]==a][0]
    if k=='own': H=g('Homes'); H[i]=0; await b.press('E'); await S(.3); sale=(g('Mode'),list(g('QText'))[:1] or g('Line')); await ns['ready'](b,g,p); H=g('Homes'); H[i]=1; await b.press('W',.05); await S(.1); await b.press('E'); await S(1)
    else: sale=''; await b.press('W',.2); await S(.9); 
    if g('Mode')==2 or (k!='own' and g('Area')==a): await b.press('E'); await S(.4)
    ins=(g('Area'),g('PX'),g('PY'),g('Mode')); line=str(list(g('QText'))[:1] or g('Line'))[:60] if g('Area')==a else ''
    await ns['ready'](b,g,p); await b.press('S',.3); await S(1.1); await ns['ready'](b,g,p)
    res.append((a,k,str(sale)[:70],ins,line,(g('Area'),g('PX'),g('PY')),(x+2,y)))
H=g('Homes'); [H.__setitem__(j,v) for j,v in enumerate(old)]
out=res; str(out)
