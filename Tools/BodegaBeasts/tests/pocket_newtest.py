"""Drumlo's battle pose, where wild Beastkins turn up, both field note pages and every outfit piece."""
import asyncio,time,json
async def run(unreal,call_tool,src,part):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; S=asyncio.sleep; out={}
    dil=lambda v:b.G.set_global_time_dilation(b.w,v)
    async def free():
        for n in range(200):
            if g('Mode')==1: return True
            await b.press('X' if g('Mode')==4 or g('Mode') in (12,8,0,11) and n%3==0 else 'E',.02); await S(.04)
    out['free']=await free()
    if part=='drumlo':
        sp=list(g('PSpecies')); g('PSpecies')[0]=0; b.p.call_method('HealTeam')
        for n,(f,a) in enumerate(((203,0),(40,3))):
            b.p.call_method('StartBattle',(f,5,a)); e=time.time()+12
            while g('Phase')!=1 and time.time()<e: await b.press('E',.02); await S(.05)
            await S(.3); await b.shot('nw_drum%d'%n); out['phase%d'%n]=(g('Mode'),g('Phase'),g('PSpecies')[0])
        g('PSpecies')[0]=sp[0]
    if part=='notes':
        await b.press('Tab'); await S(.3); out['menu']=(g('Mode'),g('Sub')); D=g('Dex')
        for n in range(20):
            if g('Cursor')==4: break
            await b.press('S')
        await b.press('E'); await S(.2); out['sub']=g('Sub')
        for n in range(40):
            if D[g('Note')]>0: break
            await b.press('D')
        await b.shot('nw_list'); await b.press('E'); await S(.2); out['open']=(g('NoteO'),g('NotePg'),g('Note')); await b.shot('nw_p1')
        await b.press('E'); await S(.2); out['flip']=g('NotePg'); await b.shot('nw_p2')
        a=g('Note'); await b.press('D'); await S(.2); out['next']=(a,g('Note'),g('NotePg')); await b.shot('nw_p2b')
        await b.press('W'); await S(.1); out['back']=g('NotePg'); await b.press('X'); await S(.1); out['closed']=(g('NoteO'),g('NotePg'))
    if part=='style':
        o=json.load(open(src+'pocket/dex.json')); N=o['StyleC']; L0=list(g('Look')); await b.press('Tab'); await S(.2)
        for n in range(20):
            if g('Cursor')==10: break
            await b.press('S')
        await b.press('E'); await S(.3); out['mode']=g('Mode'); seen={}
        first=dict(zip(range(9),[None]*9)); first.update({3:8,4:8,5:8,6:8,7:8,8:8})
        for r in range(1,9):
            for n in range(12):
                if g('Cursor')==r: break
                await b.press('S')
            s=set()
            for n in range(N[r]): await b.press('D',.02); s.add(g('Look')[r])
            seen[r]=(N[r],len(s))
        out['seen']=seen
        # the newest pieces sit at the end of each row
        for k in range(4):
            for r in range(1,9): g('Look')[r]=max(0,N[r]-1-k)
            await S(.15); await b.shot('nw_st%d'%k)
        for r in range(9): g('Look')[r]=L0[r]
        out['look']=list(g('Look'))==L0
        for n in range(12):
            if g('Cursor')==10: break
            await b.press('S')
        await b.press('E'); await S(.3); out['end']=g('Mode')
    return out
