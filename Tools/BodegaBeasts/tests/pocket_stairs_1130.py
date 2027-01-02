src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src, src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[]; bad=[]
def ck(n,c,x=None):
    out.append(n)
    if not c: bad.append((n,str(x)))
pos=lambda:(g('Area'),g('PX'),g('PY'))
async def done():
    for _ in range(12):
        if g('Mode')!=3: break
        await b.press('E'); await S(.1)
async def to(x,y,d):
    p.go(3,x,y,d); await S(1.2); await ns['ready'](b,g,p); await done(); await S(.2)
t=g('Trophies'); old=(t[10],t[11]); t[10]=0; t[11]=0
for r,x0,who,nxt in ((10,32,'Zuri',11),(11,48,'Malik',12)):
    t[r]=0; await to(x0+7,28,3); await b.shot('st_%d_shut'%r)
    for dx in (7,8):
        await to(x0+dx,28,3); await b.press('W',.15); await S(.4)
        ck('%s shut walk %d'%(who,dx),pos()==(3,x0+dx,28) and g('Mode')==3,(pos(),g('Mode'),g('Msg'))); await b.shot('st_%d_msg'%r); await done()
        await to(x0+dx,28,3); await b.press('E'); await S(.3); ck('%s shut E %d'%(who,dx),pos()==(3,x0+dx,28) and g('Mode')==3,(pos(),g('Mode'))); await done()
    for x in (6,9): await to(x0+x,28,3); await b.press('W',.15); await S(.4); ck('post %d'%x,pos()==(3,x0+x,28) and g('Mode')==1,pos())
    await to(x0+12,28,3); await b.press('W',.15); await S(.5); ck('old corner is floor',pos()[2]<=27 and g('Area')==3,pos())
    t[r]=1; await to(x0+7,28,3); await b.shot('st_%d_open'%r); await b.press('W',.15); await S(1.5)
    ck('%s open climbs'%who,pos()==(3,nxt%4*16+7,nxt//4*12+10) or pos()[1:]==(nxt%4*16+7,nxt//4*12+9),pos()); await b.shot('st_%d_up'%r)
    await to(x0+8,28,3); await b.press('E'); await S(1.5); ck('%s open E'%who,pos()[1]//16==nxt%4 and pos()[2]//12==nxt//4,pos())
t[10],t[11]=old
f"BAD {bad} OK {len(out)-len(bad)}/{len(out)}"
