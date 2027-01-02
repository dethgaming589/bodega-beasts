src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[]; bad=[]
def ck(n,c,x=None):
    out.append((n,bool(c)))
    if not c: bad.append((n,str(x)))
call=lambda f,*a: p.call_method(f,tuple(a)); until=ns['until']
ns['team'](b,g,p,[0,7],[30,30]); ns['fill'](g,'PNick',['','']); ns['fill'](g,'MvMem',[0]*257)
async def fight(shot=None):
    p.go(0,31,36,1); await S(1.0); await ns['ready'](b,g,p); call('StartBattle',230,60,0); await until(lambda:g('Phase')==1,12); await S(.2)
async def moves():
    await until(lambda:g('Phase')==1 and g('Mode')==2,14); await b.choose(0); await S(.1); return g('Phase'),g('Cursor')
await fight(); r=await moves(); ck('first time starts at 0',r==(2,0),r)
await b.press('S'); await b.press('D'); ck('on 4',g('Cursor')==4,g('Cursor')); await b.press('E'); await S(.3)
r=await moves(); ck('remembers 4',r==(2,4),(r,list(g('MvMem'))[0])); await b.shot('mv_0')
await b.press('R'); await S(.1); ck('switched off',g('MvOff')==1,g('MvOff')); await b.shot('mv_1'); await b.press('X'); r=await moves(); ck('off starts at 0',r==(2,0),r)
await b.press('R'); await b.press('X'); r=await moves(); ck('on again',r==(2,4) and g('MvOff')==0,r)
call('TapPic',80.0,52.0); await S(.15); ck('tap switches it',g('MvOff')==1,g('MvOff')); call('TapPic',80.0,52.0); await S(.15); ck('tap back',g('MvOff')==0,g('MvOff'))
await b.press('X'); g('PLevel')[0]=5; r=await moves(); ck('unknown slot falls back',r==(2,0),r); g('PLevel')[0]=30; await b.press('X')
call('SaveGame'); g('MvMem')[0]=0; call('LoadGame'); ck('saved',list(g('MvMem'))[0]==4 and len(g('MvMem'))==257,len(g('MvMem')))
'BAD '+str(bad)+' OK %d/%d'%(sum(c for _,c in out),len(out))
