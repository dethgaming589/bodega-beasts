import asyncio,json
# drive over real borders: valley road tile, then a door between outdoor areas
async def run(unreal,call_tool,src,ride=3,skip=False,tag='dr',road=False):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; p=b.p; out={}
    T=json.load(open(src+'pocket/tables.json'))
    out0=lambda a:a<3 or 5<=a<15 or 21<=a<26
    doors=[(k//4096,k%64,k//64%64,T['WA'][i]) for i,k in enumerate(T['WKey']) if out0(k//4096) and out0(T['WA'][i]) and k//4096!=T['WA'][i]]
    out['doors']=len(doors); out['ex']=doors[:4]
    a,x,y,to=doors[0] if not road else (0,30,1,1)
    p.call_method('Go',(a,x,y,0)); await asyncio.sleep(.2)
    rr=g('Rides'); 
    for i in range(3): rr[i]=1
    for _ in range(4):
        if g('Ride')==ride: break
        p.call_method('NextRide'); await asyncio.sleep(.05)
        for _ in range(4):
            if g('Mode')==3: await b.press('E')
    out['mounted']=g('Ride')
    p.call_method('UseDoor' if not road else 'Travel'); await asyncio.sleep(.15)
    out['door']=(a,to,g('Mode'),g('Area'),g('Slot'),g('Ride'),str(g('TripFrom')),str(g('TripTo')))
    if g('Mode')==18:
        if skip: await asyncio.sleep(.6); await b.press('X')
        else:
            for n,t in enumerate((3.4,5.4)):
                while g('TripT')<t and g('Mode')==18: await asyncio.sleep(.01)
                unreal.AutomationLibrary.take_high_res_screenshot(1152,648,src+f'pocket/{tag}{n}.png')
        for _ in range(50):
            if g('Mode')!=18: break
            await asyncio.sleep(.1)
    out['end']=(g('Mode'),g('Area'),g('Ride'),g('TripFull'))
    return out
