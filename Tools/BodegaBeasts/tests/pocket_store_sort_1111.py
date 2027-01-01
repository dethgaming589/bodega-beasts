src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
assert '/.cache/bodega-build/' in src
import asyncio,time
ns={}; exec(open(src+'pocket_routetest.py').read(),ns)
b,g,p,D,T=ns['setup'](unreal,call_tool,src); S=asyncio.sleep; await ns['ready'](b,g,p); out=[g('Coins')]; import json; R=json.load(open(src+'pocket/rooms.json')); out.append(sorted({q[3] for q in R['spots']}))
N=D["Names"].index
# every store in every order: prices or names really run in order, every item is there once, and buying takes what is shown
CN=[28,27,13,5,8,16,6]; wi=lambda c,sh:c+((25 if c>=23 else 19 if c>=5 else 1) if sh==0 else (31 if c>=22 else 26 if c>=16 else 8 if c>=4 else 6))
ISP=[40,90,120,80,60,25]; MCP=[500,400,400,500,900,25,800,1500,1200,1000,1400,1600,900,1100,700,1300]
def price(sh,c):
    lv=g('PLevel')[0]
    return (T['WPrice'][wi(c,sh)] if sh<2 else T['HPrice'][c] if sh==2 else T['RideP'][c] if sh==3 else [0,60+40*lv,80,60,5,40,90,120][c] if sh==4 else MCP[c] if sh==5 else ISP[c])
bad=[]
async def openshop(k):
    await ns['ready'](b,g,p); p.call_method('Spot',((6,7,9,31,34,39,620)[k],)); await S(.15)
    assert g('Mode')==8 and g('Shop')==k,(k,g('Mode'),g('Shop'))
    for _ in range(4):
        if g('ShSort')==0: break
        await b.press('R',.03); await S(.1)
for k in range(7):
    await openshop(k)
    for m in range(4):
        if m: await b.press('R',.03); await S(.12)
        o=list(g('ShOrd'))[:CN[k]]; pr=[price(k,c) for c in o]
        ok=g('ShSort')==m and sorted(o)==list(range(CN[k])) and (m!=0 or o==sorted(o)) and (m!=1 or pr==sorted(pr)) and (m!=2 or pr==sorted(pr,reverse=True))
        if not ok: bad.append((k,m,g('ShSort'),o,pr))
        if k in (0,5) and m in (1,3) or k==2 and m==2: await b.shot('so_%d%d'%(k,m))
    await b.press('R',.03); await S(.1)
    if g('ShSort')!=0: bad.append((k,'wrap',g('ShSort')))
out.append(('sorts bad',bad))
# buy the third cheapest thing in the Item Shop
await openshop(6); await b.press('R',.03); await S(.1); await b.press('S',.03); await S(.08); await b.press('S',.03); await S(.08)
it=g('ShOrd')[2]; n0=g('Coins'); cu=g('Cursor'); await b.press('E',.03); await S(.15); out.append(('buy',it,cu,g('Cursor'),n0-g('Coins'),ISP[it],g('Msg')))
await openshop(3); await b.press('R',.03); await S(.1); await b.press('R',.03); await S(.1); await b.press('E',.03); await S(.15); out.append(('ride',g('Msg')[:60],g('ShOrd')[0]))
p.call_method('TapShop',(300.0,198.0)); out.append(('tap',g('RideKey'))); await b.press('X',.03); await S(.2); await openshop(6); await b.press('X',.03); await S(.2); str(out)
