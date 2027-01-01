"""Bodega Beasts: where each family lives, field note texts, card strengths and the ten floor jigsaws."""
import json,random,math,subprocess
d=json.load(open('pocket/dex.json')); N=d['Names']; E=d['Elem']; HD=json.load(open('pocket/heights.json')); T=HD['town']
plan=[l.split() for l in open('pocket/dex.txt')]
EL=['Rhythm','Stone','Shard','Moon','Thorn','Tide','Ember','Gale','Frost','Neon']
ROAD=['Old Mill Road','Blossom Mile','Quarry Pass','Reedbank Trail','Cinder Flats','Moonlit Lane','High Cloud Pass','Bell Hollow','Briar Path','Snowline Trail']
ZN=['Springhollow meadows','Reedy Pond','Amber Ridge','Glow Grove','Old Summit','Lanternport']
fam=lambda f:5+3*f; home=lambda f:d['Home'][fam(f)]; el=lambda f:E[fam(f)]
# ---- pools.  0-5 the valley and Lanternport, open from the start; 6-15 one per dojo trophy
late={40:5,23:3,26:2}                      # the three partner lines turn up later, as rare finds
pool={}
for z in range(6):
    c=[f for f in range(73) if home(f)==z and f not in late]
    for f in c[:4]: pool[f]=z
LIKE=[(0,1),(4,7),(1,2),(5,9),(6,2),(3,8),(7,),(0,9),(4,3),(8,1,3)]
for f,t in late.items(): pool[f]=6+t
left=[f for f in range(73) if f not in pool]; cap=[5]*10; used=[sum(1 for v in pool.values() if v==6+t) for t in range(10)]
for rank in range(3):
    for t in range(10):
        for f in list(left):
            if used[t]<cap[t] and rank<len(LIKE[t]) and el(f)==LIKE[t][rank]: pool[f]=6+t; used[t]+=1; left.remove(f)
for f in left:
    t=min(range(10),key=lambda t:used[t]); pool[f]=6+t; used[t]+=1
assert len(pool)==73
PF,PA,PN=[],[],[]
for p in range(16):
    own=[f for f in range(73) if pool[f]==p]; w=[]
    for f in own: w+=[f]*(1 if f in late else 3)
    if p>6: w+=[f for f in range(73) if pool[f]==p-1 and f not in late]   # a few neighbours wander over
    PA.append(len(PF)); PN.append(len(w)); PF+=w
Need=[0]*256; Where=['']*256
for f in range(73):
    p=pool[f]
    for s in range(3):
        i=fam(f)+s; Need[i]=max(0,p-6); Where[i]=ZN[p] if p<6 else f"{ROAD[p-6]}, {T[p-6]} and caves"
for i in range(5): Where[i]=['With you from day one','Reedy Pond, rarely','Amber Ridge, rarely','Glow Grove, rarely','The stone ring on Old Summit'][i]
for i in range(224,256): Where[i]={6:'Ancient Ruins, level 60',7:'Only from a Combo',8:'Only from a Holo growth'}[d['Home'][i]]
# ---- field note texts, written from what each Beastkin is
BODY={'quad':['It trots in small circles before it lies down.','It leans on friends when it is tired.','It carries snacks home in its cheeks and forgets where it hid them.','It can smell rain an hour early.'],
'bird':['It lines its nest with ticket stubs and ribbon.','It sleeps with one foot tucked up, always the left.','It greets the sunrise before anybody asked.','It can land on a moving cart and not spill a drop.'],
'golem':['It can stand still for a whole day just to watch the street.','Moss grows on it in the shape of wherever it napped.','It walks softly so it does not wake the floor.'],
'serpent':['It ties itself in a loose knot when it is thinking.','It warms up on sunny steps and will not share the spot.','It measures new friends by curling around them once.'],
'drake':['It practices looking fierce in puddles.','Its wings are mostly for showing off, until they are not.','It guards one shiny thing and will not say what.'],
'spirit':['It drifts through doors, then goes back to knock.','It collects things people forgot they lost.','It hums when a room feels lonely.'],
'moth':['It circles porch lights like an old friend.','The dust from its wings makes people sneeze happy sneezes.','It picks one window each night and keeps it company.'],
'crab':['It walks sideways even when forward is shorter.','It snaps its claws to keep time.','It decorates its shell and expects a compliment.'],
'plant':['It turns to face whoever is being kind.','It drinks with its feet and burps little petals.','It grows a new leaf every time it wins.'],
'biped':['It copies how people walk, a little too well.','It waves at every bus.','It likes to be picked first and will stand on its toes for it.'],
'turtle':['It has never once been late, because it never says when.','It lets small friends ride on its back for free.','It pulls its head in when the joke is bad.'],
'bug':['It tidies its corner of the grass each evening.','It can lift a sandwich ten times its size.','It taps its feet on leaves to send gossip.'],
'frog':['It claims every puddle as a second home.','It practices jumps when it thinks nobody is looking.','It sings loudest right after the rain stops.'],
'fish':['It remembers every kind face on the pier.','It races boats and lets some of them win.'],
'jelly':['It glows a little brighter when it is told a secret.','It floats wherever the evening goes.'],
'shroom':['It pops up overnight and acts like it was always there.','It loves basements and old songs.'],
'blob':['It takes the shape of whatever it slept in.','It is never sad for longer than a minute.'],
'drumlo':['The drum on its back answers its heartbeat.','It marches, even to the kitchen.'],'quillop':['It lends out quills as pens and wants them back.'],'skelter':['It scuttles in zigzags to confuse its own shadow.'],'vesperoo':['It hangs its dreams on its tail like laundry.'],'monolo':['It has watched the valley longer than the valley has had a name.']}
MOOD=['Its steps fall on the beat, and its roar comes in on the chorus.','It is as patient as a wall and about as easy to move.','Light bends inside its crystals and comes out in colors without names.','It is wide awake at night and very polite about it.','Brush past it and you will find burrs in your socks for a week.','It is happiest when its feet are wet.','It runs warm. People stand near it in winter and pretend it is a coincidence.','A breeze follows it around like a little brother.','Its breath makes snowflakes, even in July.','It buzzes like a shop sign and can be seen from two blocks away.']
STAGE=['Still young, and curious about everything.','Half grown, and sure it knows it all.','Fully grown, and proud of every scar.']
Lore=[]; Size=[]
for i in range(256):
    q=random.Random(i*13+4); p=plan[i][1]; g=int(plan[i][4]); b=BODY[p]
    f=(i-5)//3 if 5<=i<224 else i
    if 224<=i<244: s=f"It slept under the ruins for longer than there have been streets. {MOOD[E[i]]}"
    elif i>=244: s=f"{MOOD[E[i]]} Two hearts beat in it, and they agree on almost everything."
    elif i<5: s=f"{b[0]} {MOOD[E[i]]}"
    else: s=f"{STAGE[g]} "+[b[f%len(b)],MOOD[E[i]],b[(f+1)%len(b)]][(i-5)%3]
    Lore.append(s); base={'bird':.5,'moth':.45,'bug':.4,'fish':.5,'jelly':.6,'golem':1.0,'drake':.9,'serpent':.9}.get(p,.6)
    m=base*(1+.75*g)*q.uniform(.85,1.2)*(2.1 if i>=224 else 1); kg=m**2.4*(40 if p=='golem' else 9 if p in('bird','moth','jelly','spirit') else 20)*q.uniform(.85,1.15)
    Size.append(f"{m:.1f} m, {kg:.0f} kg" if kg>=1 else f"{m:.1f} m, {kg:.1f} kg")
assert max(map(len,Lore))<150,max(map(len,Lore))
# ---- card strength 2 to 9
CP=[5,4,4,4,6]
def score(i): return d['Atk'][i]*.5+d['HPB'][i]*2.2+d['Spd'][i]*3
for s in range(3):
    o=sorted((fam(f)+s for f in range(73)),key=lambda i:(score(i),i)); 
    for k,i in enumerate(o): CP_=(2,4,6)[s]+(k*3//73); o[k]=(i,CP_)
    for i,c in o: 
        while len(CP)<224: CP.append(0)
        CP[i]=c
CP+=[9]*32; assert min(CP)>=2
# ---- ten jigsaws of 4 x 3 pieces: a leader's Beastkin on a painted ground
STAR=['Jinglet','Clovup','Grittor','Paddlemar','Glasslink','Mothrium','Pyrelark','Echolossus','Cloverelk','Cometaur']
LOOK=['7a5ac0','d8609c','b8503c','3a8ac8','d8803c','5a5ac8','40a0b8','d8a030','5a8a34','6a5a80']; hx=lambda h:tuple(int(h[k:k+2],16) for k in(0,2,4)); mix=lambda a,b,u:tuple(int(x*(1-u)+y*u) for x,y in zip(a,b))
raw=lambda f:subprocess.run(['ffmpeg','-loglevel','error','-i','pocket/'+f,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout
BT=raw('T_PocketBattlers.png'); ink=(36,28,60); SW=1024; sheet=bytearray(SW*1024*4); pics=[]
for k in range(10):
    c=hx(LOOK[k]); pic={}; sp=N.index(STAR[k])
    for y in range(96):
        for x in range(128):
            a=math.atan2(y-50,x-64); r=math.hypot(x-64,(y-50)*1.1); v=int((a/math.pi+1)*8+(k*.3))%2
            p=mix(c,(255,255,255),.55 if v else .32)
            if y>70: p=mix(c,ink,.25 if (x//8+y//6)%2 else .38)
            if k%2==0 and y<=70 and (x*3+y*5+k)%41==0: p=(255,244,216)
            if k%2==1 and y<=70 and abs(r-46)<1.6: p=(255,244,216)
            if x<3 or y<3 or x>124 or y>92: p=(240,184,64)
            elif x<4 or y<4 or x>123 or y>91: p=ink
            pic[x,y]=p
    for y in range(80):
        for x in range(80):
            o=((sp//5*80+y)*2400+sp%5*480+x)*4
            if BT[o+3]>127: pic[24+x,9+y]=tuple(BT[o:o+3])
    pics.append(pic)
    side=lambda a,b,w:1 if random.Random(k*977+a*31+b*7+w).random()<.5 else -1
    for pos in range(12):
        cx,cy=pos%4,pos//4; C=22
        knob=[]                                     # (centre x, centre y, +1 sticks out, -1 cut in)
        if cx<3: knob.append((38-1.5,C,side(cx,cy,0)))
        if cx>0: knob.append((6+1.5,C,-side(cx-1,cy,0)))
        if cy<2: knob.append((C,38-1.5,side(cx,cy,1)))
        if cy>0: knob.append((C,6+1.5,-side(cx,cy-1,1)))
        def inside(x,y):
            m=6<=x<38 and 6<=y<38
            for kx,ky,s in knob:
                ox=(kx-C)/14.5; oy=(ky-C)/14.5; px,py=kx+ox*(2.2*s),ky+oy*(2.2*s)
                if math.hypot(x+.5-px,y+.5-py)<5: m=s>0
            return m
        M=[[inside(x,y) for x in range(44)] for y in range(44)]
        cell={}
        for y in range(44):
            for x in range(44):
                if M[y][x]:
                    edge=any(not(0<=x+a<44 and 0<=y+b<44 and M[y+b][x+a]) for a,b in((1,0),(-1,0),(0,1),(0,-1)))
                    p=pic.get((cx*32+x-6,cy*32+y-6),(240,184,64)); cell[x,y]=mix(p,ink,.62) if edge else p
        for rot in range(4):
            n=k*48+pos*4+rot; ox,oy=n%23*44,n//23*44
            for (x,y),p in cell.items():
                for _ in range(rot): x,y=43-y,x
                o=((oy+y)*SW+ox+x)*4; sheet[o:o+4]=bytes((*p,255))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1024x1024','-i','-','-frames:v','1','pocket/T_PocketJigsaw.png'],input=bytes(sheet),check=True)
JS=[]
for k in range(10):
    q=random.Random(500+k); n=[4,6,8,10,12,12,12,12,12,12][k]
    while 1:
        idx=q.sample(range(12),n); sh=idx[1:]+idx[:1]; a=list(range(12))
        for x,y in zip(idx,sh): a[x]=y
        if all(a[x]!=x for x in idx): break
    JS+=[a[i]*4+(q.randrange(4) if k>=5 else 0) for i in range(12)]
json.dump(dict(PoolA=PA,PoolN=PN,PoolF=PF,NeedT=Need,WhereT=Where,Lore=Lore,Size=Size,CPow=CP,JigS=JS,star=STAR),open('pocket/extras.json','w'))
print('families per pool',[sum(1 for v in pool.values() if v==p) for p in range(16)]); print([[N[fam(f)] for f in range(73) if pool[f]==p] for p in range(16)]); print(Lore[0],'|',Lore[5],'|',Lore[6],'|',Lore[230],'|',Size[0],Size[7]); print(max(map(len,Where)),sorted(CP)[::25])
