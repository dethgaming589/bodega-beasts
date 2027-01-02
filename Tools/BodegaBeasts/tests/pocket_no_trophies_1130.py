src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[]; bad=[]
def ck(n,c,x=None):
    out.append((n,bool(c)))
    if not c: bad.append((n,str(x)))
for i in range(15): g('Trophies')[i]=0
p.call_method('Refresh'); ck('no trophies',g('Won7')==0,g('Won7'))
for a in ('Homes','Rides'):
    for i in range(len(g(a))): g(a)[i]=0
key,sid,sol=list(T['SKey']),list(T['SId']),T['SolT']; res=[]
# 9 key realty, 30/31 garages: open whichever counters lead to shops 2 and 3
for shop,arr in ((2,'Homes'),(3,'Rides')):
    for i in sorted(set(sid)):
        if i not in (6,7,8,9,30,31,34): continue
        await ns['ready'](b,g,p); p.call_method('Spot',(i,)); await S(.1)
        if g('Mode')==8 and g('Shop')==shop: break
        if g('Mode')==8: await b.press('X')
    ck('shop %d'%shop,g('Mode')==8 and g('Shop')==shop,(g('Mode'),g('Shop')))
    for _ in range(4):
        if g('ShSort')==0: break
        await b.press('R'); await S(.15)
    for k in range(3):
        for _ in range(20):
            if g('Cursor')==k: break
            await b.press('S'); await S(.08)
        coins=g('Coins'); await b.press('E'); await S(.1); res.append((shop,k,coins,g('Coins'),g(arr)[k],g('Msg')[:60]))
        if k==1: await b.shot('buy_%d'%shop)
    await b.shot('buy_%dn'%shop); await b.press('X'); await S(.2)
ck('third home refused for trophies','trophies' in res[2][5],res[2]); ck('car refused for trophies','trophies' in res[5][5],res[5])
ck('first two not refused',all('trophies. You' not in res[i][5] for i in (0,1,3,4)),res)
'BAD '+str(bad)+' OK %d/%d '%(sum(c for _,c in out),len(out))+str(res)
