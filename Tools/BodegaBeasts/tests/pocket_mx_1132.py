src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); res=[]
# row 1: level 100 with far too much experience (as in an old save); row 2: level 100 empty; row 3: level 20 half way
for a,v in (('PSpecies',(7,14,5)),('PLevel',(100,100,20)),('PXP',(99999,0,255)),('PHP',(50,50,20)),('PNick',('','',''))):
    l=getattr(p,a,None) if False else p.get_editor_property(a)
    while len(l)<3: l.append(v[len(l)])
    for i in range(3): l[i]=v[i]
p.call_method('GiveXP'); x=list(g('PXP'))[:3]; res.append(('level 100 stops counting',x[:2]==[0,0],x,list(g('PLevel'))[:3]))
p.get_editor_property('PXP')[0]=99999
await b.press('TAB'); await S(.5); res.append((g('Mode'),g('Sub')))
for k in range(3):
    await b.press('E'); await S(.6); await b.shot('mx_%d'%k); res.append((g('Mode'),g('Sub'),g('Cursor')))
    if g('Sub')==0 and k==2: break
await b.press('X'); await S(.3); await b.press('R'); await S(.5); await b.shot('mx_3'); res.append((g('Mode'),g('Sub')))
str(res)
