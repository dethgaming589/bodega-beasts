src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); res=[]
def ok(n,c,*x): res.append((n,bool(c))+(x if not c else ()))
p.call_method('FirstKeys'); ok('normal keys',list(g('KB'))==list(range(9)),list(g('KB'))); ok('hints',list(g('KeyH'))[9:]==['WASD','A/D','W/S'],list(g('KeyH')))
await b.press('Tab'); await S(.4); ok('menu opens',(g('Mode'),g('Sub'))==(4,0),g('Mode'),g('Sub')); await b.shot('kb_0')
async def goto(n):
    for _ in range(12):
        if g('Cursor')==n: return
        await b.press('Down'); await S(.05)
await goto(8); await b.press('E'); await S(.3); ok('screen opens',g('Sub')==14,g('Sub')); await b.shot('kb_1')
async def bind(row,key):
    await goto(row); await b.press('Enter'); await S(.15); w=g('KWait'); await b.press(key); await S(.2); return w
await goto(4); await b.press('Enter'); await S(.2); ok('waits',g('KWait')==5,g('KWait')); await b.shot('kb_2')
await b.press('F'); await S(.2); names=list(g('KNm')); cur=lambda: [names[i] for i in g('KB')]
ok('pick is F',cur()[4]=='F' and g('KWait')==0 and g('Sub')==14,cur()); await b.press('E'); await S(.2); ok('E does nothing now',g('KWait')==0)
await b.press('F'); await S(.2); ok('F picks',g('KWait')==5,g('KWait')); await b.press('F'); await S(.2); ok('same key again',cur()[4]=='F')
await bind(0,'I'); await bind(1,'K'); await bind(2,'J'); await bind(3,'L'); ok('IJKL',cur()[:4]==['I','K','J','L'] and g('KeyH')[9]=='IJKL',cur(),list(g('KeyH'))[9:])
c=g('Cursor'); await b.press('I'); await S(.1); ok('I moves up',g('Cursor')==c-1,c,g('Cursor')); c=g('Cursor'); await b.press('S'); await S(.1); ok('S does nothing',g('Cursor')==c)
await bind(5,'F'); ok('taken keys swap',cur()[5]=='F' and cur()[4]=='X' and len(set(cur()))==9,cur(),g('Msg')); await b.shot('kb_3')
await bind(5,'X'); ok('swap back',cur()[4:6]==['F','X'],cur())
await bind(8,'SpaceBar'); ok('run is Space',cur()[8]=='Space',cur()); c=g('KWait'); await goto(4); await b.press('SpaceBar'); await S(.2); ok('Space no longer picks',g('KWait')==0,g('KWait'))
await bind(6,'CapsLock'); await bind(7,'LeftControl'); ok('long names',cur()[6:8]==['Caps','Ctrl'],cur()); await b.shot('kb_4')
await goto(4); await b.press('F'); await S(.1); await b.press('ScrollLock'); await S(.2); r=(g('KWait'),g('Msg')); ok('unknown key keeps waiting',g('KWait')==5,r); await S(8.6); ok('gives up by itself',g('KWait')==0 and cur()[4]=='F')
# reading the saved file back gives the same keys
k=list(g('KB')); p.call_method('LoadKeys'); ok('saved',list(g('KB'))==k,list(g('KB')),k)
await b.press('X'); await S(.2); ok('back to menu',(g('Sub'),g('Cursor'))==(0,8),g('Sub'),g('Cursor')); await b.press('X'); await S(.3); ok('walking',g('Mode')==1,g('Mode'))
p.call_method('FirstKeys'); p.call_method('SaveKeys')
str(([r for r in res if not r[1]] or 'ALL GOOD',len(res)))
