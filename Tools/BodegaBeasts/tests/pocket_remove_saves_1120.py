src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio,os,shutil
ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out=[]; q=g('TTest'); SG=src+'../SaveGames/'
ls=lambda: [n for n in ('WildsparkPocket','WildsparkPocket2','WildsparkPocket3') if os.path.exists(SG+n+'.sav')]
st=lambda: (g('SlotStep'),g('Cursor'),g('Confirming'),g('Arm'),g('Msg'))
async def tap(x,y):
    q.resize(0); q.append((x+.5*(g('TW')-384))*g('TS')); q.append((y+.5*(g('TH')-216))*g('TS')); await S(.09); q.resize(0); await S(.16)
async def P(*k):
    for x in k: await b.press(x); await S(.08)
for _ in range(25):
    if g('Mode')==0: break
    if g('Mode')==11: await b.press('E',.02)
    await S(.4)
base=SG+'WildsparkPocket.sav'
for n in '23': shutil.copyfile(base,SG+'WildsparkPocket%s.sav'%n)
out.append(('title',g('Mode'),g('SaveN'),ls(),g('Cursor'))); await b.shot('rs_0')
await P('S','S'); out.append(('row',g('Cursor'))); await P('E'); await S(.3); out.append(('open',st())); await b.shot('rs_1')
await P('E'); out.append(('ask',st())); await b.shot('rs_2')
await P('E'); out.append(('keep',st(),ls())); await P('E','X'); out.append(('x',st(),ls())); await P('E','D','S'); out.append(('toggled twice',st())); await P('X')
await P('X'); out.append(('back',st())); await P('E')
# remove slot 2 with keys
await P('S','E','D'); out.append(('armed',st())); await b.shot('rs_3'); await P('E'); await S(.2); out.append(('gone 2',st(),ls(),list(g('SlotU')))); await b.shot('rs_4')
# an empty slot
while g('Cursor')!=1: await P('S')
await P('E'); out.append(('empty',st(),ls()))
# remove the game that is open (slot 1) with taps: double taps must not delete
await tap(250,123); await tap(250,123); out.append(('tap ask',st())); await tap(240,128); out.append(('tap arm',st(),ls())); await tap(160,128); out.append(('tap keep side',st(),ls())); await tap(240,128); await tap(240,128); await S(.2); out.append(('gone 1',st(),ls(),g('SaveN')))
await P('X'); await P('W','W'); 
while g('Cursor')!=0: await P('W')
g('Coins'); await P('E'); await S(.8); out.append(('continue opens 3',g('Mode'),g('SaveN'),g('SlotStep'),len(g('PHP')),ls())); await b.shot('rs_5')
str(out)
