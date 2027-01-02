# back to the title by saving from the pause menu's own function, then remove the last game and start a new one
src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio,os
ns={'src_':src}; exec(open(src+'pocket_bot.py').read(),ns); exec(open(src+'pocket_listtest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; out=[]; SG=src+'../SaveGames/'
ls=lambda: sorted(os.listdir(SG)); st=lambda: (g('Mode'),g('SlotStep'),g('Cursor'),g('Confirming'),g('HasSave'),g('Msg'))
async def P(*k):
    for x in k: await b.press(x); await S(.08)
for _ in range(25):
    if g('Mode')==0: break
    if g('Mode')==11: await b.press('E',.02)
    await S(.4)
out.append((st(),g('SaveN'),ls()))
while g('Cursor')!=2: await P('S')
await P('E','E','D','E'); await S(.3); out.append(('last gone',st(),ls())); await b.shot('rs_6')
await P('S'); out.append(('two rows',g('Cursor'))); await P('S'); out.append(('wrap',g('Cursor')))
await P('E'); await S(.2); out.append(('new',st())); await P('E'); await S(.8); out.append(('made',st(),g('SaveN'),ls()))
str(out)
