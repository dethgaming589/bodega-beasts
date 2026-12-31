"""Plays Wildspark Pocket with real key presses."""
import asyncio,time,collections
class Bot:
    def __init__(s,unreal,call_tool,src):
        s.u,s.ct,s.src=unreal,call_tool,src; s.G=unreal.GameplayStatics
        s.w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world(); s.p=s.G.get_player_pawn(s.w,0); s.g=s.p.get_editor_property; s.sol=s.g('Sol'); s.log=[]; s.stats=collections.Counter()
    async def press(s,k,d=.04):
        await s.ct('InputToolset.InputToolset.ApplyInput',request={'entries':[{'key':{'keyName':k},'value':{'x':1,'y':0,'z':0}}],'durationSeconds':d}); await asyncio.sleep(.05)
    async def shot(s,n):
        s.u.AutomationLibrary.take_high_res_screenshot(1152,648,s.src+'pocket/'+n+'.png'); await asyncio.sleep(.35)
    def path(s,goal):
        a=(s.g('PX'),s.g('PY')); q=collections.deque([a]); pr={a:None}; ok='.pgavsc'+('x' if sum(c>0 for c in s.g('Dex'))>=12 else '')
        while q:
            c=q.popleft()
            if goal(*c) and c!=a:
                r=[]
                while pr[c]: r.append(c); c=pr[c]
                return r[::-1]
            for k,(i,j) in dict(S=(0,1),W=(0,-1),A=(-1,0),D=(1,0)).items():
                n=(c[0]+i,c[1]+j)
                if n not in pr and 0<=n[0]<64 and 0<=n[1]<48 and s.sol[n[1]*64+n[0]] in ok: pr[n]=c; q.append(n)
        return []
    async def step(s,t):
        x,y=s.g('PX'),s.g('PY'); k={(0,1):'S',(0,-1):'W',(-1,0):'A',(1,0):'D'}[(t[0]-x,t[1]-y)]
        await s.press(k,.02); e=time.time()+1
        while time.time()<e and (s.g('Moving') or (s.g('PX'),s.g('PY'))==(x,y)) and s.g('Mode')==1: await asyncio.sleep(.01)
        s.stats['steps']+=1
    async def talk(s):
        while s.g('Mode')==3: await s.press('E')
    async def choose(s,i):
        for _ in range(9):
            c=s.g('Cursor')
            if c==i: break
            await s.press('D' if c%3!=i%3 else 'S')
        await s.press('E')
    async def battle(s,catch=True,end=60):
        e=time.time()+end; f=s.g('FoeS'); s.stats['battles']+=1; t=0
        while time.time()<e and s.g('Mode') in (2,5):
            if s.g('Mode')==5 or s.g('Phase')==0: await asyncio.sleep(.03); continue
            ph=s.g('Phase'); hp=list(s.g('PHP')); full=s.g('FoeMax')
            if ph==1:
                t+=1; frac=s.g('FoeHP')/full
                await s.choose(3 if catch and frac<(.5 if f<4 else .4) else 0)
            elif ph==2:
                await s.choose(1)
            elif ph==7: await s.press('E')
            elif ph==3:
                if abs(s.g('AimX'))<16 and abs(s.g('AimY'))<14 and s.g('Aimed')>.3: await s.press('E',.02); s.stats['sparks']+=1
                else: await asyncio.sleep(.005)
            elif ph==4:
                i=next((i for i,h in enumerate(hp) if i and h>0),None)
                if i is None: await s.press('X'); continue
                while s.g('Cursor')!=i: await s.press('S')
                await s.press('E')
        s.log.append((f,s.g('FoeL'),'won' if s.g('Won') else 'other','turns',t,'hp',list(s.g('PHP'))))
    async def heal(s):
        await s.go(lambda x,y:(x,y)==(35,43)); s.stats['heals']+=1; await s.press('D'); await asyncio.sleep(.1); await s.press('E'); await s.talk()
    async def go(s,goal,catch=lambda f:False,end=None):
        while not goal(s.g('PX'),s.g('PY')) and (not end or time.time()<end):
            m=s.g('Mode')
            if m==3: await s.talk(); continue
            if m in (2,5): await s.battle(catch(s.g('FoeS'))); continue
            if m==6: return
            pa=s.path(goal)
            if not pa: s.log.append('no path'); return
            await s.step(pa[0])
    def state(s): return dict(mode=s.g('Mode'),pos=(s.g('PX'),s.g('PY')),team=list(zip(s.g('PSpecies'),s.g('PLevel'),s.g('PHP'))),dex=list(s.g('Dex')),stats=dict(s.stats),log=s.log[-14:])
    async def hunt(s,zone,want,secs):
        end=time.time()+secs; flip=0
        while time.time()<end and s.g('Dex')[want]==0:
            hp=list(s.g('PHP')); lv=list(s.g('PLevel'))
            if s.g('Mode')==1 and hp[0]<14+lv[0]: await s.heal()
            flip^=1; g=[(x,y) for y in range(48) for x in range(64) if s.sol[y*64+x]==zone]; t=g[(s.stats['steps']*37+flip*11)%len(g)]
            await s.go(lambda x,y:(x,y)==t or s.g('Dex')[want]>0,catch=lambda f:s.g('Dex')[f]==0,end=end)
        if s.g('Mode') in (2,5): await s.battle(s.g('Dex')[s.g('FoeS')]==0)
        return s.state()
