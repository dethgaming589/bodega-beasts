"""Cards: losing, quitting, meeting a player in the world.  Wild Beastkins with no trophies."""
import asyncio,time,json
async def run(unreal,call_tool,src,part):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; S=asyncio.sleep; out={}
    T=json.load(open(src+'pocket/tables.json')); dil=lambda v:b.G.set_global_time_dilation(b.w,v)
    async def free():
        for n in range(200):
            if g('Mode')==1: return True
            await b.press('X' if g('Mode')==4 or g('Mode') in (12,8,0,11) and n%3==0 else 'E',.02); await S(.04)
    out['free']=await free()
    if part=='cards':
        b.p.call_method('StartCards',(19,)); await S(.3); await b.press('X'); await S(.1); a=g('CPh'); await b.shot('cd_quit'); await b.press('X'); await S(.1); c=g('CPh'); await b.press('X'); await S(.2); await b.press('E'); await S(.2); out['quit']=(a,c,g('Mode')); await free()
        for a,x,y,i in [(k//4096,k%64,k%4096//64,i) for k,i in zip(T['SKey'],T['SId']) if 900<=i<920]:
            s=T['SolT'][a]; sp=next((q for q in ((x,y+1,3,'W'),(x-1,y,2,'D'),(x+1,y,1,'A'),(x,y-1,0,'S')) if s[q[1]*64+q[0]] in '.pavs'),None)
            if not sp: out.setdefault('noside',[]).append((i,a,x,y)); continue
            b.p.call_method('Go',(a,sp[0],sp[1],sp[2])); await S(1.0); await free(); await b.press(sp[3],.02); await S(.25); await b.press('E'); await S(.2); m=g('Mode'); who=list(g('QText'))[:1]
            for _ in range(14):
                if g('Mode')!=3: break
                await b.press('E',.02); await S(.06)
            out.setdefault('met',{})[i-900]=(m,g('Mode'),g('CWho') if g('Mode')==19 else str(who)[:60])
            if g('Mode')==19: await S(.2); await b.press('X'); await S(.25); await b.press('E'); await S(.1)
            await free()
    return out
