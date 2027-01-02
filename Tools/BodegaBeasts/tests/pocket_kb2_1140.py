src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); res=[]
def ok(n,c,*x): res.append((n,bool(c))+(x if not c else ()))
p.call_method('FirstKeys')
async def goto(n):
    for _ in range(12):
        if g('Cursor')==n: return
        await b.press('Down'); await S(.05)
K=list(g('KNm')); ix=lambda n: K.index(n)
for a,n in ((0,'I'),(1,'K'),(2,'J'),(3,'L'),(4,'F'),(6,'Caps'),(8,'Space')): p.call_method('BindKey',(a,ix(n)))
x=(g('PX'),g('PY'),g('Dir')); await b.press('W',.3); await S(.4); ok('W is off',(g('PX'),g('PY'),g('Dir'))==x)
for q,d in zip('KJILK',(0,1,3,2,0)):
    a=(g('PX'),g('PY'),g('Dir')); await b.press(q,.3); await S(.5); c=(g('PX'),g('PY'),g('Dir')); ok(q,c[2]==d and g('Mode')==1,a,c,g('Mode'))
h=asyncio.ensure_future(b.press('SpaceBar',.5)); await S(.25); ok('Space runs',g('Run')); await h; await S(.2)
h=asyncio.ensure_future(b.press('LeftShift',.5)); await S(.25); ok('Shift is off',not g('Run')); await h; await S(.2)
h=asyncio.ensure_future(b.press('Left',.4)); await S(.2); ok('arrows still walk',g('Held')==1,g('Held')); await h; await S(.4)
await b.press('CapsLock'); await S(.4); ok('Caps opens menu',g('Mode')==4,g('Mode'))
await goto(8); await b.press('F'); await S(.3); await goto(9); await b.press('F'); await S(.3); ok('usual keys',list(g('KB'))==list(range(9)),list(g('KB'))); await goto(10); await b.press('E'); await S(.2); ok('close',(g('Sub'),g('Cursor'))==(0,8))
await goto(9); u=g('UpM'); await b.press('E'); await S(.1); ok('upscaler row',g('UpM')!=u,u,g('UpM')); ok('still menu',g('Mode')==4)
for _ in range(4): await b.press('E'); await S(.05)
ok('upscaler full circle',g('UpM')==u,u,g('UpM'))
await goto(10); await b.press('E'); await S(.2); ok('close row',g('Mode')==1,g('Mode'))
p.call_method('FirstKeys'); p.call_method('SaveKeys'); str(([r for r in res if not r[1]] or 'ALL GOOD',len(res)))
