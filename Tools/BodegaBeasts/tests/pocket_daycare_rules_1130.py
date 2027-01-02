src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[]; bad=[]
def ck(n,c,x=None):
    out.append((n,bool(c)))
    if not c: bad.append((n,str(x)))
call=lambda f,*a: p.call_method(f,tuple(a))
def put(pre,l,hp=50):
    for a in ('Species','Level','XP','HP','Nick'):
        q=g(pre+a)
        while len(q): q.pop()
    for sp,lv in l: g(pre+'Species').append(sp); g(pre+'Level').append(lv); g(pre+'XP').append(0); g(pre+'HP').append(hp); g(pre+'Nick').append('')
for a,w in (([7,5],6),([5,8],0),([256,230],231),([244,256],list(g('CmbA'))[0]+1),([256,256],257),([0,251],1),([4,255],5)):
    put('N',[(x,10) for x in a]); call('EggCheck'); ck('pair %s'%a,g('EggP')==w,(g('EggP'),w))
g('Dex')[256]=1; put('N',[]); put('P',[(0,20)]); p.go(26,24,18,3); await S(1.2); await ns['ready'](b,g,p); await b.press('E'); await S(.2)
ck('screen',g('Mode')==21,g('Mode')); await b.press('D'); await b.press('E'); await S(.05); ck('last friend stays',len(g('PSpecies'))==1 and 'rested' in g('Msg'),g('Msg'))
await b.press('X'); await S(.1); put('P',[(0,20),(256,8)]+[(5+i,10) for i in range(8)]); put('N',[(8,10)]); await b.press('E'); await S(.2); await b.press('E'); await S(.05); ck('full team',len(g('PSpecies'))==10 and len(g('NSpecies'))==1,g('Msg')); await b.shot('dc_10')
# taps: a friend in the list, twice
call('TapPic',250.0,30.0+12.4*3); await S(.1); c=g('Cursor'); call('TapPic',250.0,30.0+12.4*3); await S(.15); ck('tap a friend',c==6 and len(g('NSpecies'))==2,(c,list(g('NSpecies')),g('Msg')))
call('TapPic',80.0,40.0); await S(.1); call('TapPic',80.0,40.0); await S(.15); ck('tap a nest',len(g('NSpecies'))==1,(g('Cursor'),list(g('NSpecies')),g('Msg')))
await b.press('X'); await S(.1)
# a walk outside: full team, the hatchling goes to the meadow
ns2=len(g('SSpecies')); put('P',[(0,20)]+[(5+i,10) for i in range(9)]); put('N',[(256,9),(5,9)])
for _ in range(300):
    call('NestStep')
    if g('EggS')>0: break
ck('egg',g('EggS')==6,g('EggS')); await b.press('E'); await b.press('E'); await S(.1)
await b.press('E'); await S(.2); await b.press('S'); await b.press('S'); await b.press('E'); await S(.1); await b.press('X'); await S(.1)
for _ in range(300):
    if g('EggC')==0: break
    call('NestStep')
await S(4); await b.shot('dc_11'); ck('to the meadow',len(g('SSpecies'))==ns2+1 and len(g('PSpecies'))==10,(ns2,len(g('SSpecies')))); await b.press('E'); await S(.3)
p.go(1,14,12,3); await S(1.2); await ns['ready'](b,g,p); await b.shot('dc_12')
'BAD '+str(bad)+' OK %d/%d'%(sum(c for _,c in out),len(out))
