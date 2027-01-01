"""Walks up to a leader, wins the match by weakening the other team each turn, and checks the prize."""
import asyncio,time,json
async def run(unreal,call_tool,src,ds):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; S=asyncio.sleep; out={}; p=b.p
    for d in ds:
        for k in range(240):
            if g('Mode')==1: break
            await b.press('X' if g('Mode')==4 or g('Mode') in (12,8,0,11) and k%3==0 else 'E',.02); await S(.03)
        for i in range(10): g('Trophies')[i]=int(i<d)
        g('Beat')[d]=0; p.call_method('Refresh'); b0=g('Badges'); g('Trial')[d]=1
        for i in range(len(g('PLevel'))): g('PLevel')[i]=95
        a,cx,cy=33+d//4,d%2*32,d%4//2*24; p.call_method('HealTeam')
        p.call_method('Go',(a,cx+15,cy+6,3)); await S(1); await b.press('W',.02); await S(.2); await b.press('E'); b.G.set_global_time_dilation(b.w,3.0); e=time.time()+38; saw=0
        while time.time()<e:
            m=g('Mode')
            if m in(2,5):
                saw=1
                for i in range(len(g('PHP'))): g('PHP')[i]=max(g('PHP')[i],300)
                if g('Phase')==1: await b.choose(0); await b.press('E',.02)
                elif g('Phase')==4: await b.press('S',.02); await b.press('E',.02)
            if m==1 and saw: break
            await b.press('E',.02); await S(.03)
        b.G.set_global_time_dilation(b.w,1.0); p.call_method('Refresh'); out[d]=(saw,g('Mode'),g('Phase'),'trophy',g('Trophies')[d],'badges',b0,'->',g('Badges'),str(g('Line'))[:60])
    return out
