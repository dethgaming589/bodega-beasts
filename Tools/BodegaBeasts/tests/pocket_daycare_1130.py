src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[]; bad=[]
def ck(n,c,x=None):
    out.append((n,bool(c))); 
    if not c: bad.append((n,str(x)))
call=lambda f,*a: p.call_method(f,tuple(a))
def team(l):
    for a in ('PSpecies','PLevel','PXP','PHP','PNick'):
        q=g(a)
        while len(q): q.pop()
    for sp,lv in l: g('PSpecies').append(sp); g('PLevel').append(lv); g('PXP').append(0); g('PHP').append(50); g('PNick').append('')
def nest0():
    for a in ('NSpecies','NLevel','NXP','NHP','NNick'):
        q=g(a)
        while len(q): q.pop()
names=list(g('Names')); ck('257 names',len(names)==257 and names[256]=='Mimeo',len(names))
for sp,w in {0:0,4:4,5:5,7:5,223:221,230:230,244:list(g('CmbA'))[0],251:0,255:4,256:256}.items():
    call('Kin',sp); ck('kin %d'%sp,g('KinR')==w,(g('KinR'),w))
nest0(); team([(0,20),(7,18),(5,12)]); g('Dex')[256]=0
p.go(26,24,18,3); await S(1.2); await ns['ready'](b,g,p); await b.shot('dc_0')
ck('place',(g('Area'),g('PX'),g('PY'))==(26,24,18),(g('Area'),g('PX'),g('PY')))
await b.press('E'); await S(.2); ck('bea talks',g('Mode')==3,g('Mode')); await b.shot('dc_1')
for _ in range(14):
    if g('Mode')!=3: break
    await b.press('E'); await S(.05)
ck('mimeo given',list(g('PSpecies'))==[0,7,5,256] and g('Dex')[256]==1,list(g('PSpecies')))
await b.press('E'); await S(.2); ck('screen',g('Mode')==21,g('Mode')); await b.shot('dc_2')
await b.press('D'); await b.press('S'); ck('cursor on 2nd friend',g('Cursor')==4,g('Cursor')); await b.press('E'); await S(.05)
ck('one in nest',list(g('NSpecies'))==[7] and list(g('PSpecies'))==[0,5,256],list(g('NSpecies')))
await b.press('S'); await b.press('E'); await S(.05); ck('two in nest',list(g('NSpecies'))[:1]==[7] and len(g('NSpecies'))==2,(list(g('NSpecies')),g('Cursor'))); ck('egg planned',g('EggP')==6,g('EggP')); await b.press('D'); await b.shot('dc_3')
await b.press('X'); await S(.1); ck('left',g('Mode')==1,g('Mode'))
w=g('EggW'); await b.press('S',.02); await S(.5); await b.press('W',.02); await S(.5); ck('steps count',g('EggW')>=w+1,(w,g('EggW')))
call('SaveGame'); sv=(list(g('NSpecies')),list(g('NLevel')),g('EggW')); nest0(); call('LoadGame'); ck('save keeps nests',(list(g('NSpecies')),list(g('NLevel')),g('EggW'))==sv,(sv,list(g('NSpecies')),g('EggW')))
for _ in range(125):
    if g('EggS')>0: break
    call('NestStep')
ck('egg laid',g('EggS')==6,(g('EggS'),g('EggW'))); ck('phone call',g('Mode')==3,g('Mode')); await S(.8); await b.shot('dc_4'); await b.press('E'); await b.press('E'); await S(.1)
p.go(26,24,18,3); await S(1.2); await ns['ready'](b,g,p); await b.shot('dc_5'); await b.press('E'); await S(.2); await b.press('S'); await b.press('S'); ck('on egg',g('Cursor')==2,g('Cursor')); await b.press('E'); await S(.1)
ck('carried',g('EggC')==6 and g('EggS')==0 and g('EggH')==120,(g('EggC'),g('EggH'))); await b.shot('dc_6')
# back out with both friends by key
await b.press('W'); await b.press('W'); await b.press('E'); await S(.05); await b.press('E'); await S(.05); ck('both home',len(g('NSpecies'))==0 and len(g('PSpecies'))==4,(list(g('NSpecies')),list(g('PSpecies')))); await b.press('X'); await S(.1)
n=len(g('PSpecies')); d=g('Dex')[5]
for _ in range(125):
    if g('EggC')==0: break
    call('NestStep')
ck('hatching',g('Mode')==14,g('Mode')); await S(.5); await b.shot('dc_7'); await S(1.8); await b.shot('dc_8'); await S(1.9); await b.shot('dc_9'); ck('hatched',len(g('PSpecies'))==n+1 and g('PSpecies')[n]==5 and g('PLevel')[n]==5,list(g('PSpecies')))
await b.press('E'); await S(.3); ck('walk again',g('Mode')==1,g('Mode'))
'BAD '+str(bad)+' OK %d/%d'%(sum(c for _,c in out),len(out))
