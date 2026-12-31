"""200 original creatures: 5 firsts + 65 families of 3 growth stages."""
import json,random
FAM='''g|Tapkit Tapstride Tempaw|quad|0|30|e t n
g|Cricklet Chirrik Cantacrick|bug|0|100|A
g|Burrbun Burrowen Burrhare|quad|4|90|l p B
g|Peepip Warblet Arialark|bird|0|50|m
g|Clovup Clovern Cloverelk|quad|4|125|a L D
g|Bumblop Buzzbass Hummonarch|moth|0|46|S A
g|Dandip Dandelo Dandemane|plant|4|52|F
g|Molbit Moledig Molehorn|biped|1|24|r h B
g|Jinglet Jangoat Carillam|quad|0|205|H n p
g|Pebbin Cobblet Cairnox|golem|1|40|v
g|Fluffin Woolume Cumulamb|blob|0|325|r n
g|Gustling Breezel Zephyrl|serpent|3|178|m B
g|Sprigget Twiggard Boughbeast|biped|4|105|a v
g|Snoozle Dozebear Slumbruin|biped|3|250|r B C
p|Rushlet Rushfin Rushgar|fish|4|140|S
p|Ploplet Plunkit Kerplunk|frog|0|190|B n
p|Newtle Newtonic Salamoor|quad|4|162|t s D
p|Lilypip Lilypond Lotuskin|plant|4|330|F
p|Clampet Castaclam Castanetta|crab|0|8|n
p|Dripple Driftjel Medusong|jelly|3|292|D
p|Paddlit Paddlemar Regadrake|bird|0|212|B
p|Shellby Shelldome Tortemple|turtle|1|82|t
p|Minnip Glimfin Lunafin|fish|3|222|D C
p|Eelet Eelight Eelipse|serpent|3|262|S
p|Bogbit Bogbelly Marshmaw|frog|4|76|D v
p|Crayling Crawdaddle Crawbrute|crab|2|4|c
p|Dewbit Dewdle Dewdrake|drake|2|195|B m
a|Amblet Amberat Ambermane|quad|2|36|r p c
a|Scorplit Scorpane Scorpyre|crab|2|16|T
a|Flintail Flintfox Flintaur|quad|1|18|e f B
a|Gritlet Grittor Gritanic|golem|1|34|s
a|Kindlit Kindlark Pyrelark|bird|2|12|m f
a|Dunelet Dunehog Dunetusk|quad|1|44|r K s
a|Glasska Glasslink Glassaur|drake|2|168|c
a|Armadot Armadrum Armadome|turtle|0|28|l S
a|Pricklet Pricklob Pricklord|plant|4|112|s F
a|Quartzy Quartzal Quartzar|spirit|2|305|c
a|Ruddle Rumblox Rumbleton|golem|0|6|H
a|Embug Embeetle Emberhorn|bug|2|22|h
a|Vultot Vultern Vultitan|bird|1|275|n
v|Moonkit Moonlynx Moonarch|quad|3|242|e t C
v|Wisplet Wispern Wisperion|spirit|3|200|f
v|Mothlet Mothrium Mothmere|moth|3|282|D A
v|Duskling Duskwing Duskrown|bird|3|255|e B
v|Caplet Capstool Capstorm|shroom|3|312|D
v|Flitlet Flitter Flittern|moth|3|268|e
v|Briarpup Briarhound Briarwulf|quad|4|342|e p s
v|Hushling Hushade Hushroud|spirit|3|232|C
v|Starnip Starnose Starnova|biped|3|214|r t D
v|Gloomop Gloombell Gloomgong|jelly|0|276|n
v|Vinelet Vinewind Vineviper|serpent|4|132|v D
v|Thistlit Thistlurk Thistlord|bug|4|292|s A
v|Lullamb Lullaram Lullasire|quad|0|232|H p
s|Cragling Cragram Cragtitan|quad|1|28|H s
s|Prismel Prismane Prismajest|quad|2|190|h p c
s|Peaklet Peakwing Peakestrel|bird|2|206|m S
s|Echolet Echorn Echolossus|golem|0|216|h n
s|Frostlit Frostep Frostag|quad|2|184|a D
s|Runelet Runeward Runarch|spirit|1|158|h
s|Boomlet Boombast Boomvox|frog|0|355|S H
s|Geodit Geodillo Geodread|turtle|2|286|c
s|Skylet Skylisk Skyrpent|serpent|0|202|w H
s|Mossling Mosshulk Mossolith|golem|4|98|v
s|Cometot Cometail Cometaur|drake|3|226|f H
s|Wyrmlet Wyrmoon Wyrmajor|drake|3|322|w C
c|Vinylet Vinylisk Vinylord|serpent|0|275|w S
c|Brickit Bricklor Brickadon|golem|1|10|s
c|Neonit Neonova Neonarch|spirit|2|318|f
c|Alleykit Alleylynx Alleyjag|quad|3|262|e t S
c|Coolet Coocroon Coomaestro|bird|0|222|m n
c|Curblet Curbloom Curbramble|plant|4|45|F s
c|Pierlit Pierpinch Pierlord|crab|2|205|c H
c|Lampkin Lamplume Lamplumen|moth|3|48|A D'''.split('\n')
FIRST=[('Drumlo','drumlo',0,176,'g'),('Quillop','quillop',4,308,'p'),('Skelter','skelter',2,22,'a'),('Vesperoo','vesperoo',3,262,'v'),('Monolo','monolo',1,42,'s')]
Z='gpavsc'
T=dict(Names=[],Elem=[],HPB=[],HPG=[],Spd=[],Atk=[],Rate=[],Evo=[],EvoLv=[],MSet=[],Home=[]); lines=[]
def put(n,e,b,g,s,a,r,ev,lv,ms,z):
    for k,x in zip(T,(n,e,b,g,s,a,r,ev,lv,ms,z)): T[k].append(x)
for i,(n,p,e,h,z) in enumerate(FIRST):
    put(n,e,[8,4,2,4,16][i],[3,3,2,3,4][i],[3,4,6,5,1][i],100,[105,100,95,95,62][i],0,0,e*4+(3 if i==4 else 0),Z.index(z)); lines.append(f'{n} {p} {e} {h} 1 {i} -')
SP=dict(quad=4,bug=5,bird=6,moth=6,plant=2,biped=3,golem=1,blob=2,serpent=5,fish=5,frog=4,crab=3,jelly=3,turtle=1,drake=4,spirit=5,shroom=2)
assert [f[0] for f in FAM]==sorted([f[0] for f in FAM],key=Z.index) and len(FAM)==73
R=random.Random(5)
for fi,l in enumerate(FAM):
    z,ns,p,e,h,ft=l.split('|'); e=int(e); sp=SP[p]; ms=e*4+R.randint(0,2); b=6-sp+R.randint(1,4)
    for g,n in enumerate(ns.split()):
        i=len(T['Names']); put(n,e,max(1,b+g*4),(2 if sp>4 else 3)+(g==2),sp+g//2,100+g*9,[100,80,62][g],i+1 if g<2 else 0,[14,26,0][g],ms,Z.index(z)); lines.append(f"{n} {p} {e} {h} {g} {fi+10} {ft.replace(' ','')}")
assert len(set(T['Names']))==224 and max(map(len,T['Names']))<=10,(len(set(T['Names'])),[n for n in T['Names'] if len(n)>10])
LEG=['Drumgoroth golem 0 262 Hs', 'Tambourix quad 0 348 HmC', 'Choralith bird 0 288 mf', 'Stormbellow serpent 0 228 wH', 'Mesagorn quad 1 16 Hs', 'Basaltor turtle 1 250 c', 'Cliffmaw drake 1 60 wh', 'Terradune crab 1 30 T', 'Prismarok drake 2 175 cw', 'Obsidrax serpent 2 275 wc', 'Auricorn quad 2 46 hpc', 'Glacivane bird 2 200 mf', 'Selenyx quad 3 222 etC', 'Umbrawing drake 3 290 wC', 'Tidemoth moth 3 205 A', 'Noctarune spirit 3 250 fC', 'Verdanox golem 4 120 Hs', 'Rosewyrm serpent 4 345 ws', 'Briarking quad 4 96 apL', 'Mycelord shroom 4 15 D']
for i,l in enumerate(LEG):
    n,p,e,h,ft=l.split(); e=int(e); put(n,e,26,4,7,138,34,0,0,e*4+i%4,6); lines.append(f"{n} {p} {e} {h} 2 {900+i*7} {ft}Z")
# seven combo growths (two friends become one) and five holo growths (the firsts, with the hunter's wristband)
NEWF=['Breakmane quad 0 282 HmpC','Rowgarden golem 4 112 vh','Neolynx quad 9 172 etfS','Steamgill drake 6 12 wSf','Geocrown golem 2 188 cH','Skyhymn bird 7 200 mfC','Snowlull quad 8 205 HaC','Drumlodon drumlo 0 300 HX','Quillagon quillop 4 40 X','Skelterra skelter 2 200 X','Vespernova vesperoo 3 320 X','Monolord monolo 1 120 X']
for i,l in enumerate(NEWF):
    n,p,e,h,ft=l.split(); e=int(e); put(n,e,24,4,6 if i not in (1,4,11) else 3,132,40,0,0,(e%5)*4+i%4,7 if i<7 else 8); lines.append(f"{n} {p} {e%5} {h} 2 {1200+i*7} {ft}Z")
# five more elements: whole families change over
TIDE,EMBER,GALE,FROST,NEON=5,6,7,8,9
for el,names in ((TIDE,'Rushlet Ploplet Newtle Clampet Dripple Paddlit Minnip Shellby Crayling Pierlit Tidemoth'),(EMBER,'Kindlit Embug Scorplit Flintail Basaltor Terradune Vinelet'.replace(' Vinelet','')),(GALE,'Peepip Gustling Vultot Peaklet Skylet Stormbellow Flitlet Fluffin Choralith'),(FROST,'Frostlit Glacivane Hushling Cometot Glasska'),(NEON,'Neonit Lampkin Wisplet Eelet Noctarune')):
    for n in names.split():
        i=T['Names'].index(n)
        for j in (range(i,i+3) if i<224 else (i,)): T['Elem'][j]=el
assert len(T['Names'])==256 and max(map(len,T['Names']))<=11 and len(set(T['Names']))==256
FS=[sum(l[0]==z for l in FAM[:0]) for z in Z]; c=0; T['ZoneA']=[]; T['ZoneN']=[]
for z in Z: k=sum(l[0]==z for l in FAM); T['ZoneA'].append(c); T['ZoneN'].append(k); c+=k
# 5 elements x 4 move sets x 3 moves
S=[[('Bonk','Big Beat','Drumroll'),('Tap','Bell Toss','Encore*'),('Thump','Bass Drop','Crescendo'),('Nudge','Chime Ring','Loud Finale')],
[('Bump','Gravel Kick','Landslip'),('Headknock','Rock Toss','Cave In'),('Stomp','Dust Cloud','Earth Hug*'),('Shove','Boulder Drop','Summit Slam')],
[('Scuttle','Shard Spit','Amber Rush'),('Swipe','Glint Jab','Prism Burst'),('Peck','Glass Rain','Facet Mend*'),('Ram','Crystal Kick','Shatterstorm')],
[('Flutter','Crescent Cut','Dream Sip*'),('Paw','Star Flick','Night Tide'),('Bop','Dusk Beam','Comet Dive'),('Swish','Lunar Glow','Eclipse')],
[('Prod','Quill Volley','Sap Sip*'),('Nip','Leaf Dart','Bramble Wrap'),('Flop','Seed Pop','Petal Storm'),('Whack','Vine Snap','Nectar Nap*')]]
T.update(MoveN=[],MoveP=[],MoveA=[],MoveD=[])
for e in S:
    for m in e:
        d=m[2].endswith('*')
        T['MoveN']+=[x.rstrip('*') for x in m]; T['MoveP']+=[10,13,10 if d else 18]; T['MoveA']+=[100,92,95 if d else 70]; T['MoveD']+=[0,0,int(d)]
X=['Snare Snap,Rim Shot,Stun Cymbal,Hype Beat,Sound Wall,Echo Sip,Breakbeat,Feedback,Thunder Solo,Soul Loop,Encore Storm,Bass Quake', 'Pebble Spray,Slate Slap,Dust Blind,Harden,Stone Wall,Clay Drink,Rockslide,Quake Step,Fault Line,Mineral Sip,Mountain Fall,Core Breaker', 'Glass Edge,Needle Hail,Blinding Ray,Sharpen,Mirror Coat,Gleam Siphon,Razor Arc,Flash Freeze,Splinter Rain,Light Drain,Diamond Drop,Nova Lance', 'Shade Claw,Night Dart,Hypno Gaze,Moon Rite,Dusk Veil,Dream Drain,Star Crash,Sleep Fog,Meteor Dance,Soul Tide,Black Comet,Full Eclipse', 'Burr Shot,Vine Lash,Pollen Daze,Sunbathe,Bark Shield,Root Drink,Thorn Volley,Spore Cloud,Timber Crash,Life Leech,Jungle Rush,World Bloom']
P_=[13,15,12,0,0,14,20,16,22,18,26,24]; A_=[95,90,90,100,100,90,80,90,75,90,65,80]; D_=[0,0,4,2,3,1,0,4,0,1,0,0]
for l in X:
    n=l.split(','); assert len(n)==12 and max(map(len,n))<=13,n
    T['MoveN']+=n; T['MoveP']+=P_; T['MoveA']+=A_; T['MoveD']+=D_
V_=[[0,3,5,6,9,10],[1,4,2,8,9,11],[0,4,7,5,8,10],[1,3,2,6,5,11]]; T['SkillT']=[]
for i,ms in enumerate(T['MSet']):
    f=i if i<5 else 5+(i-5)//3 if i<224 else i
    T['SkillT']+=[ms*3+k for k in range(3)]+[60+(T['MSet'][i]//4)*12+k for k in V_[f%4]]
# moves for the five new elements: three to start with, then six more
NM_=['Splash Kick,Wave Slap,Undertow,Rip Current,Foam Daze,High Tide,Pearl Shell,Salt Sip,Tidal Drop','Cinder Tap,Hot Step,Flare Up,Coal Toss,Smoke Ring,Stoke,Ash Wall,Warm Sip,Blaze Rush','Puff,Wind Slice,Updraft,Gust Kick,Dizzy Spin,Tailwind,Cloud Coat,Breath Sip,Cyclone','Chill Nip,Ice Dart,Snow Drop,Hail Fist,Brain Freeze,Cold Snap,Igloo,Thaw Sip,Avalanche','Zap Tap,Sign Flash,Glow Whip,Volt Kick,Strobe,Charge Up,Static Coat,Watt Sip,Blackout']
EB=len(T['MoveN'])
for l in NM_:
    n=l.split(','); assert len(n)==9 and max(map(len,n))<=13; T['MoveN']+=n; T['MoveP']+=[10,13,18,15,12,0,0,14,24]; T['MoveA']+=[100,92,72,92,90,100,100,90,72]; T['MoveD']+=[0,0,0,0,4,2,3,1,0]
for i,e in enumerate(T['Elem']):
    if e>=5: T['SkillT'][i*9:i*9+9]=[EB+(e-5)*9+k for k in range(9)]
# every grown form carries a special move
SB=len(T['MoveN']); SP1='Street Symphony,Stoop Slam,Glass Jam,Moon Block,Garden Party,Hydrant Blast,Grill Flare,Kite Storm,Snowball War,Neon Rush'.split(','); SP2='Block Party,Rowhouse Drop,Shard Parade,Midnight Show,Wild Garden,Harbor Surge,Summer Blaze,Sky Anthem,Deep Winter,City Lights'.split(',')
SP3='Break Royale,Ivy Avenue,Cat Lightning,Steam Whistle,Crown Collapse,Heaven Chorus,Hush of Snow,Grand Drumline,Thousand Quills,Prism Stampede,Last Starlight,Mountain Verdict'.split(',')
assert max(map(len,SP1+SP2+SP3))<=16
T['MoveN']+=SP1+SP2+SP3; T['MoveP']+=[17]*10+[22]*10+[27]*12; T['MoveA']+=[90]*10+[88]*10+[88]*12; T['MoveD']+=[0]*10+[4]*10+[4]*12
T['Spec']=[]
for i,e in enumerate(T['Elem']):
    g=(i-5)%3 if 5<=i<224 else 2 if i>=224 else 0; sp=-1 if g==0 else SB+20+i-244 if i>=244 else SB+(g-1)*10+e
    T['Spec'].append(sp)
    if sp>=0: T['SkillT'][i*9+2]=sp
# element chart: 1 strong, 2 weak, 0 even
BEATS={0:(1,8),1:(2,6),2:(3,7),3:(4,9),4:(0,5),5:(6,1),6:(8,4),7:(0,9),8:(7,3),9:(5,2)}
T['Chart']=[1 if d in BEATS[a] else 2 if a in BEATS[d] else 0 for a in range(10) for d in range(10)]
for a in range(10): assert sum(T['Chart'][a*10+d]==1 for d in range(10))==2 and sum(T['Chart'][a*10+d]==2 for d in range(10))==2,(a,T['Chart'][a*10:a*10+10])
ix=T['Names'].index; T['CmbA']=[ix(n) for n in 'Tapkit Brickit Neonit Rushlet Pebbin Peepip Frostlit'.split()]; T['CmbB']=[ix(n) for n in 'Vinylet Vinelet Moonkit Kindlit Quartzy Skylet Lullamb'.split()]
assert len(T['SkillT'])==256*9
T.update({k:x for k,x in json.load(open('pocket/dex.json')).items() if k[:5]=='Style'}); json.dump(T,open('pocket/dex.json','w')); open('pocket/dex.txt','w').write('\n'.join(lines)+'\n'); print(len(lines),T['ZoneA'],T['ZoneN'])
