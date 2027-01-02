"""Wildspark Pocket: game logic (BP_PocketPawn) and drawing (BP_PocketHUD)."""
import json,re
_BK=re.compile(r"\b(Bodega )?([Cc]reature|[Mm]onster|[Bb]east)(s?)\b")
def bk(t): return _BK.sub(lambda m: m.group(0) if m.group(1) else 'Beastkin'+m.group(3),t) if isinstance(t,str) else [bk(x) for x in t] if isinstance(t,list) else t
R='/Game/WildsparkPocket/'; BPP=R+'Blueprints/'
M='`KismetMathLibrary.'; ST='`KismetStringLibrary.'; AR='`KismetArrayLibrary.'
def C(n): return '`%s%s.%s_C`'%(BPP,n,n)
def v(n): return '(`self.%s`)'%n
def s(n,x): return '(set `self.%s` %s)'%(n,x)
def ag(a,i): return f'({AR}Array_Get` {v(a) if a[0]!="(" else a} {i})'
def aset(a,i,x): return f'({AR}Array_Set` {v(a)} {i} {x} true)'
def add(a,x): return f'({AR}Array_Add` {v(a)} {x})'
def clr(a): return f'({AR}Array_Clear` {v(a)})'
def ln(a): return f'({AR}Array_Length` {v(a) if a[0] not in "(_" else a})'
def cat(*x):
    r=x[-1]
    for a in reversed(x[:-1]): r=f'({ST}Concat_StrStr` {a} {r})'
    return r
def st(x): return f'({ST}Conv_IntToString` {x})'
def fl(x): return f'({M}Conv_IntToDouble` {x})'
def tr(x): return f'({M}FTrunc` {x})'
def sel(i,vals,t='Integer'):
    if t=='String': vals=['"%s"'%x for x in vals]
    if t=='Str': t='String'
    if t=='Float': vals=[float(x) for x in vals]
    return f'(select `int` {i} '+' '.join(f':`{k}` {x}' for k,x in enumerate(vals))+f' :!type "{t}")'
def si(a,b,c): return f'({M}SelectInt` {a} {b} {c})'
def sf(a,b,c): return f'({M}SelectFloat` {a} {b} {c})'
def ss(a,b,c): return f'({M}SelectString` {a} {b} {c})'
def mod(a,b): return f'({M}Percent_IntInt` {a} {b})'
def div(a,b): return f'({M}Divide_IntInt` {a} {b})'
def mx(a,b): return f'({M}FMax` {a} {b})'
def mn(a,b): return f'({M}FMin` {a} {b})'
def sin(x): return f'({M}Sin` {x})'
FXN={'S_Hit':'FX_Tick','S_Empty':'FX_Nope','S_Perk':'FX_Perk','S_Catch':'FX_Catch','S_Fire':'FX_Fire','S_Throw':'FX_Scratch','S_Hurt':'FX_Hurt'}
AR_=[1, 2, 4, 3, 3, 18, 1, 2, 10, 13, 14, 15, 17, 11, 12, 5, 5, 5, 5, 5, 5]+[1,11,19,1,12]+[3]*7+[4]*10   # each place's song
SONGS=['Title','Trail','City','Soul','Jazz','Cave','Fight','Rival','Dojo','Boss','Salt Air','Fireflies','Snow Day','Glass Sands','Low Gravity','High Score','Poker Face','Paper Lanterns','Hydrant Season','Last Train Home','Ring Out','Heavy Hitter','Fists and Flowers','Last Stand']
SFILE=['Title','Trail','City','Soul','Jazz','Cave','Fight','Rival','Dojo','Boss','Voyage','Fireflies','Snow','Dunes','Moonwalk','Arcade','Cards','Pagoda','Block','Train','Ring','Heavy','Fists','Stand']
BATS=[6,7,20,21,22,8,9,23]; WALKS=[i_ for i_ in range(20) if i_ not in (6,7,8,9)]                 # songs for fights, songs for everywhere else
JAMS=[0]+[i_+1 if i_<10 else i_+3 for i_ in WALKS]+[11]                                           # rows 0-17 of the player, as the saved number
MROWS=['Auto (fits each place)']+[SONGS[i_] for i_ in WALKS]+['Shuffle','Auto (fits each fight)']+[SONGS[i_] for i_ in BATS]+['Shuffle battles','Paste a link','Open playlist','Back']
MLINES=[(-1,'EVERYWHERE')]+list(enumerate(MROWS))[:18]+[(-1,'BATTLE MUSIC')]+list(enumerate(MROWS))[18:28]+[(-1,'YOUR PLAYLIST')]+list(enumerate(MROWS))[28:]   # what the list shows, headings included
MAT=[next(l_ for l_,(r_,_) in enumerate(MLINES) if r_==q_) for q_ in range(31)]; assert len(MROWS)==31 and len(MLINES)==34
def snd(n,vol=.6,p=1.0): n=FXN.get(n,n); return f'(`GameplayStatics.PlaySound2D` "/Game/WildsparkPocket/Audio/{n}.{n}" {vol} {p})'
def orr(x): 
    r=x[0]
    for a in x[1:]: r=f'(or {r} {a})'
    return r
NM=['Drumlo','Quillop','Skelter','Vesperoo','Monolo']; EL=['Rhythm','Stone','Shard','Moon','Thorn','Tide','Ember','Gale','Frost','Neon']; ELEM=[0,4,2,3,1]
MV=[['Bonk','Big Beat','Drumroll'],['Prod','Quill Volley','Sap Sip'],['Scuttle','Shard Spit','Amber Rush'],['Flutter','Crescent Cut','Dream Sip'],['Shove','Boulder Drop','Summit Slam']]
POW=[10,13,18, 10,13,10, 10,13,17, 10,13,10, 11,14,19]; ACC=[1,.92,.68, 1,.92,.95, 1,.92,.74, 1,.92,.95, 1,.92,.7]
CTX='self'
def tab(n,i): return ag(n,i) if CTX=='self' else pa(n,i)
def name(x): return tab('Names',x)
def mhp(sp,l): return f"(+ (+ 14 {tab('HPB',sp)}) (* {l} {tab('HPG',sp)}))"
GATE=12; ALL=257
def lastmv():
    m=ag('MvMem',ag('PSpecies',0)); return si(m,0,f"(and (== {v('MvOff')} 0) (< {m} {nk(ag('PLevel',0))}))")
def meal(i,lv): return sel(i,[0,f'(+ 60 (* 40 {lv}))',80,60,5,40,90,120])
AREA0='(== (`self.Area`) 0)'; WALK='.gpavscef>'
def mi(sp,m): return tab('SkillT',f"(+ (* {sp} 9) {m})")
SKL=[1,1,1,8,13,18,24,30,38]
def nk(l): return '(+ 3 (+ (+ (+ '+si(1,0,f'(>= {l} 8)')+' '+si(1,0,f'(>= {l} 13)')+') (+ '+si(1,0,f'(>= {l} 18)')+' '+si(1,0,f'(>= {l} 24)')+')) (+ '+si(1,0,f'(>= {l} 30)')+' '+si(1,0,f'(>= {l} 38)')+')))'
def move(sp,m): return tab('MoveN',mi(sp,m))
def need(l): return f'(+ 30 (* 24 {l}))'
sol=json.load(open('pocket/solid.json')).translate(str.maketrans('GHM','xhm'))
city=json.load(open('pocket/solid_city.json'))
def tile(x,y): return f'({ST}GetSubstring` {v("Sol")} (+ (* {y} 64) {x}) 1)'
def push(t,fx=0): return f'(`self.Push` {t} {fx})'
def say(*t,who=0): return '\n'.join(['(`self.ClearQueue`)',s('TalkTo',who)]+[push('"%s"'%x if x[0]!='(' else x) for x in t]+[s('Mode',3),'(`self.NextEvent`)'])
PC='(bind _pc (`GameplayStatics.GetPlayerController` 0))'
PAD={'S':'DPad_Down LeftStick_Down','W':'DPad_Up LeftStick_Up','D':'DPad_Right LeftStick_Right','A':'DPad_Left LeftStick_Left','E':'FaceButton_Bottom','X':'FaceButton_Right','Tab':'Special_Right','R':'FaceButton_Top','LeftShift':'RightTrigger FaceButton_Left'}
def gp(k): return list(k)+[f'Gamepad_{y}' for x in k for y in PAD.get(x,'').split()]+(['Android_Back'] if 'X' in k else [])
KEYL=[('W','W'),('S','S'),('A','A'),('D','D'),('E','E'),('X','X'),('Tab','Tab'),('R','R'),('LeftShift','Shift'),
 ('Up','Up'),('Down','Down'),('Left','Left'),('Right','Right'),('Enter','Enter'),('SpaceBar','Space'),('Z','Z'),('BackSpace','Bksp'),('M','M'),('P','P'),('RightShift','RShift'),
 *[(c_,c_) for c_ in 'BCFGHIJKLNOQTUVY'],*[(n_,str(i_)) for i_,n_ in enumerate('Zero One Two Three Four Five Six Seven Eight Nine'.split())],
 *[('NumPad'+n_,'Num%d'%i_) for i_,n_ in enumerate('Zero One Two Three Four Five Six Seven Eight Nine'.split())],('Add','Num+'),('Subtract','Num-'),('Multiply','Num*'),('Divide','Num/'),('Decimal','Num.'),
 ('LeftControl','Ctrl'),('RightControl','RCtrl'),('LeftAlt','Alt'),('RightAlt','RAlt'),('CapsLock','Caps'),('Insert','Ins'),('Delete','Del'),('Home','Home'),('End','End'),('PageUp','PgUp'),('PageDown','PgDn'),
 ('Comma',','),('Period','.'),('Slash','/'),('Semicolon',';'),('Apostrophe',"'"),('LeftBracket','['),('RightBracket',']'),('Hyphen','-'),('Equals','='),('Tilde','~')]
KEYI={k_:i_ for i_,(k_,_) in enumerate(KEYL)}; assert len(KEYI)==len(KEYL)
si_s=lambda a_: ss(ag('KNm',ag('KB',a_)),ag('KSh',ag('KB',a_)),f'(== {a_} 8)')   # the run hint has room for the full name
KACT={k_:i_ for i_,k_ in enumerate(('W','S','A','D','E','X','Tab','R','LeftShift'))}
KALT={'Up':0,'Down':1,'Left':2,'Right':3,'Enter':4,'SpaceBar':4,'Z':4,'BackSpace':5,'M':6,'P':6,'RightShift':8}
def kbd(fn_,k):
    # the key you chose, then the spare keys that still do this job, then the controller
    if k[0] not in KACT: return orr([f'(`PlayerController.{fn_}` _pc "{x}")' for x in gp(k)])
    a_=KACT[k[0]]; assert all(KALT[x]==a_ for x in k[1:]),k
    return orr([f"(`PlayerController.{fn_}` _pc {ag('KeyT',ag('KB',a_))})"]+[f'''(and (== {ag('KeyA',KEYI[x])} {a_}) (`PlayerController.{fn_}` _pc "{x}"))''' for x in k[1:]]+[f'(`PlayerController.{fn_}` _pc "{x}")' for x in gp(k) if x not in k])
def jp(*k): return kbd('WasInputKeyJustPressed',k)
def dn(*k): return kbd('IsInputKeyDown',k)
def wrap(cur,n,nav='NavY'): return s(cur,mod(f'(+ (+ {v(cur)} {v(nav)}) {n})',n))
def nx(d): return sel(d,[0,-1,1,0])
def ny(d): return sel(d,[1,0,0,-1])
ALIVE='AnyAlive'
HUM=f"(and (> {v('Duel')} 0) (or (<= {v('Duel')} 13) (and (>= {v('Duel')} 59) (<= {v('Duel')} 63))))"
def swap(i): return '\n'.join(f'({AR}Array_Swap` {v(a)} 0 {i})' for a in TEAM)
TRY=[2, 1, 3, 1, 3, 1, 2, 2, 1, 3, 1, 3, 2, 1]
TEAM=('PSpecies','PLevel','PXP','PHP','PNick'); REST=('SSpecies','SLevel','SXP','SHP','SNick')
def ln_(a): return f"({AR}Array_Length` {P(a)})"
def nn(i,a='P'): return ss(tab(a+'Nick',i),name(tab(a+'Species',i)),f'(!= {tab(a+"Nick",i)} "")')
KEYS="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 -'.!?"
PICKS=['Dewbit','Moonkit','Eelet']
def named(t): return f'({ST}Replace` {t} "@" {v("PlayerN")})'
MAPSHOP=["Items: go right","Items: Dot's Bodega","Items: far right"]+['Items: top street, '+d_ for d_ in ('right','left','far left','far left','right','left','left','far left','far left','far left')]
ITEMS=['Corner Wrap','Block Plate','Wake-up Tea']
ISH=['Corner Wrap','Block Plate','Wake-up Tea','Beast treats','Ginger brew','Moon Water']; ISP=[40,90,120,80,60,25]
MAGIC=['Combo Charm','Meteor Step','Prism Rain','Bramble Bloom','Starfall','Moon Water','Moonstone Ring','Star Amulet','Ember Locket','Lucky Clover','Gold Bell','Sage Scroll','Hush Bell','Dew Crystal','Swift Feather','Echo Shell']; MSP=[0,1,2,4,3,5]+[0]*10
MCP=[500,400,400,500,900,25, 800,1500,1200,1000,1400,1600,900,1100,700,1300]
def jrow(x): return sel(f'({M}Clamp` {x} 0 22)',[JAMS.index(k_) if k_ in JAMS else 29 if k_==12 else 0 for k_ in range(23)])
STRG=[' and '.join(EL[d_] for d_ in range(10) if _ch[10*a_+d_]==1) for a_ in range(10)] if '_ch' in globals() else []
MGN=['Thunder Chord','Meteor Step','Prism Rain','Starfall','Bramble Bloom','Mending Light']+[MAGIC[0]]+MAGIC[6:]
MGD=['A rolling chord of thunder. Open Magic in a battle to cast it.','Stone magic. A falling rock with your name on it.','Shard magic. Sharp light in seven colors.','Moon magic. Every star in reach, all at once.','Thorn magic. Flowers first, then thorns.','Warm light that heals you and your Beastkin in battle.','Open Spark in a battle and pick Combine. Two partners become one.',
 '10 more magic, for good.','Your spells hit harder.','You get hurt less in battle.','You catch wild Beastkins more often.','More Deth Dollars from every win.','Your Beastkins learn faster.','Wild Beastkins jump out half as often.','A win heals your team a little.','You walk and run faster.','Each win gives back more magic.']
VIZN=['Bars','Wave','Mirror','Blocks','Dots','Ring','Tape deck','Skyline','Off']
EGGN=lambda x: si(240,120,f'(>= {x} 224)')
FR=lambda k,x,y,sz,c=None: spr('T_PocketFront',x,y,sz,sz,f"(/ {fl(mod(k,16))} 16.0)",f"(/ {fl(div(k,16))} 17.0)",1/16,1/17,c or W_)
BT=lambda k,own,fr,x,y,sz: spr('T_PocketBattlers',x,y,sz,sz,f"(/ {fl(f'(+ (+ {3*own} (* 6 {mod(k,5)})) {fr})')} 30.0)",f"(/ {fl(div(k,5))} 52.0)",1/30,1/52)
# a picture that fills any screen: mirrored at the sides, its first and last rows drawn out above and below
CUTB=lambda i: ' '.join(spr('T_PocketCut',x,y,384,h,(i%2)/2+(0 if d>0 else .5),((i//2)*216+v)/480,.5*d,vh/480)
    for y,h,v,vh in ((-150,151,.5,1),(215,160,214.5,1),(0,216,0,216)) for x,d in ((-383.5,-1),(383.5,-1),(0,1)))
# the burst of light is drawn larger around its middle instead
CUTS=lambda: spr('T_PocketCut',192-192*2.2,88-88*2.2,384*2.2,216*2.2,.5,216/480,.5,216/480)
LT=lambda a,b: c01(f"(/ (- (`local.T`) {float(a)}) {float(b-a)})")
GLW=lambda k: f"({M}MakeColor` {k} {k} {k} 1.0)"
EGG=lambda c,x,y,w: spr('T_PocketDaycare',x,y,w,w*1.125,f"(/ (+ 48.0 (* 32.0 {fl(c)})) 256.0)",4/64,32/256,36/64)
def relic(k): return f"(> {ag('Relic',k)} 0)"
HAPP=['Order, name or release the Beastkins with you.','Choose the weapon you carry.','See what is in your bag and share it with your team.','Your spells, charms and keepsakes, and what they do.','Trade places with Beastkins in storage.','Call a ride or paint it.','Change clothes, hair and extras.','Read your story so far.','Everything you know about Beastkins.','Travel between towns.']
NEST=('NSpecies','NLevel','NXP','NHP','NNick')
FIELDS=(*NEST,'MvMem','MvOff','EggW','EggS','EggC','EggH','Relic','BJam','ShSort','UpM','VizM','FlDone','CWin','WrenP','WrenT','WrenD','PadSet','TouchM','Trial','RideC','PNick','SNick','PlayerN','Opening','Charm','Bag','Jam','Link','Story','TimeMin','DayN','Treats','Calm','Theme','Area','Coins','Weapon','OwnW','Spells','Homes','Trophies','Found','Rides','Ruins','Beat','HMP',*('SSpecies','SLevel','SXP','SHP'),'Look','PSpecies','PLevel','PXP','PHP','Dex','PX','PY','Dir','Volume')
SLOTF=['WildsparkPocket','WildsparkPocket2','WildsparkPocket3']
def slotf(i): return sel(i,SLOTF,'String')
def tpcell(a,o,w): return f'({M}FFloor` (/ (- {a} {float(o)}) {float(w)}))'
def tpin(x0,x1,y0,y1): return f'(and (and (>= AtX {float(x0)}) (< AtX {float(x1)})) (and (>= AtY {float(y0)}) (< AtY {float(y1)})))'
def tprow(n,two='false'): return f'(`self.TapRow` {n} {two})'
def sv(n,o): return f'(`{BPP}BP_PocketSave.{n}` {o})'
VOL='(`GameplayStatics.SetSoundMixClassOverride` "/Game/Wildspark/Audio/SMX_Wildspark.SMX_Wildspark" "/Game/Wildspark/Audio/SC_Wildspark.SC_Wildspark" (`self.Volume`) 1.0 0.0 true)'
HD=json.load(open('pocket/heights.json')); _dx=json.load(open('pocket/dex.json')); _id=_dx['Names'].index
BD=json.load(open('pocket/bodega.json')); _k=lambda a,x,y:a*4096+y*64+x
_g=[list(HD['s3'][y*64:y*64+64]) for y in range(48)]
for y_,row_ in enumerate(BD['grid']): _g[12+y_][48:64]=list(row_)
HD['s3']=''.join(''.join(q_) for q_ in _g)
for x_,y_,i_ in BD['spots']: HD['spots'].append((3,x_,y_)); HD['D']['SKey'].append(_k(3,x_,y_)); HD['D']['SId'].append(i_)
for a_,x_,y_,t_ in ((1,39,10,(3,55,22,3)),(1,40,10,(3,55,22,3)),(3,55,23,(1,39,11,0)),(3,56,23,(1,40,11,0)),
    (0,41,34,(0,20,18,0)),(0,42,34,(0,21,18,0)),(0,20,17,(0,41,35,0)),(0,21,17,(0,42,35,0))):   # valley tunnel
    HD['warps'].append((a_,x_,y_)); HD['D']['WKey'].append(_k(a_,x_,y_))
    for n_,z_ in zip(('WA','WX','WY','WD'),t_): HD['D'][n_].append(z_)
city=city[:11*64+43]+'.'+city[11*64+44:]
def put(t,p,c): i=p[1]*64+p[0]; return t[:i]+c+t[i+1:]
RT=json.load(open('pocket/routes.json')); RM=json.load(open('pocket/rooms.json'))
# the cottage for sale moved next to the path
_o,_n2=_k(0,22,45),_k(0,20,40); assert _o in HD['D']['SKey']; HD['D']['SKey'][HD['D']['SKey'].index(_o)]=_n2
HD['spots']=[(0,20,40) if tuple(q_)==(0,22,45) else tuple(q_) for q_ in HD['spots']]
_c=0
for i_ in range(len(HD['D']['WKey'])):
    if (HD['D']['WA'][i_],HD['D']['WX'][i_],HD['D']['WY'][i_])==(0,22,46): HD['D']['WX'][i_]=20; HD['D']['WY'][i_]=41; _c+=1
assert _c==2,_c
def _wet(a_,t_,f_,box_):
    import subprocess
    p_=subprocess.run(['ffmpeg','-loglevel','error','-i','pocket/'+f_,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout; o_=list(t_); n_=0
    for y_ in range(48):
        for x_ in range(64):
            if o_[y_*64+x_]=='#' and any(b[0]<=x_<=b[1] and b[2]<=y_<=b[3] for b in box_):
                q_=[p_[((y_*16+v_)*1024+x_*16+u_)*4:][:3] for v_ in range(1,16,3) for u_ in range(1,16,3)]
                if sum(c_[2]>200 and c_[2]-c_[0]>70 and c_[1]>130 for c_ in q_)>=21: o_[y_*64+x_]='w'; n_+=1
    print('water',a_,n_); return ''.join(o_)
sol=_wet(0,sol,'T_PocketMap.png',((6,21,28,39),)); city=_wet(1,city,'T_PocketCity.png',((1,62,40,47),)); HD['s2']=_wet(2,HD['s2'],'T_PocketHeights.png',((42,54,27,36),))
SOLS=[sol,city,HD['s2'],HD['s3'],HD['s4']]+HD['towns']+HD['caves']+HD['ruins']+RT['sol']+RM['sol'][:7]
assert len(SOLS)==33
for a_,x_,y_ in HD['spots']: SOLS[a_]=put(SOLS[a_],(x_,y_),'@')
for a_,x_,y_ in HD['warps']: SOLS[a_]=put(SOLS[a_],(x_,y_),'>')
WEAPONS=[('Tin Sword',6,98,5,0,0),('Harbor Cutlass',8,95,5,300,0),('Comet Blade',14,78,3,1200,0),('Lantern Spear',10,96,2,600,0),('Petal Fan',9,100,4,500,0),('Drum Gauntlet',12,88,0,900,0),
 ('Pocket Popper',8,100,5,350,1),('Boombox Blaster',11,92,0,800,1),('Shardshot Rifle',13,86,2,1100,1),('Quake Cannon',17,68,1,1500,1),('Piston Edge',14,92,2,0,1),('Moonpetal Katana',16,94,3,0,0),
 ('Corner Popper',9,97,5,450,1),('Twin Tempo',10,95,0,700,1),('Stoop Scatter',14,80,5,1000,1),('Rowhouse Rifle',12,94,5,950,1),('Cassette Carbine',13,92,0,1300,1),('Longshore Repeater',13,95,1,1400,1),
 ('Skyline Scope',16,88,2,2200,1),('Subwoofer Mortar',18,70,3,2400,1),('Drumline Rotary',17,84,0,3000,1),('Dockyard Cannon',20,62,1,3200,1),('Neon Ray',18,90,3,4200,1),('Thunder Organ',21,85,0,6000,1),
 ('Curbside Axe',13,88,5,900,0),('Block Party Hammer',19,72,1,2600,0),('Twin Switchbacks',10,99,5,650,0),('Nightshift Scythe',17,86,3,2300,0),('Hydrant Mace',15,87,1,1600,0),('Pigeon Glaive',14,93,2,1500,0),
 ('Stoop Bow',9,98,5,420,2),('Clothesline Bow',12,95,4,1000,2),('Harbor Crossbow',16,88,1,1900,2),('Turntable Bow',15,92,0,1800,2),('Amber Longbow',18,88,2,2900,2),('Moonrise Bow',21,88,3,5500,2),
 ('Stoop Sweeper',11,97,7,750,0),('Deli Cleaver',16,90,5,1700,0),('Double Dutch',15,94,0,1900,0),('Express Halberd',20,82,1,3600,0),('Umbrella Bow',17,91,5,2400,2),('Rooftop Bow',19,90,9,3800,2),
 ('Soda Popper',12,96,5,1000,1),('Mixtape Marksman',18,90,0,3300,1),('Arcade Zapper',19,91,9,3900,1),('Fourth St Rocket',22,72,6,5200,1),('Snowball Stand',20,86,8,4400,1),('Gold Turnstile',24,86,1,9000,1),
 ('Skyline Saber',17,93,9,2500,0),('Ice Pop Mallet',19,82,8,2900,0),('Ember Nunchucks',16,95,6,2100,0),('Rose Rapier',20,94,4,4600,0),('Kite String Bow',18,94,7,3400,2),
 ('Bubble Blaster',14,97,5,1500,1),('Sparkler Pistol',15,95,6,1700,1),('Vinyl Launcher',20,84,0,4000,1),('Comet Cannon',23,80,3,7200,1),('Prism Railgun',25,88,2,11000,1)]
SPELLS=[('Thunder Chord',13,4),('Meteor Step',15,5),('Prism Rain',13,4),('Starfall',17,6),('Bramble Bloom',13,4),('Mending Light',0,5)]
RIVALS=[('Kojo',8,('Tapkit','Ploplet','Jinglet'),5,200),('Amara',11,('Burrbun','Bogbit','Clovup'),4,280),('Bram',14,('Cobblet','Shelldome','Grittor'),25,360),
 ('Nia',17,('Rushfin','Castaclam','Paddlemar'),1,450),('Rashad',20,('Amberat','Scorpane','Glasslink'),3,550),('Selah',23,('Moonlynx','Wispern','Mothrium'),31,650),('Dante',26,('Arialark','Vultitan','Pyrelark'),29,780),
 ('Imani',29,('Carillam','Boomvox','Echolossus'),7,900),('Tunde',32,('Briarwulf','Thistlord','Cloverelk'),24,1050),('Odessa',35,('Dewdrake','Glassaur','Cometaur'),9,1200),
 ('Zuri',40,('Quartzar','Scorpyre','Frostag'),34,2000),('Malik',44,('Moonarch','Duskrown','Lunafin'),27,2500),('Ife',48,('Wyrmajor','Mossolith','Vinylord'),11,4000)]
import random as _rn
CT="""Pip|I found this cave first! Well, second.
Dex|Watch your head. And watch my team!
Lola|Petals blow in here every spring. My friends love it.
Remy|I came in to get out of the rain. That was a week ago.
Gus|These rocks hum if you listen. Listen to this!
Tasha|I dig for old coins. Beating hunters pays better.
Cass|The tide comes in at noon. Let us be quick.
Otis|I dropped my sandwich down here. I am in a bad mood.
Zeke|Hot enough for you? It is about to get hotter.
Nova|I polish crystals all day. My team sparkles too.
Mina|Shh. The moon shines through that crack at night.
Theo|I am not afraid of the dark. You should be.
Wren|The wind told me you were coming.
Kofi|I climbed up here with one shoe. I can beat you with none.
Bea|Say something! The echo makes it a party.
Marcus|My voice came back louder. So will my team.
Fern|Mind the thorns. Actually, do not. I like an easy win.
Silas|I have been lost for days, and I have never felt better.
Yuki|Cold hands, warm heart, strong monsters.
Bjorn|I wrestle icicles before breakfast.
Dee|The bass is so deep in here that the floor dances.
Rico|Two turntables and a cave. Best studio in the world.
Petra|Deeper means stronger. Everyone knows that.
Hank|I carved my name on that wall. Next I carve yours under it.
Sol|Is that water? No. Just you. Fine, fight me.
Amira|Half of what you see in here is not real. My team is.
Gale|The roots drink clouds up here. Isn't that something?
Ines|You climbed all this way for me? Sweet. Now lose.
Moss|The mushrooms keep score. I am up nine to nothing.
Juno Rae|One last light before the dark. Show me yours.""".split('\n')
def _team(k,L):
    q=_rn.Random(k*31+5); st_=2 if L>=26 else 1 if L>=14 else 0; return tuple(_dx['Names'][5+3*f_+st_] for f_ in q.sample(range(73),3))
for k,l in enumerate(CT):
    n_,_=l.split('|'); L=HD['clv'][k//2]+k%2; RIVALS.append((n_,L,_team(k,L),(k*7+6)%24,60+L*14))
RIVALS.append(('Pops',50,('Mossolith','Moonarch','Cometaur'),23,10000))
_ln=['']*13+[l.split('|')[1] for l in CT]+['So you made it, kid. I left you Drumlo and a jacket, and look at you now. One real battle, right here. Show your old man what you learned!']
_trow=[12,13,14,18,19,20,21,22,23,24,15,16,17]+[26+(k*5)%14 for k in range(30)]+[25]
npc=[(30,39,1,0),(18,30,2,0),(43,17,3,0),(52,15,4,3),(29,24,5,1),(36,38,6,1),(12,25,7,1),(39,16,8,3),(23,16,9,3),(55,4,10,3),(7,16,11,3)]+[((q_%4)*16+8,(q_//4)*12+5,w_,a_) for a_,q_,w_ in [(4,i,12+i) for i in range(3)]+[(3,10+i,15+i) for i in range(3)]+[(4,3+i,18+i) for i in range(7)]]
npc+=[(x,y,_trow[q_],a) for a,x,y,q_ in sorted(HD['trn'],key=lambda t:t[3])]+[(x,y,26+(j*3+1)%14,a) for j,(a,x,y,_) in enumerate(HD['npcs'])]
assert len(npc)==24+31+20
TLINE=['Everything here has a beat. Even the wells go boom.','Two caves up the hill. The left one shakes when it is happy.','We throw petals at everyone. You will find some in your shoes tonight.','Amara trains at sunrise. Bring something with Rhythm.','My great-grandmother stacked half this town by hand.','Granite Deep is no joke. Heal up before you go in.','If you own a boat, you can sail right off our beach!','Nia says the sea is the only trainer who never loses.','Drink water. Then drink more water.','The old ruins outside town move when nobody is looking.',
'The moon never really sets here. We nap a lot.','Those stone doors? Somebody very old left a puzzle behind each one.','You can see the whole world from up here. Mind the edge.','A plane of your own costs a lot, but the sky is free after that.','HELLO! Sorry. You get used to shouting.','The big bell rings when somebody wins at the dojo. It has been quiet.','Everything grows here. Do not stand still too long.','Mosslight Cave glows brighter than any lantern.','Cold? This is summer!','Odessa has never lost on a snowy day. It is always snowy.']
# name, level, team, area, look, first words, words after losing.  Crews 0-6 Goldspire, 7-13 Bureau, then the five leaders
VIL=[('Broker Finch',6,('Tapkit','Glasska','Dunelet'),0,40,'Goldspire Holdings. We are buying this valley, and every beast on it. Sign here, or lose here.','Fine, keep your valley. The tower in Lanternport will hear about this.'),
 ('Closer Dana',9,('Curblet','Neonit','Amblet'),1,41,'Nice block. Shame about the rent. Goldspire owns the air over these steps now, and you are breathing it.','I am a professional. I will cry in the car.'),
 ('Broker Lyle',12,('Jinglet','Scorplit','Kindlit'),6,40,'Beast in a bottle. Nine ninety-nine. That little one behind you would sell very well.','You just cost me a bonus.'),
 ('Closer Bree',18,('Quartzal','Embeetle','Prismane'),8,41,'This beach is a Goldspire Premium Experience. Beasts cost extra. So do you.','Refund denied. By you, I guess.'),
 ('Broker Wes',24,('Glasslink','Duskwing','Neonova'),10,40,'The moon is under contract. We are just waiting on the paperwork.','Do not tell Ms. Vault that I lost to a kid in a jacket.'),
 ('Closer Tori',30,('Quartzar','Pyrelark','Neonarch'),12,41,'I closed three villages before lunch. You are my two o\'clock.','Cancel my three o\'clock.'),
 ('Broker Nash',36,('Glassaur','Scorpyre','Prismajest'),14,40,'Goldspire sells snow now. This is our snow. You are standing in our snow.','It was never our snow, was it?'),
 ('Officer Crow',8,('Brickit','Cragling','Runelet'),1,42,'Bureau of Quiet Streets. That beast is unlicensed, loud, and looking at me. Hand it over.','I will need you to sign a form that says this never happened.'),
 ('Officer Pratt',10,('Pebbin','Armadot','Cobblet'),5,43,'Drums after sundown carry a fine. So do drums before sundown.','Between us? The drums are nice.'),
 ('Officer Dunn',16,('Bricklor','Runeward','Cragram'),7,42,'Every stone in this town has been counted. Now we count the beasts. Step aside.','I lost count.'),
 ('Officer Reese',22,('Rumblox','Armadrum','Geodillo'),9,43,'No beasts without papers. No papers without a fee. No, I cannot say who gets the fee.','You did not hear this from me, but the trucks all drive to Goldspire.'),
 ('Officer Vick',28,('Rumbleton','Armadome','Cragtitan'),11,42,'The sky is closed by order of the Bureau. Please walk down.','The sky is... open. Move along.'),
 ('Officer Hale',34,('Runarch','Geodread','Mosshulk'),13,43,'This forest failed inspection. It is being shut down.','I grew up in this forest. What am I doing?'),
 ('Officer Bly',14,('Cobblet','Shelldome','Grittor'),2,42,'Stay behind the line. There is no line? There is now.','All right, all right. No line.'),
 ('Lenora Vault',28,('Glassaur','Neonarch','Duskrown'),3,44,'Lenora Vault, head of acquisitions. I have bought better hunters than you before breakfast.','Lenora Vault. Somebody has left a photo of a cat.'),
 ('Sterling Crane',34,('Prismajest','Ambermane','Vinylord'),3,45,'Sterling Crane. I own this tower. Beasts are just product with feelings. Shall we close this deal?','Sterling Crane. The gold leaf is already coming off the desk.'),
 ('Inspector Marsh',31,('Brickadon','Runarch','Rumbleton'),3,43,'Inspector Marsh. Those cages are for public safety. Your safety is next.','Inspector Marsh. The flowers are lined up exactly straight.'),
 ('Director Holt',38,('Mossolith','Cragtitan','Geodread'),3,46,'Quiet streets are safe streets. No music, no crowds, no beasts. I will have order, hunter.','Director Holt. A trumpet mouthpiece sits among the flowers.'),
 ('The Chairwoman',46,('Wyrmajor','Moonarch','Neonarch'),3,47,'The Bureau takes the beasts. Goldspire sells them back. One hand feeds the other, dear, and both hands are mine.','Odelia Gray. From down here you can just hear the street singing.')]
VJ=lambda j:45+j
VSTAND={14:(5,30),15:(7,29),16:(21,30),17:(55,29),18:(55,43)}         # the leaders wait in their own rooms
VD=json.load(open('pocket/villains.json'))
def cell(a_,x_,y_,c_): SOLS[a_]=put(SOLS[a_],(x_,y_),c_)
DOCK={int(k_):v_ for k_,v_ in json.load(open('pocket/docks.json')).items()}
def spot(a_,x_,y_,i_): cell(a_,x_,y_,'@'); HD['D']['SKey'].append(_k(a_,x_,y_)); HD['D']['SId'].append(i_)
for a_,x_ in DOCK.items():
    b_=45 if a_==1 else 47                                     # the water in front of the pier; the boat lies to its right
    if a_ in (2,5,6,7,9,11,12,14):
        for c_ in range(2,62): cell(a_,c_,46,'w'); cell(a_,c_,47,'w')
    elif a_!=1:
        for c_ in range(1,63): cell(a_,c_,47,'w')
    if a_!=1:
        for c_ in range(x_,x_+4):
            for r_ in range(44 if a_==2 else 42,47): cell(a_,c_,r_,'.')
        spot(a_,*((28,44) if a_==2 else (x_-1,42)),646)
    for c_ in range(x_,x_+4): spot(a_,c_,b_,645)
    for r_ in ((b_-1,) if a_ in (2,5,6,7,9,11,12,14) else (b_-2,b_-1)): spot(a_,x_+4,r_,645)
DKX=[0]*13; DKY=[0]*13
for a_,x_ in DOCK.items(): k_=a_ if a_<3 else a_-2; DKX[k_]=x_+1; DKY[k_]=44 if a_==1 else 46
for r_,g_ in VD['grid'].items():
    X_,Y_=int(r_)%4*16,int(r_)//4*12
    for y_ in range(12):
        for x_ in range(16): assert SOLS[3][(Y_+y_)*64+X_+x_]=='#'; cell(3,X_+x_,Y_+y_,g_[y_][x_])
for x_,y_,i_ in VD['spots']: spot(3,x_,y_,i_)
for x0_,x1_,y0_,y1_ in ((22,26,4,10),(54,60,29,34)):
    for y_ in range(y0_,y1_+1):
        for x_ in range(x0_,x1_+1): cell(1,x_,y_,'#')
spot(1,24,10,434); spot(1,57,34,435)
for x_,t_ in ((7,(1,24,11,0)),(8,(1,24,11,0)),(23,(1,57,35,0)),(24,(1,57,35,0))):
    HD['D']['WKey'].append(_k(3,x_,35)); [HD['D'][n_].append(z_) for n_,z_ in zip(('WA','WX','WY','WD'),t_)]
for x_ in (55,56): HD['D']['WKey'].append(_k(3,x_,47)); [HD['D'][n_].append(z_) for n_,z_ in zip(('WA','WX','WY','WD'),(3,13,29,0))]
_keys=[(k_//4096,k_%64,k_%4096//64) for q_ in('SKey','WKey') for k_ in HD['D'][q_]]
for j_,v_ in enumerate(VIL):
    a_=v_[3]
    if j_ in (15,17): a_=31
    if j_ in VSTAND: x_,y_=VSTAND[j_]
    else:                                   # a street corner near the way in, with room to walk around
        hx_,hy_=next((w[2],w[3]) for w in HD['wp'] if w[1]==a_)
        near=[(n[0],n[1]) for n in npc if n[3]==a_]+[(q[1],q[2]) for q in _keys if q[0]==a_]
        ok_=[(abs(x-hx_)+abs(y-hy_),x,y) for y in range(4,44) for x in range(4,60) if all(SOLS[a_][(y+q)*64+x+p]=='.' for q in(-1,0,1,2) for p in(-2,-1,0,1,2)) and all(max(abs(x-p),abs(y-q))>=4 for p,q in near) and 5<=abs(x-hx_)+abs(y-hy_)]
        _,x_,y_=min(ok_)
    assert SOLS[a_][y_*64+x_]=='.',(j_,x_,y_); spot(a_,x_,y_,440+j_); npc.append((x_,y_,v_[4],a_)); _trow.append(v_[4])
    RIVALS.append((v_[0],v_[1],v_[2],{14:26,15:34,16:28,17:14,18:22}.get(j_,0),(120+v_[1]*25) if j_<14 else (2500,4000,2500,5000,15000)[j_-14])); _ln.append('')
    print('villain',j_,v_[0],a_,x_,y_)
spot(3,3,27,600); spot(3,19,27,605)
def warp(a_,x_,y_,b_,u_,w_,d_):
    cell(a_,x_,y_,'>')
    k_=_k(a_,x_,y_)
    while k_ in HD['D']['SKey']: q_=HD['D']['SKey'].index(k_); del HD['D']['SKey'][q_]; del HD['D']['SId'][q_]
    assert k_ not in HD['D']['WKey'],(a_,x_,y_); HD['D']['WKey'].append(k_)
    for n_,z_ in zip(('WA','WX','WY','WD'),(b_,u_,w_,d_)): HD['D'][n_].append(z_)
for x_,y_ in RM['open']: cell(1,x_,y_,'.')
EST=json.load(open('pocket/estates.json'))
for a_,x_,yb_,k_,g_ in EST:
    for u_ in range(6):
        for w_ in range(4): cell(a_,x_+u_,yb_-w_,'#')
_in={(a_,t_[0]-2,y_) for a_,t_,y_ in RM['doors'] if t_}|{(o_[1],o_[2],o_[3]) for o_ in RM['own']}; _shut=[e_ for e_ in EST if tuple(e_[:3]) not in _in]; assert len(_shut)==1,_shut
for a_,x_,yb_,_,_ in _shut: spot(a_,x_+2,yb_,647); spot(a_,x_+3,yb_,647)
for x_ in (35,36): spot(0,x_,41,9)                              # the open-air realty stand in Springhollow
for k_ in (5,6):                                                 # the Lotus Heights ride shop has a real room now, not a counter on the street
    i_=HD['D']['SKey'].index(_k(2,k_,21)); assert HD['D']['SId'][i_]==31; del HD['D']['SKey'][i_],HD['D']['SId'][i_]
RM['warps']=[w_ for w_ in RM['warps'] if (w_[0],w_[1],w_[2])!=(1,14,35)]; spot(1,14,35,9)   # the Lanternport realty office
for w_ in RM['warps']:
    if 4 not in (w_[0],w_[3]): warp(*w_)
for a_,x_,y_,i_ in RM['spots']:
    if a_!=4: spot(a_,x_,y_,i_)
HL=json.load(open('pocket/halls.json')); SOLS+=HL['sol']; assert len(SOLS)==43
FLR=json.load(open('pocket/floors.json')); XT=json.load(open('pocket/extras.json')); _cell=lambda i_:(33+i_//4,i_%2*32,i_%4//2*24)
_hall=lambda d_:(33+d_//4,d_%2*32,d_%4//2*24)
for k_ in [k_ for k_ in HD['D']['SKey'] if k_//4096==4]:
    q_=HD['D']['SKey'].index(k_); i_=HD['D']['SId'][q_]; del HD['D']['SKey'][q_],HD['D']['SId'][q_]
    b_,cx_,cy_=_hall(k_%4096//64//12*4+k_%64//16); spot(b_,cx_+15,cy_+5,i_); spot(b_,cx_+23,cy_+22,640); spot(b_,cx_+8,cy_+22,641)
for k_,n_ in enumerate(npc):
    if n_[3]==4: b_,cx_,cy_=_hall(n_[1]//12*4+n_[0]//16); npc[k_]=(cx_+15,cy_+5,n_[2],b_)
for q_ in range(len(HD['D']['WKey'])):
    if HD['D']['WA'][q_]==4: b_,cx_,cy_=_hall(HD['D']['WY'][q_]//12*4+HD['D']['WX'][q_]//16); HD['D']['WA'][q_],HD['D']['WX'][q_],HD['D']['WY'][q_]=b_,cx_+15,cy_+22
    k_=HD['D']['WKey'][q_]
    if k_//4096==4: x_,y_=k_%64,k_%4096//64; b_,cx_,cy_=_hall(y_//12*4+x_//16); HD['D']['WKey'][q_]=_k(b_,cx_+(15 if x_%16==7 else 16),cy_+23)
# every dojo is a stack of floors now: town door, floor 1, stairs ... and the leader's hall on top
_idx=lambda a_,x_,y_:4*(a_-33)+2*(y_//24)+x_//32
_town={}
for q_ in range(len(HD['D']['WKey'])):
    k_=HD['D']['WKey'][q_]; a_=k_//4096
    if 33<=a_<36:
        d_=_idx(a_,k_%64,k_%4096//64); _town[d_]=tuple(HD['D'][n_][q_] for n_ in ('WA','WX','WY','WD')); b_,cx_,cy_=_cell(FLR['order'][d_][-2])
        for n_,z_ in zip(('WA','WX','WY','WD'),(b_,cx_+15,cy_+4,0)): HD['D'][n_][q_]=z_
    elif 33<=HD['D']['WA'][q_]<36:
        b_,cx_,cy_=_cell(FLR['order'][_idx(HD['D']['WA'][q_],HD['D']['WX'][q_],HD['D']['WY'][q_])][0]); HD['D']['WA'][q_],HD['D']['WX'][q_],HD['D']['WY'][q_]=b_,cx_+15,cy_+22
assert len(_town)==10,_town
FLD,FLK,FLN=[0]*40,[0]*40,[0]*40
for d_,o_ in enumerate(FLR['order']):
    for j_,i_ in enumerate(o_):
        FLD[i_]=d_; FLK[i_]=int(FLR['rooms'][i_][1]==1); FLN[i_]=j_+1
        if j_==len(o_)-1: continue
        a_,cx_,cy_=_cell(i_); up_,ux_,uy_=_cell(o_[j_+1])
        for x_ in (15,16):
            warp(a_,cx_+x_,cy_+3,up_,ux_+15,uy_+22,3)
            if j_: pa_,px_,py_=_cell(o_[j_-1]); warp(a_,cx_+x_,cy_+23,pa_,px_+15,py_+4,0)
            else: warp(a_,cx_+x_,cy_+23,*_town[d_])
        spot(a_,cx_+23,cy_+22,640); spot(a_,cx_+8,cy_+22,641)
assert not [1 for q_ in HD['D']['WA'] if q_==4] and not [1 for q_ in ('SKey','WKey') for k_ in HD['D'][q_] if k_//4096==4] and not [n_ for n_ in npc if n_[3]==4]
SOLS[4]=RM['sol'][7]
for w_ in RM['warps']:
    if 4 in (w_[0],w_[3]): warp(*w_)
for a_,x_,y_,i_ in RM['spots']:
    if a_==4: spot(a_,x_,y_,i_)
# one road from Springhollow through all ten towns.  Route i leads into town i
for i_ in range(10):
    ra_,ry_=21+i_//2,24*(i_%2)
    for j_ in range(3):
        for x_ in (0,1): cell(5+i_,x_,23+j_,'.')
        if i_<9:
            for x_ in (62,63): cell(5+i_,x_,23+j_,'.')
    for j_ in range(3):
        y_=ry_+11+j_
        if i_==0: warp(ra_,0,y_,0,62,24+min(j_,1),1)
        else: warp(ra_,0,y_,4+i_,62,23+j_,1); warp(4+i_,63,23+j_,ra_,1,y_,2)
        warp(ra_,63,y_,5+i_,1,23+j_,2); warp(5+i_,0,23+j_,ra_,62,y_,1)
for j_ in (0,1): warp(0,63,24+j_,21,1,12+j_,2)
RTN=['Old Mill Road','Blossom Mile','Quarry Pass','Reedbank Trail','Cinder Flats','Moonlit Lane','High Cloud Pass','Bell Hollow','Briar Path','Snowline Trail']
RTH="""Juke|I walk this road with a radio on my shoulder. Nobody has beaten me before the song ends.|Song is over. Good set!
Peony|Fresh air, soft grass, and a good fight. What else is a morning for?|I will pick some flowers and think about that.
Rusty|I fix carts. I also break winning streaks.|Well. That one was not fixable.
Clem|My grandmother walks this road twice a day. She told me to toughen up.|Do not tell my grandmother.
Shaw Lee|Every rock in this pass has a name. Mine is Victory.|I am renaming the rock.
Delphine|I came to sketch the cliffs. I will sketch your face when you lose.|I will draw you with your arms up, then.
Barney|The fish are not biting, so I am bored. Your turn!|Back to the fish.
Isla|I raced the river here and won. You are next.|You and the river, then.
Ash|This heat makes champions. Or sunburn. Let us find out.|Sunburn. It was sunburn.
Safi|Sand gets everywhere, even into my best plans.|There is sand in my pride now.
Lumen|I only battle by moonlight. It is always moonlight here.|You shine pretty bright yourself.
Orla|Hush. My team is napping. All right, now they are awake.|Back to sleep, everyone.
Skye|One wrong step up here and you fly. I like those odds.|I felt that one in my boots.
Cass Lin|The clouds are my crowd. Give them a show!|They loved you.
Benji|DING! That was the bell for round one!|Ding. That was the other bell.
Opaline|I tune bells. I can hear that your lead beast is nervous.|My ear must be off today.
Hollis|Mind the briars. They are on my side.|Traitor briars.
Marigold|I have been waiting behind this hedge for an hour!|Worth it. My leg is asleep, though.
Anders|Snow in my beard, fire in my team!|Just snow, then.
Frida|The last town is right there. You only have to get past me.|Go on. It is warm at the inn.""".split('\n')
assert len(RTH)==20
RTP,RTA=[],[]; RTB=[6,9,12,15,18,21,24,27,30,33]
_oc={(n_[3],n_[0],n_[1]) for n_ in npc}
assert len(npc)==94,len(npc)
for k_,l_ in enumerate(RTH):
    i_=k_//2; n_,p_,a2_=l_.split('|'); x_,y_=RT['sp'][i_]['t%d'%(k_%2)]; L_=RTB[i_]+1+2*(k_%2); a_=21+i_//2; y_+=24*(i_%2)
    row_=26+(k_*5+2)%14; spot(a_,x_,y_,300+k_); npc.append((x_,y_,row_,a_)); _trow.append(row_); _ln.append(''); RTP.append(p_); RTA.append(a2_)
    RIVALS.append((n_,L_,_team(k_+50,L_),(k_*5+3)%36,60+L_*15))
RTS=[]; RTD=['Springhollow']+HD['town']
for i_ in range(10):
    a_=21+i_//2; o_=24*(i_%2); q_=RT['sp'][i_]
    for j_ in (0,1): spot(a_,q_['s%d'%j_][0],q_['s%d'%j_][1]+o_,320+2*i_+j_)
    RTS+=[f"{RTN[i_].upper()}: {RTD[i_]} west, {RTD[i_+1]} east. Wild levels {RTB[i_]} to {RTB[i_]+3}."]*2
    spot(a_,q_['c'][0],q_['c'][1]+o_,340+i_)
# residents of homes, shop staff and customers
PL=[]; WAN=[int(55<=k_<75) for k_ in range(len(npc))]; KID=[0]*len(npc)
assert len(npc)==114
def person(a_,x_,y_,row_,line_,wan_,kid_):
    global PL
    if line_: assert SOLS[a_][y_*64+x_] in '.@',(a_,x_,y_); spot(a_,x_,y_,1000+len(PL))
    npc.append((x_,y_,row_,a_)); PL.append(line_); WAN.append(wan_ if line_ else 0); KID.append(kid_)
for p_ in RM['people']: person(*p_)
_cl=['Just looking. Everything in here is shinier than me.','I am saving up. Another ten battles, maybe twenty.','My cousin owns one of these. I have to get a better one.','Do they do layaway?','I have been in line since lunch.','This place has the best air conditioning in the city.','I asked for the small one. They only had enormous.','The nurse says I can walk it off. So I am walking.','Whatever you buy, keep the receipt.','I like to come in and say hello to everyone.']
_ci=0
for c_,row_ in ((3,49),(4,54),(5,58),(6,62),(7,66)):
    X_,Y_=c_%4*16,c_//4*12; n_=0
    for lx_,ly_ in ((3,8),(12,8),(2,8),(13,8),(10,9),(5,9),(9,10),(3,6),(12,6)):
        if n_<2 and SOLS[3][(Y_+ly_)*64+X_+lx_]=='.': person(3,X_+lx_,Y_+ly_,row_+n_,_cl[_ci],1,0); _ci+=1; n_+=1
    assert n_==2,c_
# students on the landings, and everybody who plays cards
_st="""The first floor is just to warm up. The boulders do not know that.
I have been stuck on floor two since Tuesday. Do not tell me the answer.
My teacher says a puzzle is a slow battle.
I push boulders all day. You should see my arms.
Kojo drums on the top floor. You can feel it in the stairs.
The flower pictures are the hardest. Everything is pink!
Breathe out when you push. That is the whole secret.
I came for one lesson. That was three years ago.
Look for the corner pieces first. Always the corners.
Shhh. I am meditating. All right, I am napping.
I dropped a piece on my toe once. It was the left corner.
When the picture is right, you hear the gate before you see it.
Some of these pieces are turned the wrong way on purpose. Rude.
The stairs are part of the training, they say.
I do not fight. I just like the floor.
Nobody remembers who painted these. They repaint themselves, if you ask me.
Selah walks up here in the dark. On purpose!
If you cannot find the next push, walk once around the room.
One more floor after this. Or two. I lose count.
A boulder in a corner is a boulder forever. Ring the bell.
Tunde grew the railing. Do not touch the railing.
This floor is harder than the last one. So are you, now.
The roof leaks where the wind comes in. We call it a feature.
I can hear the crowd upstairs. They are here for you.
You are nearly there. Drink some water.""".split('\n')
_rm=[i_ for i_ in range(12,37)]; assert len(_st)==25 and all(FLR['rooms'][i_] for i_ in _rm)
for l_,i_ in zip(_st,_rm): a_,cx_,cy_=_cell(i_); person(a_,cx_+(5 if i_%2 else 25),cy_+(5 if i_%3 else 7),26+(i_*5)%14,l_,0,0)
CPL=[('Mo','Kojo plays drums, I play cards. Same thing, really.'),('Clementine','Every petal is a card somebody lost to me.'),('Old Burl','Stone beats most things. Patience beats stone.'),('Marina','The tide goes out with your best card in it.'),('Zahir','I keep my good cards warm.'),
 ('Luz','I can read your cards by moonlight. Kidding. Mostly.'),('Pip Wick','Fast hands! Watch the fast hands!'),('Big Dee','I SHUFFLE LOUD!'),('Nettle','Careful. My deck has thorns.'),('Sable','Last dojo, last table. Nobody leaves with my lucky card.'),
 ('Grandpa Lou','I played this on these very steps before your parents were born.'),('Ticket','Loser buys the quarter juice.'),('Rowan','Cards travel light. So do I.'),('Auntie Bloom','Sit down, baby. Let me teach you something.'),('Captain Reef','I won this hat in a card game. And the boat.'),
 ('Vesper','The moon deals, and I only hold the cards.'),('Gong Gil','One card. One gong. One winner.'),('Frostine','My hands are cold, but my cards are hot.'),('Dusty','Long road, short game. Want in?'),('Silk','I only play champions. Lucky for you, I am bored.')]
CTR=[0,1,2,3,4,5,6,7,8,9, 0,1,2,3,4,6,7,9,5,8]; CNP=[]
_near={0:(31,41),1:(32,24),7:(39,24),6:(39,24),8:(29,24),10:(29,24),12:(35,24),14:(35,24),23:(23,14),2:(31,24)}
_ar=[0,1,7,6,8,10,12,14,23,2]
for k_ in range(20):
    if k_<10: a_,cx_,cy_=_cell(FLR['order'][k_][0]); x_,y_=cx_+20,cy_+5
    else:
        a_=_ar[k_-10]; hx_,hy_=_near[a_]
        near=[(n[0],n[1]) for n in npc if n[3]==a_]+[(k2%64,k2%4096//64) for q_ in ('SKey','WKey') for k2 in HD['D'][q_] if k2//4096==a_]
        ok_=[(abs(x-hx_)+abs(y-hy_),x,y) for y in range(4,44) for x in range(4,60) if all(SOLS[a_][(y+q)*64+x+p]=='.' for q in (-1,0,1,2) for p in (-1,0,1)) and all(max(abs(x-p),abs(y-q))>=3 for p,q in near) and abs(x-hx_)+abs(y-hy_)>=5]
        _,x_,y_=min(ok_); print('card player',CPL[k_][0],a_,x_,y_)
    spot(a_,x_,y_,900+k_); npc.append((x_,y_,26+(k_*3+1)%14,a_)); WAN.append(0); KID.append(0); CNP.append(len(npc))
PSL=[HD['D']['SKey'].index(_k(n_[3],n_[0],n_[1])) if WAN[k_] else -1 for k_,n_ in enumerate(npc)]
assert len(RIVALS)==83
for a_,b_ in (('Peepip','Moonkit'),('Peepip','Eelet'),('Peepip','Dewbit')): RIVALS.append(('Wren',3,(a_,b_,b_),0,120)); _trow.append(29); _ln.append('')
WRENS=((15,('Bogbit','Warblet'),1,600),(22,('Rushfin','Warblet'),1,1200),(31,('Briarwulf','Arialark'),2,2200),(49,('Echolossus','Arialark'),2,5000))
for lv_,two_,form_,pay_ in WRENS:
    for line_ in (('Moonkit','Moonlynx','Moonarch'),('Eelet','Eelight','Eelipse'),('Dewbit','Dewdle','Dewdrake')):
        RIVALS.append(('Wren',lv_,(*two_,line_[form_]),0,pay_)); _trow.append(29); _ln.append('')
NB=len(RIVALS); WREN=84; WREN2=87; assert NB==98
KIDW="(and (>= %s 84) (<= %s 86))" # the porch battle uses two beasts, the rest use three
_ch=_dx['Chart']; VSN=['Strong on '+' and '.join(EL[d_] for d_ in range(10) if _ch[10*a_+d_]==1)+'. Weak to '+' and '.join(EL[d_] for d_ in range(10) if _ch[10*d_+a_]==1)+'.' for a_ in range(10)]
# every town must still join up from gate to gate
def _reach(a_,p_):
    todo=[p_]; seen={p_}
    while todo:
        x_,y_=todo.pop()
        for u_,w_ in ((x_+1,y_),(x_-1,y_),(x_,y_+1),(x_,y_-1)):
            if 0<=u_<64 and 0<=w_<48 and (u_,w_) not in seen and SOLS[a_][w_*64+u_] in WALK: seen.add((u_,w_)); todo.append((u_,w_))
    return seen
for i_ in range(10):
    z_=_reach(5+i_,(1,24)); m_=next((w[2],w[3]) for w in HD['wp'] if w[1]==5+i_); assert m_ in z_,('town',i_)
    if i_<9: assert (62,24) in z_,('east gate',i_)
    for w_ in RM['warps']:
        if w_[0]==5+i_: assert (w_[1],w_[2]) in z_,('door',w_)
assert (62,24) in _reach(0,(31,40)) and (20,41) in _reach(0,(31,40))
for a_ in (0,1,2):
    z_=_reach(a_,((31,40),(31,2),(31,24))[a_])
    for w_ in RM['warps']:
        if w_[0]==a_ and (w_[1],w_[2]) not in z_: print('UNREACHED DOOR',w_)
# a named sign beside every patch of tall grass
GAD='Clover Whisper Buzzing Sunny Tangled Lucky Rustling Sleepy Dewdrop Hopscotch Marble Honey Cricket Velvet Drowsy Copper Lantern Gossip Barefoot Jukebox Pigeon Thimble Ribbon Freckle Mumble Peppermint Kettle Shoelace Button Dandelion Echoing Twilight Biscuit Curly Rocking Feather Sidewalk Harmonica Ginger Moonbeam'.split()
GNO=dict(g=['Meadow','Patch','Field'],p=['Reeds','Banks','Marsh'],a=['Scrub','Brush','Slope'],v=['Thicket','Glade','Hollow'],s=['Heath','Crown','Rise'],c=['Lot','Weeds','Gardens'])
GSA,GSX,GSY,GST=[],[],[],[]; _gn=0
def _open(a_,x_,y_): return SOLS[a_][y_*64+x_] in WALK
for a_ in [0,1,2,*range(5,15),*range(21,26)]:
    seen=set()
    for y0_ in range(48):
        for x0_ in range(64):
            c_=SOLS[a_][y0_*64+x0_]
            if c_ not in 'gpavsc' or (x0_,y0_) in seen: continue
            comp=[]; todo=[(x0_,y0_)]; seen.add((x0_,y0_))
            while todo:
                x_,y_=todo.pop(); comp.append((x_,y_))
                for p_,q_ in ((1,0),(-1,0),(0,1),(0,-1),(2,0),(-2,0),(0,2),(0,-2)):
                    t_=(x_+p_,y_+q_)
                    if t_ not in seen and 0<=t_[0]<64 and 0<=t_[1]<48 and SOLS[a_][t_[1]*64+t_[0]]==c_: seen.add(t_); todo.append(t_)
            if len(comp)<10: continue
            S_=set(comp); mx_=sum(p[0] for p in comp)/len(comp); my_=max(p[1] for p in comp); best=None
            for x_,y_ in sorted({(p[0]+u,p[1]+w) for p in comp for u,w in ((0,1),(1,0),(-1,0),(0,-1))},key=lambda t:(abs(t[0]-mx_)+abs(t[1]-my_-1),t)):
                if not(2<=x_<=61 and 2<=y_<=45) or SOLS[a_][y_*64+x_]!='.': continue
                if any(SOLS[a_][(y_+w)*64+x_+u] in '>@ef' for u in(-1,0,1) for w in(-1,0,1)): continue
                if any(n_[3]==a_ and max(abs(n_[0]-x_),abs(n_[1]-y_))<3 for n_ in npc): continue
                ring=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]; o_=[_open(a_,x_+u,y_+w) for u,w in ring]
                if sum(o_[k]!=o_[k-1] for k in range(8))>2: continue      # never close a gap
                best=(x_,y_); break
            if best is None: print('no sign spot',a_,c_,len(comp)); continue
            b_=RTB[2*(a_-21)+(best[1]>=24)] if a_>=21 else HD['tlv'][a_-5] if a_>=5 else [3,5,8,10,14,6]['gpavsc'.index(c_)]
            n1,n2=GAD[_gn%len(GAD)],GNO[c_][(_gn//len(GAD)+_gn)%3]; spot(a_,*best,650+_gn); _gn+=1
            GSA.append(a_); GSX.append(best[0]); GSY.append(best[1]); GST.append(f"{n1.upper()} {n2.upper()}: Wild Beastkins, levels {b_} to {b_+3}.")
print('grass signs',_gn); assert _gn<300 and len(set(GST))==_gn
print('people',len(npc),'doors',len(HD['D']['WKey']))
MAST=['Kojo','Amara','Bram','Nia','Rashad','Selah','Dante','Imani','Tunde','Odessa']; DOJN=['Thunder','Petal','Stone','Tide','Amber','Moon','Wing','Echo','Bramble','Drake']
TSIGN=[f"Welcome to {n.upper()}! {DOJN[i]} Dojo: {MAST[i]}, level {RIVALS[i][1]}. Wild levels {HD['tlv'][i]} to {HD['tlv'][i]+3}. Caves and ancient ruins nearby." for i,n in enumerate(HD['town'])]
REG=['Springhollow','Glow Grove','Reedy Pond','Old Summit','Amber Ridge','Crossroads Meadow','Lanternport','Old Lot Gardens','Harbor Walk','Hoop Court','Lotus Heights','Your Cottage','Your Apartment','Your Villa','Dock Market','Volt Bolt','Heal House','Key Realty',"Dot's Bodega",'Goldspire Tower','Bureau Annex','Pagoda: Floor 1','Pagoda: Floor 2','Pagoda: Top Floor','Humming Grotto','Champions Room']+[n+' Dojo' for n in DOJN]+HD['town']+HD['cname']+['Ancient Ruins','The Vault']+RTN+RM['reg']
assert REG.index('Old Mill Road')==64
RIDES=[('Bicycle',400),('Moped',900),('Car',2500),('Boat',3500),('Plane',8000)]
HOMES=[('Springhollow cottage',800),('Lanternport apartment',1500),('Lotus Heights villa',3000)]+[(n_+' '+k_,p_) for n_,k_,p_ in zip(HD['town'],('drum loft','petal house','stone house','beach house','sun house','moon house','sky cabin','canyon lodge','bramble cabin','snow lodge'),(1000,1200,1400,1900,1700,2000,2300,2500,2700,3200))]
NH=len(HOMES); assert NH==13 and max(len(h[0]) for h in HOMES)<=26
TAB=dict(ThemeT=[12, 10, 14, 255, 90, 180, 76, 240, 122, 255, 242, 250, 36, 28, 72, 255, 214, 90, 100, 212, 240, 246, 242, 255, 42, 12, 18, 255, 200, 80, 255, 106, 106, 255, 244, 232, 12, 36, 52, 90, 216, 255, 255, 168, 96, 240, 250, 255, 16, 38, 26, 184, 240, 90, 255, 210, 236, 244, 255, 240, 255, 217, 236, 208, 42, 128, 28, 138, 76, 58, 16, 48],Theme=[12, 10, 14, 255, 90, 180, 76, 240, 122, 255, 242, 250],WHeavy=[int(k in(9,19,21,23,45,46,55,56)) for k in range(58)],WName=[w[0] for w in WEAPONS],WPow=[w[1] for w in WEAPONS],WAcc=[w[2] for w in WEAPONS],WEl=[10 if w[3]==5 else w[3] for w in WEAPONS],WPrice=[w[4] for w in WEAPONS],WGun=[w[5] for w in WEAPONS],
 VPre=[v[5] for v in VIL],VAfter=[v[6] for v in VIL],SpName=[x[0] for x in SPELLS],SpPow=[x[1] for x in SPELLS],SpCost=[x[2] for x in SPELLS],RName=[x[0] for x in RIVALS],RLv=[x[1] for x in RIVALS],RTeam=[_id(m) for x in RIVALS for m in x[2]],RGear=[x[3] for x in RIVALS],RPay=[x[4] for x in RIVALS],HName=[h[0] for h in HOMES],HPrice=[h[1] for h in HOMES],SolT=SOLS,RRow=_trow,RLine=_ln,NA=[n[3] for n in npc],NX=[n[0] for n in npc],NY=[n[1] for n in npc],NR=[n[2] for n in npc],TLine=TLINE,TSign=TSIGN,RegN=REG,TLv=HD['tlv'],CLv=HD['clv'][:15]+[55],RideN=[x[0] for x in RIDES],RideP=[x[1] for x in RIDES],MapN=[w[0] for w in HD['wp']],MapA=[w[1] for w in HD['wp']],MapPX=[w[2] for w in HD['wp']],MapPY=[w[3] for w in HD['wp']],MapX=[w[4] for w in HD['wp']],MapY=[w[5] for w in HD['wp']],MapK=[w[6] for w in HD['wp']],**HD['D'])
_an=sorted(range(len(_dx['Names'])),key=lambda i_:_dx['Names'][i_].lower()); TAB['Rank']=[_an.index(i_) for i_ in range(len(_an))]
TAB.update(VizF=[60,95,150,235,370,580,910,1430,2250,3530,5550,8700],PLine=PL,Wan=WAN,Kid=KID,PSlot=PSL,HX=[n[0] for n in npc],HY=[n[1] for n in npc],RtPre=RTP,RtAft=RTA,RtSign=RTS,RtB=RTB,GSA=GSA,GSX=GSX,GSY=GSY,GSTxt=GST,ItX=[q_[1] for q_ in RM['items']],ItY=[q_[2] for q_ in RM['items']])
CHT=json.load(open('pocket/chart.json')); TAB.update(EsA=[q_[1] for q_ in RM['own']],EsX=[q_[2] for q_ in RM['own']],EsY=[q_[3] for q_ in RM['own']],EsR=[q_[4] for q_ in RM['own']],EsPX=[q_[5] for q_ in RM['own']],EsPY=[q_[6] for q_ in RM['own']],LandT=CHT['land'],PortX=[p_[0] for p_ in CHT['port']],PortY=[p_[1] for p_ in CHT['port']])
assert [q_[0] for q_ in RM['own']]==list(range(10)) and [q_[1] for q_ in RM['own']]==list(range(5,15))
import pocket_story; TAB.update(pocket_story.TABLES); NS=len(pocket_story.B)
TAB={k_:bk(v_) for k_,v_ in TAB.items()}
TAB.update(BoS=HL['start'],BoG=HL['goal'])
TAB.update({k_:XT[k_] for k_ in ('PoolA','PoolN','PoolF','NeedT','WhereT','Lore','Size','CPow','JigS')})
TAB.update(FlD=FLD,FlK=FLK,FlN=FLN,CNp=CNP,CName=[c_[0] for c_ in CPL],CLine=[c_[1] for c_ in CPL],CTr=CTR,CFil=[5+3*f_ for f_ in (0,1,2,3,14,15,16,27,28,41,42,65,66,67)])
REGF=len(TAB['RegN']); TAB['RegN']=TAB['RegN']+[f"{DOJN[FLD[i_]]} Dojo, {FLN[i_]}F" for i_ in range(40)]
def _cards():
    import random as R
    E_=_dx['Evo']; El=_dx['Elem']; cp=TAB['CPow']; pre={e:i for i,e in enumerate(E_) if e>0}; stg=lambda i:0 if i not in pre else 1+stg(pre[i]); S=[stg(i) for i in range(ALL)]
    lone=lambda i:S[i]==0 and E_[i]<=0
    hp=[min(130,10*round((30+8*cp[i] if lone(i) else 34+4*cp[i] if S[i]==0 else 50+5*cp[i] if S[i]==1 else 68+6*cp[i])/10)) for i in range(ALL)]
    d1=[10 if S[i]==0 and cp[i]<7 else 20 if S[i]<2 else 30 for i in range(ALL)]; c1=[1 if d1[i]<30 else 2 for i in range(ALL)]
    c2=[(3 if cp[i]>=7 else 2) if S[i]==0 else 3 if S[i]==1 else 4 for i in range(ALL)]; d2=[{2:20,3:40}[c2[i]]+(10 if cp[i]%3==2 else 0) if S[i]<2 else 60+(10 if cp[i]>=8 else 0)+(10 if cp[i]>=9 else 0) for i in range(ALL)]
    kn=[_dx['Names'][i] for i in range(ALL)]+['']*43+[e+' Spark' for e in EL[:10]]+['']*90+['Corner Wrap','Mixtape','Turnstile','Tow Truck','Street Map','Bass Boost']
    tx=['']*300+['Energy for attacks. Attach one each turn.']*10+['']*90+['Heal 30 damage from one of your Beastkins.','Draw 3 cards.','Trade your active Beastkin with one on the bench.','Remove a Spark from the active rival.','Find a basic Beastkin in your deck.','Your attacks do 20 more this turn.']
    ke=El[:ALL]+[0]*43+list(range(10))+[0]*96; ks=S+[3]*143+[4]*6
    basics=sorted((i for i in range(ALL) if S[i]==0),key=lambda i:-cp[i])
    bor=[]
    for e in range(10): q=sorted((i for i in range(244) if S[i]==0 and El[i]==e and E_[i]>0),key=lambda i:(cp[i],i)) or [i for i in basics if El[i]==e]; bor+=[q[k%len(q)] for k in range(3)]
    od=[]
    for w in range(20):
        t=CTR[w]; r=R.Random(700+w); e=w if w<10 else r.randrange(10); o=r.choice([x for x in range(10) if x!=e]); dk=[]
        for el_,n in ((e,12),(o,20)):
            fam=[i for i in range(5,244) if S[i]==0 and El[i]==el_ and E_[i]>0]; r.shuffle(fam); fam.sort(key=lambda i:-cp[i] if t>=6 else 0)
            for f in fam*3:
                if len(dk)>=n: break
                line=[f,f]+([E_[f]]*(2 if t>=4 else 1) if t>=1 else [])+([E_[E_[f]]] if t>=3 and E_[E_[f]]>0 else []); dk+=line[:n-len(dk)]
        if t>=8: big=[i for i in basics if El[i] in(e,o) and cp[i]>=8 and E_[i]<=0][:2]; dk[-len(big):]=big if big else dk[-0:]
        dk=dk[:20]+[300+e]*9+[300+o]*(5 if t<5 else 6); tr_=[400,401,405,402,403,404]; k=0
        while len(dk)<40: dk.append(tr_[k%(3 if t<3 else 6)]); k+=1
        assert len(dk)==40 and sum(c<ALL and S[c]==0 for c in dk)>=7,(w,dk); od+=dk
    return dict(CKn=kn,CKt=tx,CKe=ke,CKs=ks,CPre=[pre.get(i,-1) for i in range(ALL)],CHp=hp,CDm=[x for i in range(ALL) for x in (d1[i],d2[i])],CCo=[x for i in range(ALL) for x in (c1[i],c2[i])],CNe=[x for i in range(ALL) for x in (1,2 if c2[i]>=3 else 1)],CRe=[1 if hp[i]<80 else 2 for i in range(ALL)],
        CBa=basics,CBo=bor,COd=od,CFx=['Flip: heads adds 20','Takes 20 less next turn','Removes a Spark','Flip: heads, it sleeps','Heals itself 20','Heals all your team 10','Burns one of its Sparks','Flip: heads, dodges next','Flip: heads, it freezes','Draws a card'])
TAB.update(_cards()); assert all(len(TAB[k_])==406 for k_ in ('CKn','CKt','CKe','CKs')) and len(TAB['COd'])==800
# the floor right in front of every counter, where customers may not stop
_shops={6,7,8,9,30,31,34,39,620,648}; _front=set()
for k_,i_ in zip(TAB['SKey'],TAB['SId']):
    if i_ in _shops:
        for d_ in (64,128):
            if (k_%4096+d_)<3072 and TAB['SolT'][k_//4096][k_%4096+d_] in '.pgavsc': _front.add(k_+d_); break
TAB['Front']=sorted(_front); assert len(_front)>200 and not _front&{4096*a_+64*y_+x_ for a_,x_,y_ in zip(TAB['NA'],TAB['HX'],TAB['HY'])}
_w0=[TAB['WName'][c_+(25 if c_>=23 else 19 if c_>=5 else 1)] for c_ in range(28)]; _w1=[TAB['WName'][c_+(31 if c_>=22 else 26 if c_>=16 else 8 if c_>=4 else 6)] for c_ in range(27)]; assert len(set(_w0+_w1))==55
_shn=[_w0,_w1,TAB['HName'],TAB['RideN'],['House plate','Chopped cheese','Beast treats','Ginger brew','Cat snack']+ITEMS,MAGIC,ISH]
TAB['ShRk']=[x_ for l_ in _shn for x_ in ([sorted(range(len(l_)),key=lambda q_:l_[q_].lower()).index(k_) for k_ in range(len(l_))]+[0]*(32-len(l_)))]; assert len(TAB['ShRk'])==224
KJOB=['Move up','Move down','Move left','Move right','Pick','Go back','Menu','Extra','Run']
_sh={'Space':'Spc','Enter':'Ent','Bksp':'Bks','Shift':'Sh','RShift':'RSh','Ctrl':'Ctl','RCtrl':'RCt','RAlt':'RAl','Caps':'Cap','Home':'Hom','PgUp':'PUp','PgDn':'PDn','Down':'Dn','Left':'Lft','Right':'Rgt'}
TAB['KSh']=[_sh.get(n_,n_.replace('Num','N')) for _,n_ in KEYL]; assert max(map(len,TAB['KSh']))<4
TAB['KNm']=[n_ for _,n_ in KEYL]
json.dump(TAB,open('pocket/tables.json','w'))
NEW=('Coins','Weapon','OwnW','Spells','Homes','Trophies','Found','HMP')
room=lambda r,d=3:f"3 {(r%4)*16+7} {(r//4)*12+10} {d}"
RI='(- (`self.Duel`) 1)'
IDX=f"({M}Clamp` (+ (* 4 (- {v('Area')} 33)) (+ (* 2 {div(v('PY'),24)}) {div(v('PX'),32)})) 0 39)"; HALL=ag('FlD',IDX)
DNV=si(ag('Trial',f"({M}Min` 9 {IDX})"),ag('FlDone',IDX),f"(< {IDX} 10)"); DN=f"(> {DNV} 0)"; NDN=f"(<= {DNV} 0)"
JX=f"(- {mod(v('PX'),32)} 12)"; JY=f"(- {mod(v('PY'),24)} 15)"
JIGON=f"(and (and (>= {v('Area')} 36) (== {ag('FlK',IDX)} 1)) (and {NDN} (and (and (>= {JX} 0) (< {JX} 8)) (and (>= {JY} 0) (< {JY} 6)))))"
INHALL=f"(>= {v('Area')} 33)"
HMAX=lambda:f"(+ 20 (* 5 {tab('PLevel',0)}))"
GEARED="'TROPHY'"
CAVE=f"(+ (* 4 (- {v('Area')} 15)) (+ (* 2 {div(v('PY'),24)}) {div(v('PX'),32)}))"
OUTSIDE=f"(or (< {v('Area')} 3) (or (and (>= {v('Area')} 5) (< {v('Area')} 15)) (and (>= {v('Area')} 21) (< {v('Area')} 26))))"
ROUTE=f"(and (>= {v('Area')} 21) (< {v('Area')} 26))"
ROOMP=lambda x,y: f"(+ (* 4 {div(y,12)}) {div(x,16)})"
def combo(f_):
    q_='-1'
    for a_,b_ in zip(_dx['CmbA'],_dx['CmbB']): q_=si(b_,si(a_,q_,f'(== {f_} {b_})'),f'(== {f_} {a_})')
    return q_
def LAND(x_,y_): return ag('LandT',f"(+ (* 96 {div(tr(y_),16)}) {div(tr(x_),16)})")
def cval(a_,b_): return f"(+ {tab('CPow',a_)} {si(3,0,f'''(== {tab('Chart',f'''(+ (* 10 {tab('Elem',a_)}) {tab('Elem',b_)})''')} 1)''')})"
def kq(t_): return '(set `self.KQ` (self.KQ))' if 0 else add('KQ',t_)
def kgo(n_): return f"{s('CNext',n_)} {s('CPh',7)} {s('CT','0.0')}"
def kno(t_): return f"{snd('S_Empty',.5)} {clr('KQ')} {kq(t_)} {kgo(v('CPh'))}"
def kcan(sl_,n_): i_=f"(+ (* 2 ({M}Max` 0 {tab('KMon',sl_)})) {n_})"; return f"(and (>= {tab('KMon',sl_)} 0) (and (>= {tab('KEn',sl_)} {tab('CCo',i_)}) (>= {tab('KEo',sl_)} {tab('CNe',i_)})))"
def kfull(sl_): return tab('CHp',f"({M}Max` 0 {tab('KMon',sl_)})")
def kn(c_): return tab('CKn',f"({M}Max` 0 {c_})")
def handc(i_): return si(ag('CHand',f"({M}Clamp` {i_} 0 ({M}Max` 0 (- {ln('CHand')} 1)))"),-1,f"(> {ln('CHand')} 0)")
def al(*c):
    q_=c[-1]
    for a in reversed(c[:-1]): q_=f'(and {a} {q_})'
    return q_
SPL=json.load(open('pocket/splash.json'))
def c01(x): return mx(0.0,mn(1.0,x))
def step(a): return sf(1.0,0.0,f'(>= _t {a})')
def art(n,cx,cy,k,c=None):
    x,y,w,h=SPL[n]; return spr('T_PocketSplash',f'(- {cx} (* {w/2} {k}))',f'(- {cy} (* {h/2} {k}))',f'(* {float(w)} {k})',f'(* {float(h)} {k})',x/1024,y/768,w/1024,h/768,c or W_)
def rift(cx,cy,k):
    x,y,w,h=SPL['rift0']; return spr('T_PocketSplash',f'(- {cx} (* 80.0 {k}))',f'(- {cy} (* 80.0 {k}))',f'(* 160.0 {k})',f'(* 160.0 {k})',f"(/ (* 162.0 {fl(mod(tr('(/ _t 5.0)'),6))}) 1024.0)",y/768,w/1024,h/768)
def word(n,t0,home):
    o=f'_o{n}'; e=f'_e{n}'
    return f'''(bind {o} {c01(f"(/ (- _t {t0}) 34.0)")})
  (if (> {o} 0.0)
    (bind {e} (- 1.0 (* (* (- 1.0 {o}) (- 1.0 {o})) (- 1.0 {o}))))
    {art(n,f'(+ 100.0 (* 132.0 {e}))',f"(- (+ 142.0 (* (- {home} 142.0) {e})) (* 12.0 {sin(f'(* 3.14159 {o})')}))",f'(* 0.38 (+ 0.08 (* 0.92 {e})))',col('ffffff','_fade'))})'''
def sleeper(n,x,half):
    # shadow slices sway while it rises; then the drawing fades in and breathes
    X,Y,w,h=SPL[n+'0']; WX=SPL[n+'_white'][0]; K=1.75; a=f'_a{n}'; R_=f'_r{n}'; S_=f'_s{n}'; top=f'(+ {72-h*K} (* 13.0 (* (- 1.0 {R_}) (- 1.0 {R_}))))'
    sl=lambda i,dx,c,al: spr('T_PocketSplash',f"(+ {x-w*K/2+dx} (* (* 5.5 (- 1.0 {S_})) {sin(f'(+ (/ {a} 6.0) (/ {fl(i)} 1.6))')}))",f"(+ {top} (* {2*K} {fl(i)}))",w*K,2*K,WX/1024,f"(/ (+ {float(Y)} (* 2.0 {fl(i)})) 768.0)",w/1024,2/768,col(c,f'(* (* {al} _fade) (* {R_} (- 1.0 {S_})))'))
    B_=f"(* {(w+4)/1024} {fl(mod(tr('(/ _t 45.0)'),2))})"
    return f'''(bind {a} (- _t 172.0)) (bind {R_} {c01(f'(/ {a} 50.0)')}) (bind {S_} {c01(f'(/ (- {a} 55.0) 45.0)')})
    (for _j (range 14)
      (bind _k{n} ({M}Percent_FloatFloat` (+ (* 0.071 {fl('_j')}) (* {a} 0.011)) 1.0))
      {rect(f"(+ {x-half} (* {2*half/13:.3f} {fl(mod('(* _j 5)',14))}))",f'(- 70.0 (* 62.0 _k{n}))',f'(* 6.0 (- 1.0 _k{n}))',f'(* 6.0 (- 1.0 _k{n}))',col('3e1c60',f'(* (* 0.8 _fade) (* {R_} (* (- 1.0 _k{n}) (- 1.0 (* 0.85 {S_})))))'))})
    (if (< {S_} 1.0) (for _j (range 19) {sl('_j',-2,'7a4ab4',.66)} {sl('_j',2,'7a4ab4',.66)}) (for _j (range 19) {sl('_j',0,'180828',.92)}))
    (if (> {S_} 0.0) {spr('T_PocketSplash',x-w*K/2,72-h*K,w*K,h*K,f'(+ {X/1024} {B_})',Y/768,w/1024,h/768,col('ffffff',f'(* {S_} _fade)'))})'''
D={}
D['BP_PocketPawn']=f'''
(event `self.ReceiveBeginPlay`
  {s('Phone','(or (== (`GameplayStatics.GetPlatformName`) "Android") (== (`GameplayStatics.GetPlatformName`) "IOS"))')}
  {clr('KeyT')} {' '.join('(`self.AddKey` "%s")'%k_ for k_,_ in KEYL)}
  (`self.LoadKeys`)
  (`self.SetArea` 0)
  ({AR}Array_Resize` {v('Dex')} {ALL})
  ; Go back to the slot used last; if that one is gone, take the first slot with a game in it
  (`self.ReadSlots`) {s('SaveN',0)}
  (if (`GameplayStatics.DoesSaveGameExist` "WildsparkPocketLast" 0)
    (bind (_lst _oklst) (cast {C('BP_PocketSave')} (`GameplayStatics.LoadGameFromSlot` "WildsparkPocketLast" 0) :!pure true))
    (if _oklst {s('SaveN',f"({M}Clamp` {sv('Area','_lst')} 0 2)")}))
  (if (<= {ag('SlotU',v('SaveN'))} 0) (for _q (range 3) (if (> {ag('SlotU','(- 2 _q)')} 0) {s('SaveN','(- 2 _q)')})))
  (`self.LoadGame`)
  (`self.CountKinds`)
  (`GameplayStatics.SetBaseSoundMix` "/Game/Wildspark/Audio/SMX_Wildspark.SMX_Wildspark")
  (if (< {ln('Theme')} 12) (`self.Repaint` 0))
  (if (< {ln('Look')} 9) ({AR}Array_Resize` {v('Look')} 9) (`self.Preset` 0))
  ({AR}Array_Resize` {v('RideC')} 5) ({AR}Array_Resize` {v('Trial')} 14) ({AR}Array_Resize` {v('FlDone')} 40) ({AR}Array_Resize` {v('CWin')} 20)
  {VOL}
  {' '.join('(%sArray_Resize` %s 12)'%(AR,v(a)) for a in ('VizB','VizP','VizC'))}
  (`AudioMixerBlueprintLibrary.StartAnalyzingOutput` "{R}Audio/SM_PocketMusic.SM_PocketMusic" "VeryLarge" "Linear" "Hann" 0.0 "MagnitudeSpectrum")
  {s('SplT',0.0)} {s('SplN',0)}
  {s('Mode',11)})
(event `self.ReceiveTick`
  (params (DeltaSeconds))
  {PC}
  ; Input is read once per frame, then the current screen handles it
  (`self.TickTouch` DeltaSeconds)
  (`self.TickPad` DeltaSeconds)
  {s('NavY',f"(- {si(1,0,jp('S','Down'))} {si(1,0,jp('W','Up'))})")}
  {s('NavX',f"(- {si(1,0,jp('D','Right'))} {si(1,0,jp('A','Left'))})")}
  {s('Ok',jp('E','Enter','SpaceBar','Z'))}
  {s('Back',jp('X','BackSpace'))}
  {s('MenuKey',jp('Tab','M','P'))}
  {s('Run',dn('LeftShift','RightShift'))}
  {s('Held',si(0,si(1,si(2,si(3,-1,dn('W','Up')),dn('D','Right')),dn('A','Left')),dn('S','Down')))}
  {s('RideKey',jp('R'))}
  (if {v('TOn')}
    (if (< {v('Held')} 0) {s('Held',v('TDir'))})
    (if (and (>= {v('TDir')} 0) {v('TStep')}) {s('NavX',nx(f"({M}Max` 0 {v('TDir')})"))} {s('NavY',ny(f"({M}Max` 0 {v('TDir')})"))})
    (if (and (> {ag('Btn',4)} 0) (<= {ag('BtnP',4)} 0)) {s('Ok','true')})
    (if (and (and (> {ag('Btn',9)} 0) (<= {ag('BtnP',9)} 0)) (or (or (== {v('Mode')} 3) (or (== {v('Mode')} 11) (or (== {v('Mode')} 6) (or (== {v('Mode')} 14) (== {v('Mode')} 12))))) (and (== {v('Mode')} 2) (or (== {v('Phase')} 0) (== {v('Phase')} 3))))) {s('Ok','true')})
    (if (and (and (> {ag('Btn',9)} 0) (<= {ag('BtnP',9)} 0)) (not {v('Ok')})) (`self.TapPic` {v('TapX')} {v('TapY')}))
    (if (and (> {ag('Btn',5)} 0) (<= {ag('BtnP',5)} 0)) {s('Back','true')})
    (if (and (> {ag('Btn',6)} 0) (<= {ag('BtnP',6)} 0)) {s('MenuKey','true')})
    (if (and (> {ag('Btn',8)} 0) (<= {ag('BtnP',8)} 0)) {s('RideKey','true')})
    ; a tap on RUN keeps running until the next tap
    (if (and (> {ag('Btn',7)} 0) (<= {ag('BtnP',7)} 0)) {s('RunLock',f"(not {v('RunLock')})")})
    (if (and {v('RunLock')} (or (== {v('Mode')} 1) (== {v('Mode')} 20))) {s('Run','true')}))
  (if (> {v('KWait')} 0) {s('NavX',0)} {s('NavY',0)} {s('Ok','false')} {s('Back','false')} {s('MenuKey','false')} {s('RideKey','false')} {s('Run','false')} {s('Held',-1)})
  ; Colour sliders keep moving while a key is held
  (if (and (and (== {v('Mode')} 4) (== {v('Sub')} 6)) (and (>= {v('Held')} 1) (<= {v('Held')} 2)))
    {s('RepT','(+ (`self.RepT`) DeltaSeconds)')}
    (if (and (> {v('RepT')} 0.4) (and (>= {v('Cursor')} 1) (<= {v('Cursor')} 3))) {s('RepT',.35)} {s('NavX',nx(v('Held')))})
    (else {s('RepT',0.0)}))
  {s('Clock','(+ (`self.Clock`) DeltaSeconds)')}
  {s('FxT','(+ (`self.FxT`) DeltaSeconds)')}
  {s('RegionT','(- (`self.RegionT`) DeltaSeconds)')}
  {s('WarpT',mx(0.0,'(- (`self.WarpT`) (* 2.0 DeltaSeconds))'))}
  {s('ShownFoe',f"({M}FInterpTo_Constant` {v('ShownFoe')} {v('TgtFoe')} DeltaSeconds {mx(12.0,'(* 1.6 '+fl(v('FoeMax'))+')')})")}
  {s('ShownOwn',f"({M}FInterpTo_Constant` {v('ShownOwn')} {v('TgtOwn')} DeltaSeconds 45.0)")}
  (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0))
    (if (and (!= {v('Mode')} 12) (and (!= {v('Mode')} 1) (!= {v('Mode')} 3))) {snd('S_Empty',.25,1.6)}))
  {s('WanT',mn(1.0,'(+ (`self.WanT`) (* 3.2 DeltaSeconds))'))}
  (`self.TickSky` DeltaSeconds)
  (`self.TickJam` DeltaSeconds)
  (if (!= {v('Mode')} 8) {s('ShFor',-1)} (elif (!= {v('ShFor')} {v('Shop')}) (`self.SortShop` (> {v('Cursor')} 0))))
  (bind _sm {si(1,si(2,0,'(and (== '+v('Mode')+' 20) (== '+v('VoK')+' 1))'),'(== '+v('Mode')+' 19)')})
  (if (!= _sm {v('SceneM')}) {s('SceneM','_sm')} (if (and (!= {v('Mode')} 0) (!= {v('Mode')} 2)) (`self.PlayMusic` 1)))
  (`self.TickViz` DeltaSeconds)
  (switch `int` {v('Mode')}
    (:`0` (`self.TickTitle`))
    (:`1` (`self.TickWalk` DeltaSeconds))
    (:`2` (`self.TickBattle` DeltaSeconds))
    (:`3` (`self.TickTalk` DeltaSeconds))
    (:`4` (`self.TickMenu`))
    (:`5` (`self.TickFade` DeltaSeconds))
    (:`6` (`self.TickEnd`))
    (:`7` (`self.TickStyle`))
    (:`8` (`self.TickShop`))
    (:`9` (`self.TickMap`))
    (:`10` (if (> {v('PKind')} 0) (`self.TickTrial`) (else (`self.TickPuzzle`))))
    (:`11` (`self.TickSplash` DeltaSeconds))
    (:`12` (`self.TickScene` DeltaSeconds))
    (:`13` (`self.TickAmbush` DeltaSeconds))
    (:`14` (`self.TickGrow` DeltaSeconds))
    (:`15` (`self.TickLink`))
    (:`16` (`self.TickName`))
    (:`17` (`self.TickPick`))
    (:`18` (`self.TickTrip` DeltaSeconds))
    (:`19` (`self.TickCards` DeltaSeconds))
    (:`20` (`self.TickVoyage` DeltaSeconds))
    (:`21` (`self.TickNest`))))
(fn `AddKey`
  (params (K :type "Key Structure"))
  {add('KeyT','K')})
; Which job every key does, and what the hints call the keys
(fn `SetKeys`
  ({AR}Array_Resize` {v('KeyA')} {len(KEYL)}) (for _i (range {len(KEYL)}) {aset('KeyA','_i',-1)})
  {' '.join(aset('KeyA',KEYI[k_],a_) for k_,a_ in KALT.items())}
  {clr('KeyH')}
  (for _a (range 9) {aset('KeyA',ag('KB','_a'),'_a')} {add('KeyH',si_s('_a'))})
  (if (and (and (== ({ST}Len` {ag('KeyH',0)}) 1) (== ({ST}Len` {ag('KeyH',1)}) 1)) (and (== ({ST}Len` {ag('KeyH',2)}) 1) (== ({ST}Len` {ag('KeyH',3)}) 1)))
    {add('KeyH',cat(ag('KeyH',0),ag('KeyH',2),ag('KeyH',1),ag('KeyH',3)))}
    (else {add('KeyH',ss('"Arrows"','"Move keys"','(and (and (== '+ag('KeyA',KEYI['Up'])+' 0) (== '+ag('KeyA',KEYI['Down'])+' 1)) (and (== '+ag('KeyA',KEYI['Left'])+' 2) (== '+ag('KeyA',KEYI['Right'])+' 3)))'))}))
  {add('KeyH',cat(ag('KeyH',2),'"/"',ag('KeyH',3)))} {add('KeyH',cat(ag('KeyH',0),'"/"',ag('KeyH',1)))})
(fn `FirstKeys`
  ({AR}Array_Resize` {v('KB')} 9) (for _i (range 9) {aset('KB','_i','_i')}) (`self.SetKeys`))
(fn `LoadKeys`
  (locals (Good :type Boolean))
  (`self.FirstKeys`)
  (if (`GameplayStatics.DoesSaveGameExist` "WildsparkPocketKeys" 0)
    (bind (_ks _okk) (cast {C('BP_PocketSave')} (`GameplayStatics.LoadGameFromSlot` "WildsparkPocketKeys" 0) :!pure true))
    (if _okk
      (if (== {ln(sv('MvMem','_ks'))} 9)
        (for _i (range 9) {aset('KB','_i',f"({M}Clamp` {ag(sv('MvMem','_ks'),'_i')} 0 {len(KEYL)-1})")})
        (`self.SetKeys`)
        ; two jobs on one key cannot come from this game, so start over from the usual keys
        (set `local.Good` true)
        (for _i (range 9) (if (!= {ag('KeyA',ag('KB','_i'))} _i) (set `local.Good` false)))
        (if (not (`local.Good`)) (`self.FirstKeys`))))))
(fn `SaveKeys`
  (bind (_kv _okv) (cast {C('BP_PocketSave')} (`GameplayStatics.CreateSaveGameObject` "{BPP}BP_PocketSave.BP_PocketSave_C") :!pure true))
  (if _okv
    (set `{BPP}BP_PocketSave.MvMem` _kv {v('KB')})
    (bind _did (`GameplayStatics.SaveGameToSlot` _kv "WildsparkPocketKeys" 0))
    (if (not _did) {s('Msg','"The keys could not be saved. Check your free disk space."')})))
; Give job A the key K.  A key that already has a job trades places, so every job always has a key of its own
(fn `BindKey`
  (params (A :type Integer) (K :type Integer))
  (locals (Was :type Integer))
  (set `local.Was` {ag('KB','A')})
  {s('Msg',cat(ag('KNm','K'),'" is set."'))}
  (for _b (range 9) (if (and (!= _b A) (== {ag('KB','_b')} K)) {aset('KB','_b','(`local.Was`)')}
    {s('Msg',cat(ag('KNm','K'),'" was taken, so "',sel('_b',KJOB,'String'),'" is now "',ag('KNm','(`local.Was`)'),'"."'))}))
  {aset('KB','A','K')} (`self.SetKeys`) (`self.SaveKeys`) {snd('S_Perk',.6)})
(fn `TickKeys`
  {PC}
  (if (> {v('KWait')} 0)
    (if (> (- {v('Clock')} {v('KWT')}) 8.0) {s('KWait',0)} {s('Msg','"Nothing changed."')}
      (elif (`PlayerController.WasInputKeyJustPressed` _pc "Escape") {s('KWait',0)} {s('Msg','"Nothing changed."')})
      (elif (`PlayerController.WasInputKeyJustPressed` _pc "AnyKey")
        {s('Msg','"That one cannot be used. Try another key."')}
        (for _i (range {len(KEYL)})
          (if (> {v('KWait')} 0) (if (`PlayerController.WasInputKeyJustPressed` _pc {ag('KeyT','_i')}) (`self.BindKey` (- {v('KWait')} 1) _i) {s('KWait',0)})))))
    (else
      {wrap('Cursor',11)}
      (if (!= {v('NavY')} 0) {s('Msg','""')})
      (if (or {v('Back')} {v('MenuKey')}) {s('Sub',0)} {s('Cursor',8)} {s('Msg','""')}
        (elif {v('Ok')}
          {snd('S_Hit',.4,1.2)}
          (if (< {v('Cursor')} 9) {s('KWait',f"(+ 1 {v('Cursor')})")} {s('KWT',v('Clock'))} {s('Msg','""')}
            (elif (== {v('Cursor')} 9) (`self.FirstKeys`) {s('Msg','"All keys are back to normal."')} (`self.SaveKeys`))
            (else {s('Sub',0)} {s('Cursor',8)} {s('Msg','""')})))))))
; Notice whether a keyboard, a controller or a finger was used last, so every hint can show the right button
(fn `TickPad`
  (params (Dt :type Float))
  (locals (Was :type Integer))
  {PC}
  {s('PadT',f"(- {v('PadT')} Dt)")}
  (set `local.Was` {v('PadIn')})
  (if (not {v('PadSeen')}) {s('PadSeen','true')} {s('PadIn',si(2,0,v('TOn')))} {s('PadBrand',1)} (set `local.Was` {v('PadIn')}))
  (if (and (`PlayerController.WasInputKeyJustPressed` _pc "AnyKey") (not {orr([f'(`PlayerController.WasInputKeyJustPressed` _pc "{k}")' for k in ('Android_Back','Android_Volume_Up','Android_Volume_Down','Android_Menu','LeftMouseButton','Touch1','Touch2','Touch3','Touch4','Touch5')])}))
    {s('PadIn',si(1,0,orr([f'(`PlayerController.WasInputKeyJustPressed` _pc "Gamepad_{k}")' for k in ['FaceButton_Bottom','FaceButton_Right','FaceButton_Left','FaceButton_Top','DPad_Up','DPad_Down','DPad_Left','DPad_Right','LeftStick_Up','LeftStick_Down','LeftStick_Left','LeftStick_Right','RightStick_Up','RightStick_Down','RightStick_Left','RightStick_Right','LeftShoulder','RightShoulder','LeftTrigger','RightTrigger','Special_Left','Special_Right','LeftThumbstick','RightThumbstick']])))})
  (if {v('TOn')} (for _i (range {ln('Btn')}) (if (> {ag('Btn','_i')} 0) {s('PadIn',2)})))
  (bind (_tx _ty _tp) (`PlayerController.GetInputTouchState` _pc "Touch1")) (if (or _tp (`PlayerController.WasInputKeyJustPressed` _pc "Touch1")) {s('PadIn',2)})
  (if (== {ln('TTest')} 3) (if (> {ag('TTest',0)} 0.0) {s('PadIn',2)}))
  (if (!= {v('PadIn')} (`local.Was`)) (if (== {v('PadIn')} 1) (`self.FindPad`)) {s('PadT',2.6)})
  {s('PadK',si(f"(- {v('PadSet')} 1)",si(v('PadBrand'),si(4,0,f"(== {v('PadIn')} 2)"),f"(== {v('PadIn')} 1)"),f"(> {v('PadSet')} 0)"))})
; Ask the system what the controller calls itself.  1 = A B X Y, 2 = shapes, 3 = Switch layout
(fn `FindPad`
  {PC}
  (bind (_cls _id) (`break HardwareDeviceIdentifier` (`InputDeviceSubsystem.GetMostRecentlyUsedHardwareDevice` (`subsystem InputDeviceSubsystem`) (`PlayerController.GetPlatformUserId` _pc))))
  (bind _n {ss(f'({ST}Conv_NameToString` _cls)',f'({ST}Conv_NameToString` _id)','(== _id "Gamepad")')})
  {s('PadBrand',si(2,si(3,1,orr([f'({ST}Contains` _n "{k}")' for k in ('Nintendo','Switch','Joy-Con','Pro Controller')])),orr([f'({ST}Contains` _n "{k}")' for k in ('Sony','DualS','PS3','PS4','PS5','PlayStation','PLAYSTATION')]+['(== _n "Wireless Controller")'])))}
  {s('PadName',ss('"Xbox controller"',ss('"Controller"',f'({ST}Left` _n 34)',orr(['(== _n "Virtual")','(== _n "Aggregate")','(== _n "Hid")','(== _n "")','(== _n "None")','(== _n "DefaultGamepad")','(== _n "Gamepad")',f'({ST}Contains` _n "Keyboard")',f'({ST}Contains` _n "KBM")'])),orr(['(== _n "XInputController")','(== _n "XboxOne")','(== _n "Xbox360")'])))})
; Thumb controls for phones.  One unit is one art pixel; the picture keeps 56 units free on each side
(fn `TickTouch`
  (params (Dt :type Float))
  (locals (Was :type Integer))
  {PC}
  (if (< {ln('Btn')} 10) ({AR}Array_Resize` {v('Btn')} 10) ({AR}Array_Resize` {v('BtnP')} 10))
  {s('TOn',f"(or (== {v('TouchM')} 1) (and (or (== {v('TouchM')} 0) {v('Phone')}) (and (or (== {ln('TTest')} 3) (or (== (`GameplayStatics.GetPlatformName`) \"Android\") (== (`GameplayStatics.GetPlatformName`) \"IOS\"))) (or (== {v('PadIn')} 2) (not {v('PadSeen')})))))")}
  (for _i (range 10) {aset('BtnP','_i',ag('Btn','_i'))} {aset('Btn','_i',0)})
  (set `local.Was` {v('TDir')}) {s('TDir',-1)} {s('TStep','false')}
  (if {v('TOn')}
    (bind (_sx _sy) (`PlayerController.GetViewportSize` _pc))
    {s('TS',mx(1.0,f"(* 0.5 ({M}Conv_IntToDouble` ({M}FFloor` (* 2.0 {mn('(/ ('+M+'Conv_IntToDouble` _sx) 496.0)','(/ ('+M+'Conv_IntToDouble` _sy) 216.0)')}))))"))}
    {s('TW',f"(/ ({M}Conv_IntToDouble` _sx) {v('TS')})")} {s('TH',f"(/ ({M}Conv_IntToDouble` _sy) {v('TS')})")}
    (if (< {ln('TGrab')} 8) ({AR}Array_Resize` {v('TGrab')} 8) (for _g (range 8) {aset('TGrab','_g',-1)}))
    {s('TBig',f"({M}FClamp` (- (* 0.5 (- {v('TW')} 384.0)) 8.0) 44.0 52.0)")}
    {s('TCell',"(/ (+ 5.0 (* 2.0 {v('TBig')})) 3.0)".replace("{v('TBig')}",v('TBig')))}
    ; the buttons sit in the same place on every screen
    {s('TMid',f"(+ (+ 8.5 {v('TBig')}) {sf('(* 0.2 '+v('TH')+')',0.0,v('Phone'))})")}
    {s('TUp',f"(- {v('TMid')} (* 1.5 {v('TCell')}))")}
    (bind (_x1 _y1 _p1) (`PlayerController.GetInputTouchState` _pc "Touch1")) (if (or _p1 (`PlayerController.WasInputKeyJustPressed` _pc "Touch1")) (`self.TouchAt` _x1 _y1 0) (else {aset('TGrab',0,-1)}))
    (bind (_x2 _y2 _p2) (`PlayerController.GetInputTouchState` _pc "Touch2")) (if (or _p2 (`PlayerController.WasInputKeyJustPressed` _pc "Touch2")) (`self.TouchAt` _x2 _y2 1) (else {aset('TGrab',1,-1)}))
    (bind (_x3 _y3 _p3) (`PlayerController.GetInputTouchState` _pc "Touch3")) (if (or _p3 (`PlayerController.WasInputKeyJustPressed` _pc "Touch3")) (`self.TouchAt` _x3 _y3 2) (else {aset('TGrab',2,-1)}))
    (bind (_x4 _y4 _p4) (`PlayerController.GetInputTouchState` _pc "Touch4")) (if (or _p4 (`PlayerController.WasInputKeyJustPressed` _pc "Touch4")) (`self.TouchAt` _x4 _y4 3) (else {aset('TGrab',3,-1)}))
    (bind (_x5 _y5 _p5) (`PlayerController.GetInputTouchState` _pc "Touch5")) (if (or _p5 (`PlayerController.WasInputKeyJustPressed` _pc "Touch5")) (`self.TouchAt` _x5 _y5 4) (else {aset('TGrab',4,-1)}))
    (if {dn('LeftMouseButton')} (bind (_mx _my _mok) (`PlayerController.GetMousePosition` _pc)) (if _mok (`self.TouchAt` _mx _my 5)) (else {aset('TGrab',5,-1)}))
    (if (>= ({AR}Array_Length` {v('TTest')}) 2) (`self.TouchAt` {ag('TTest',0)} {ag('TTest',1)} 6) (else {aset('TGrab',6,-1)}))
    (if (>= ({AR}Array_Length` {v('TTest')}) 4) (`self.TouchAt` {ag('TTest',2)} {ag('TTest',3)} 7) (else {aset('TGrab',7,-1)}))
    ; a held direction steps once, waits, then repeats
    (if (>= {v('TDir')} 0)
      (if (!= {v('TDir')} (`local.Was`)) {s('TStep','true')} {s('TRep',0.0)}
        (else {s('TRep',f"(+ {v('TRep')} Dt)")} (if (> {v('TRep')} 0.45) {s('TRep',.33)} {s('TStep','true')}))))))
; One finger, in screen pixels
(fn `TouchAt`
  (params (X :type Float) (Y :type Float) (Finger :type Integer))
  (bind _u (/ X {v('TS')})) (bind _w (/ Y {v('TS')}))
  (bind _dx (- _u (+ 5.0 (* 1.5 {v('TCell')})))) (bind _dy (- _w (- {v('TH')} (+ {v('TUp')} (* 1.5 {v('TCell')})))))
  ; 4 E, 5 X, 6 menu, 7 run, 8 ride, 9 the picture, 10 the arrows
  (if (< {ag('TGrab','Finger')} 0)
    (if (and (< ({M}Abs` (- _u 24.0)) 21.0) (< ({M}Abs` (- _w 22.0)) 21.0)) (if (or (or (== {v('Mode')} 1) (== {v('Mode')} 9)) (and (== {v('Mode')} 4) (== {v('Sub')} 3))) {aset('TGrab','Finger',8)})
    (elif (and (< ({M}Abs` (- _u (- {v('TW')} (+ 4.0 (* 0.5 {v('TBig')}))))) 21.0) (< ({M}Abs` (- _w 22.0)) 21.0)) {aset('TGrab','Finger',6)})
    (elif (and (and {v('Phone')} (and (== {v('Mode')} 2) (and (>= {v('Phase')} 1) (<= {v('Phase')} 2)))) (and (< ({M}Abs` (- _u (* 0.5 {v('TW')}))) 21.0) (< ({M}Abs` (- _w 22.0)) 21.0))) {aset('TGrab','Finger',8)})
    (elif (and (< ({M}Abs` (- _u (- {v('TW')} (+ 4.0 (* 0.5 {v('TBig')}))))) (+ 2.5 (* 0.5 {v('TBig')}))) (< ({M}Abs` (- _w (- {v('TH')} (+ {v('TMid')} (+ 2.5 (* 0.5 {v('TBig')})))))) (+ 2.5 (* 0.5 {v('TBig')})))) {aset('TGrab','Finger',4)})
    (elif (and (< ({M}Abs` (- _u (- {v('TW')} (+ 4.0 (* 0.5 {v('TBig')}))))) (+ 2.5 (* 0.5 {v('TBig')}))) (< ({M}Abs` (- _w (- {v('TH')} (- {v('TMid')} (+ 2.5 (* 0.5 {v('TBig')})))))) (+ 2.5 (* 0.5 {v('TBig')})))) {aset('TGrab','Finger',5)})
    (elif (and (< ({M}Abs` (- _u (- {v('TW')} {sf(f"(+ 27.0 {v('TBig')})",f"(+ 4.0 (* 0.5 {v('TBig')}))",v('Phone'))}))) 22.0) (< ({M}Abs` (- _w (- {v('TH')} (+ {v('TMid')} {sf(f"(+ 2.5 (* 0.5 {v('TBig')}))",f"(+ 27.5 {v('TBig')})",v('Phone'))})))) 22.0)) (if (or (== {v('Mode')} 1) (== {v('Mode')} 20)) {aset('TGrab','Finger',7)}))
    (elif (and (not (and (and (or (== {v('Mode')} 2) (== {v('Mode')} 5)) (< (- (+ 108.0 (* 0.5 {v('TH')})) {v('TMid')}) 171.0)) (and (> (- _u (* 0.5 (- {v('TW')} 384.0))) 6.0) (> (- _w (* 0.5 (- {v('TH')} 216.0))) 170.0)))) (or (and (<= {v('Mode')} 1) (and (< ({M}Abs` _dx) (+ 8.0 (* 1.5 {v('TCell')}))) (< ({M}Abs` _dy) (+ 14.0 (* 1.5 {v('TCell')})))))
        (or (and (< ({M}Abs` _dx) (+ 1.0 (* 1.5 {v('TCell')}))) (< ({M}Abs` _dy) (* 0.5 {v('TCell')}))) (and (< ({M}Abs` _dy) (+ 1.0 (* 1.5 {v('TCell')}))) (< ({M}Abs` _dx) (* 0.5 {v('TCell')})))))) {aset('TGrab','Finger',10)})
    (elif (and (> _u 60.0) (< _u (- {v('TW')} 60.0))) {aset('TGrab','Finger',9)} {s('TapX',f"(- _u (* 0.5 (- {v('TW')} 384.0)))")} {s('TapY',f"(- _w (* 0.5 (- {v('TH')} 216.0)))")})))
  (if (== {ag('TGrab','Finger')} 10)
    (if (> (+ (* _dx _dx) (* _dy _dy)) 30.0)
      {s('TDir',si(si(3,0,'(< _dy 0.0)'),si(1,2,'(< _dx 0.0)'),f"(> ({M}Abs` _dy) ({M}Abs` _dx))"))} {aset('Btn',v('TDir'),1)})
    (elif (>= {ag('TGrab','Finger')} 4) {aset('Btn',ag('TGrab','Finger'),1)})))
; One tap on a row.  Lists where a choice costs something or shows details need a second tap
; ------------------------------------------------------------ Stoop Clash, the card game of the valley's front steps
; Forty cards a side.  One Beastkin fights and three wait on the bench (slots 0-3 yours, 4-7 theirs).  Attach a Spark a turn,
; evolve, attack.  Knock out four to win.  CPh: 0 deck, 1 first pick, 2 menu, 3 hand, 4 target, 5 attack, 6 look, 7 messages, 8 rival, 9 replace, 10 end, 11 leave, 12 turn over
(fn `StartCards`
  (params (Who :type Integer))
  {s('CWho','Who')} {s('CSc',0)} {s('OSc',0)} {s('CPh',0)} {s('CT',0.0)} {s('KEl',-1)} {s('KTurn',0)} {s('KSel',-1)} {s('KHit',-1)} {s('KBst',0)} {s('KAtt',0)} {s('KRet',0)}
  {clr('CDeck')} {clr('CHand')} {clr('OHand')} {clr('ODeck')} {clr('KQ')} {clr('KCnt')} {clr('KGu')}
  {' '.join(clr(a) for a in ('KMon','KHp','KEn','KEo','KSt','KNew'))}
  (for _i (range 8) {add('KMon',-1)} {' '.join(add(a,0) for a in ('KHp','KEn','KEo','KSt','KNew'))})
  (for _i (range 10) {add('KCnt',0)}) {add('KGu',0)} {add('KGu',0)}
  (for _i (range {ALL}) (if (> {ag('Dex','_i')} 0) {aset('KCnt',ag('Elem','_i'),f"(+ 1 {ag('KCnt',ag('Elem','_i'))})")}))
  (for _i (range 10) (if (or (< {v('KEl')} 0) (> {ag('KCnt','_i')} {ag('KCnt',f"({M}Max` 0 {v('KEl')})")})) {s('KEl','_i')}))
  {s('Cursor',v('KEl'))} {s('Msg','""')} {s('TalkTo',0)} {s('Mode',19)} {snd('S_Throw',.5,1.3)})
(fn `KDraw`
  (params (Who :type Integer) (Num :type Integer))
  (for _n (range Num)
    (if (== Who 0)
      (if (> {ln('CDeck')} 0) {add('CHand',ag('CDeck',f"(- {ln('CDeck')} 1)"))} ({AR}Array_Remove` {v('CDeck')} (- {ln('CDeck')} 1)))
      (else (if (> {ln('ODeck')} 0) {add('OHand',ag('ODeck',f"(- {ln('ODeck')} 1)"))} ({AR}Array_Remove` {v('ODeck')} (- {ln('ODeck')} 1)))))))
; Your deck: families you have caught, strongest first, in your element and your next best one; borrowed cards fill the gaps
(fn `KDeal`
  (locals (Sec :type Integer) (Good :type Boolean) (El :type Integer) (Cap :type Integer) (Nex :type Integer))
  (set `local.Sec` -1)
  (for _i (range 10) (if (and (!= _i {v('KEl')}) (and (> {ag('KCnt','_i')} 0) (or (< (`local.Sec`) 0) (> {ag('KCnt','_i')} {ag('KCnt',f"({M}Max` 0 (`local.Sec`))")})))) (set `local.Sec` _i)))
  {clr('CDeck')} {clr('ODeck')} {clr('CHand')} {clr('OHand')}
  (for _p (range 2)
    (set `local.El` {si(v('KEl'),'(`local.Sec`)','(== _p 0)')}) (set `local.Cap` {si(11,18,'(== _p 0)')})
    (if (>= (`local.El`) 0)
      (for _b (range {ln('CBa')})
        (if (and (== {ag('Elem',ag('CBa','_b'))} (`local.El`)) (and (> {ag('Dex',ag('CBa','_b'))} 0) (< {ln('CDeck')} (`local.Cap`))))
          {add('CDeck',ag('CBa','_b'))} {add('CDeck',ag('CBa','_b'))}
          (set `local.Nex` {ag('Evo',ag('CBa','_b'))})
          (if (and (> (`local.Nex`) 0) (> {ag('Dex',f"({M}Max` 0 (`local.Nex`))")} 0))
            {add('CDeck','(`local.Nex`)')} {add('CDeck','(`local.Nex`)')}
            (set `local.Nex` {ag('Evo',f"({M}Max` 0 (`local.Nex`))")})
            (if (and (> (`local.Nex`) 0) (> {ag('Dex',f"({M}Max` 0 (`local.Nex`))")} 0)) {add('CDeck','(`local.Nex`)')}))))))
  (for _i (range 20) (if (< {ln('CDeck')} 18) {add('CDeck',ag('CBo',f"(+ (* 3 {v('KEl')}) {mod('_i',3)})"))}))
  (for _i (range 30) (if (< {ln('CDeck')} 34) {add('CDeck',f"(+ 300 {si('(`local.Sec`)',v('KEl'),f'(and (>= (`local.Sec`) 0) (== {mod("_i",3)} 2))')})")}))
  (for _i (range 6) {add('CDeck','(+ 400 _i)')})
  (for _i (range 40) {add('ODeck',ag('COd',f"(+ (* 40 {v('CWho')}) _i)"))})
  ({AR}Array_Shuffle` {v('CDeck')}) ({AR}Array_Shuffle` {v('ODeck')})
  ; seven cards each, dealt again until there is a basic Beastkin to start with
  (for _w (range 2)
    (set `local.Good` false)
    (for _t (range 20)
      (if (not (`local.Good`))
        (if (== _w 0)
          (for _k (range {ln('CHand')}) {add('CDeck',ag('CHand','_k'))}) {clr('CHand')} (if (> _t 0) ({AR}Array_Shuffle` {v('CDeck')}))
          (else (for _k (range {ln('OHand')}) {add('ODeck',ag('OHand','_k'))}) {clr('OHand')} (if (> _t 0) ({AR}Array_Shuffle` {v('ODeck')}))))
        (`self.KDraw` _w 7)
        (for _k (range 7) (if (== {ag('CKs',si(ag('CHand','_k'),ag('OHand','_k'),'(== _w 0)'))} 0) (set `local.Good` true))))))
  {s('CPh',1)} {s('CT',0.0)} {s('Cursor',0)} {snd('S_Throw',.6,1.1)})
(fn `KPut`
  (params (Slt :type Integer) (Crd :type Integer))
  {aset('KMon','Slt','Crd')} {aset('KHp','Slt',ag('CHp','Crd'))} {aset('KEn','Slt',0)} {aset('KEo','Slt',0)} {aset('KSt','Slt',0)} {aset('KNew','Slt',1)} {snd('S_Throw',.6,1.3)})
; The active Beastkin trades places with one on the bench
(fn `KSwap`
  (params (Base :type Integer) (To :type Integer))
  {aset('KSt','Base',0)} {' '.join(f"({AR}Array_Swap` {v(a)} Base To)" for a in ('KMon','KHp','KEn','KEo','KNew'))} {snd('S_Throw',.5,.9)})
(fn `KLose`
  (params (Slt :type Integer) (Num :type Integer))
  {aset('KEn','Slt',f"({M}Max` 0 (- {ag('KEn','Slt')} Num))")} {aset('KEo','Slt',f"({M}Min` {ag('KEo','Slt')} {ag('KEn','Slt')})")})
; Play card number At from a hand onto slot To.  Whoever calls this has checked that it is allowed
(fn `KUse`
  (params (Who :type Integer) (At :type Integer) (To :type Integer))
  (locals (Crd :type Integer) (Hit :type Integer) (Who3 :type String))
  (set `local.Crd` {si(ag('CHand','At'),ag('OHand','At'),'(== Who 0)')}) (set `local.Who3` {ss('"You play "',cat(ag('CName',v('CWho')),'" plays "'),'(== Who 0)')})
  (if (== Who 0) ({AR}Array_Remove` {v('CHand')} At) (else ({AR}Array_Remove` {v('OHand')} At)))
  (if (< (`local.Crd`) 300)
    (if (== {ag('CKs','(`local.Crd`)')} 0) (`self.KPut` To (`local.Crd`)) {kq(cat(ag('CKn','(`local.Crd`)'),ss('" joins your bench."','" joins the rival bench."','(== Who 0)')))}
      (else
        {kq(cat(kn(ag('KMon','To')),'" evolves into "',ag('CKn','(`local.Crd`)'),'"!"'))}
        {aset('KHp','To',f"(+ {ag('KHp','To')} (- {ag('CHp','(`local.Crd`)')} {kfull('To')}))")} {aset('KMon','To','(`local.Crd`)')} {aset('KSt','To',0)} {aset('KNew','To',1)} {snd('S_Perk',.6,1.2)}))
    (elif (< (`local.Crd`) 400)
      {aset('KEn','To',f"(+ 1 {ag('KEn','To')})")} (if (== {ag('CKe','(`local.Crd`)')} {ag('CKe',ag('KMon','To'))}) {aset('KEo','To',f"(+ 1 {ag('KEo','To')})")})
      {s('KAtt',1)} {snd('S_Perk',.5,1.6)} {kq(cat(ag('CKn','(`local.Crd`)'),'" attached to "',kn(ag('KMon','To')),'"."'))})
    (else
      {kq(cat('(`local.Who3`)',ag('CKn','(`local.Crd`)'),'"."'))} {snd('S_Perk',.5,1.0)}
      (switch `int` (- (`local.Crd`) 400)
        (:`0` {aset('KHp','To',f"({M}Min` {kfull('To')} (+ 30 {ag('KHp','To')}))")})
        (:`1` (`self.KDraw` Who 3))
        (:`2` (`self.KSwap` (* 4 Who) To))
        (:`3` (`self.KLose` (- 4 (* 4 Who)) 1))
        (:`4`
          (set `local.Hit` -1)
          (if (== Who 0)
            (for _i (range {ln('CDeck')}) (if (== {ag('CKs',ag('CDeck','_i'))} 0) (set `local.Hit` _i)))
            (if (>= (`local.Hit`) 0) {add('CHand',ag('CDeck','(`local.Hit`)'))} {kq(cat('"You found "',kn(ag('CDeck','(`local.Hit`)')),'"."'))} ({AR}Array_Remove` {v('CDeck')} (`local.Hit`)) (else {kq('"No basic Beastkins are left in your deck."')}))
            (else
              (for _i (range {ln('ODeck')}) (if (== {ag('CKs',ag('ODeck','_i'))} 0) (set `local.Hit` _i)))
              (if (>= (`local.Hit`) 0) {add('OHand',ag('ODeck','(`local.Hit`)'))} ({AR}Array_Remove` {v('ODeck')} (`local.Hit`))))))
        (:`5` {s('KBst',20)})))))
; A new turn: draw a card, then act
(fn `KBegin`
  (params (Who :type Integer))
  {s('KTurn','Who')} {s('KAtt',si(1,0,f'''(and (== Who 1) (and (<= {ag('CTr',v('CWho'))} 2) (== ({M}RandomIntegerInRange` 0 2) 0)))'''))} {s('KRet',0)} {s('KBst',0)} {aset('KGu','Who',0)} (for _i (range 8) {aset('KNew','_i',0)})
  (if (<= {si(ln('CDeck'),ln('ODeck'),'(== Who 0)')} 0)
    {kq(ss('"Your deck is empty, so you cannot draw!"','"Their deck is empty, so they cannot draw!"','(== Who 0)'))} {s('KWon',si(-1,1,'(== Who 0)'))} {kgo(10)}
    (else
      (`self.KDraw` Who 1)
      (if (== Who 0) {kq(cat('"Your turn! You drew "',kn(ag('CHand',f"(- {ln('CHand')} 1)")),'"."'))} {kgo(2)}
        (else {kq(cat(ag('CName',v('CWho')),'" draws a card."'))} {kgo(8)})))))
; Between turns: a freeze wears off and sleepers flip a coin to wake
(fn `KEndT`
  (if (== {ag('KSt',f"(* 4 {v('KTurn')})")} 2) {aset('KSt',f"(* 4 {v('KTurn')})",0)})
  (for _i (range 2)
    (if (== {ag('KSt','(* 4 _i)')} 1)
      (if (== ({M}RandomIntegerInRange` 0 1) 1) {aset('KSt','(* 4 _i)',0)} {kq(cat('"Heads! "',kn(ag('KMon','(* 4 _i)')),'" wakes up."'))}
        (else {kq(cat('"Tails! "',kn(ag('KMon','(* 4 _i)')),'" stays asleep."'))}))))
  (`self.KBegin` (- 1 {v('KTurn')})))
(fn `KHitIt`
  (params (Who :type Integer) (Num :type Integer))
  (locals (Us :type Integer) (Foe4 :type Integer) (Hit :type Integer) (El :type Integer) (Rel :type Integer) (Flp :type Integer) (Pk :type Integer) (Top :type Integer))
  (set `local.Us` (* 4 Who)) (set `local.Foe4` (- 4 (`local.Us`))) (set `local.El` {ag('CKe',ag('KMon','(`local.Us`)'))}) (set `local.Flp` ({M}RandomIntegerInRange` 0 1))
  (set `local.Hit` (+ {ag('CDm',f"(+ (* 2 {ag('KMon','(`local.Us`)')}) Num)")} {v('KBst')}))
  {kq(cat(kn(ag('KMon','(`local.Us`)')),'" uses "',ag('MoveN',mi(ag('KMon','(`local.Us`)'),'(+ Num 1)')),'"!"'))}
  (if (== Num 1)
    (if (or (== (`local.El`) 0) (or (== (`local.El`) 3) (>= (`local.El`) 7))) (if (!= (`local.El`) 9) {kq(ss('"Coin flip: heads!"','"Coin flip: tails."','(== (`local.Flp`) 1)'))}))
    (switch `int` (`local.El`)
      (:`0` (if (== (`local.Flp`) 1) (set `local.Hit` (+ 20 (`local.Hit`)))))
      (:`1` {aset('KGu','Who',20)})
      (:`2` (if (> {ag('KEn','(`local.Foe4`)')} 0) (`self.KLose` (`local.Foe4`) 1) {kq(cat(kn(ag('KMon','(`local.Foe4`)')),'" loses a Spark."'))}))
      (:`3` (if (== (`local.Flp`) 1) {aset('KSt','(`local.Foe4`)',1)} {kq(cat(kn(ag('KMon','(`local.Foe4`)')),'" falls asleep."'))}))
      (:`4` {aset('KHp','(`local.Us`)',f"({M}Min` {kfull('(`local.Us`)')} (+ 20 {ag('KHp','(`local.Us`)')}))")})
      (:`5` (for _i (range 4) (if (>= {ag('KMon','(+ (`local.Us`) _i)')} 0) {aset('KHp','(+ (`local.Us`) _i)',f"({M}Min` {kfull('(+ (`local.Us`) _i)')} (+ 10 {ag('KHp','(+ (`local.Us`) _i)')}))")})))
      (:`6` (set `local.Hit` (+ 20 (`local.Hit`))) (`self.KLose` (`local.Us`) 1))
      (:`7` (if (== (`local.Flp`) 1) {aset('KGu','Who',999)}))
      (:`8` (if (== (`local.Flp`) 1) {aset('KSt','(`local.Foe4`)',2)} {kq(cat(kn(ag('KMon','(`local.Foe4`)')),'" is frozen stiff."'))}))
      (:`9` (`self.KDraw` Who 1))))
  (set `local.Rel` {ag('Chart',f"(+ (* 10 (`local.El`)) {ag('CKe',ag('KMon','(`local.Foe4`)'))})")})
  (if (== (`local.Rel`) 1) (set `local.Hit` (* 2 (`local.Hit`))) (elif (== (`local.Rel`) 2) (set `local.Hit` ({M}Max` 0 (- (`local.Hit`) 20)))))
  (if (>= {ag('KGu','(- 1 Who)')} 900) {kq('"It dodges the attack!"')} (elif (> {ag('KGu','(- 1 Who)')} 0) {kq('"Its guard takes 20 off."')}))
  (set `local.Hit` ({M}Max` 0 (- (`local.Hit`) {ag('KGu','(- 1 Who)')})))
  {kq(cat(ss('"Weakness! Double damage. "',ss('"It resists. "','""','(== (`local.Rel`) 2)'),'(== (`local.Rel`) 1)'),st('(`local.Hit`)'),'" damage."'))}
  {s('KHit','(`local.Foe4`)')} (if (> (`local.Hit`) 0) {snd('S_Hurt',.7,1.0)} (else {snd('S_Empty',.5)}))
  {aset('KHp','(`local.Foe4`)',f"({M}Max` 0 (- {ag('KHp','(`local.Foe4`)')} (`local.Hit`)))")}
  {kgo(12)}
  (if (<= {ag('KHp','(`local.Foe4`)')} 0)
    {kq(cat(kn(ag('KMon','(`local.Foe4`)')),'" is knocked out! "',ss('"You take a prize."','"They take a prize."','(== Who 0)')))} (`self.KDraw` Who 1)
    {aset('KMon','(`local.Foe4`)',-1)} {aset('KEn','(`local.Foe4`)',0)} {aset('KEo','(`local.Foe4`)',0)} {aset('KSt','(`local.Foe4`)',0)}
    (if (== Who 0) {s('CSc',f"(+ 1 {v('CSc')})")} (else {s('OSc',f"(+ 1 {v('OSc')})")}))
    (set `local.Pk` -1) (set `local.Top` -1)
    (for _i (range 3)
      (if (and (>= {ag('KMon','(+ (`local.Foe4`) (+ 1 _i))')} 0) (> (+ {ag('KHp','(+ (`local.Foe4`) (+ 1 _i))')} (* 25 {ag('KEn','(+ (`local.Foe4`) (+ 1 _i))')})) (`local.Top`)))
        (set `local.Pk` (+ (`local.Foe4`) (+ 1 _i))) (set `local.Top` (+ {ag('KHp','(+ (`local.Foe4`) (+ 1 _i))')} (* 25 {ag('KEn','(+ (`local.Foe4`) (+ 1 _i))')})))))
    (if (or (< (`local.Pk`) 0) (>= {si(v('CSc'),v('OSc'),'(== Who 0)')} 4))
      (if (< {si(v('CSc'),v('OSc'),'(== Who 0)')} 4) {kq(ss('"They have no Beastkins left to send in!"','"You have no Beastkins left to send in!"','(== Who 0)'))})
      {s('KWon',si(1,-1,'(== Who 0)'))} {s('CNext',10)}
      (elif (== Who 0) (`self.KSwap` 4 (`local.Pk`)) {kq(cat(ag('CName',v('CWho')),'" sends in "',kn(ag('KMon',4)),'"."'))})
      (else {s('CNext',9)}))))
; The rival does one thing, shows it, and is called again until it attacks or stops
(fn `KRival`
  (locals (At :type Integer) (To :type Integer) (Top :type Integer) (Val :type Integer) (Free :type Integer) (Crd :type Integer))
  (set `local.At` -1) (set `local.To` -1) (set `local.Top` 0) (set `local.Free` -1)
  (for _i (range 3) (if (and (< (`local.Free`) 0) (< {ag('KMon','(+ 5 _i)')} 0)) (set `local.Free` (+ 5 _i))))
  (for _h (range {ln('OHand')})
    (set `local.Crd` {ag('OHand','_h')})
    (if (== {ag('CKs','(`local.Crd`)')} 0) (if (and (> (`local.Free`) 0) (< (`local.Top`) 90)) (set `local.At` _h) (set `local.To` (`local.Free`)) (set `local.Top` 90))
      (elif (< (`local.Crd`) 300) (for _t (range 4) (if (and (>= {ag('KMon','(+ 4 _t)')} 0) (and (== {ag('KMon','(+ 4 _t)')} {ag('CPre','(`local.Crd`)')}) (and (== {ag('KNew','(+ 4 _t)')} 0) (< (`local.Top`) (- 100 _t))))) (set `local.At` _h) (set `local.To` (+ 4 _t)) (set `local.Top` (- 100 _t)))))
      (elif (< (`local.Crd`) 400)
        (if (== {v('KAtt')} 0)
          (for _t (range 4)
            (if (>= {ag('KMon','(+ 4 _t)')} 0)
              (set `local.Val` (+ {si(30,10,f"(== {ag('CKe',ag('KMon','(+ 4 _t)'))} {ag('CKe','(`local.Crd`)')})")} (+ {si(12,0,'(== _t 0)')} {si(25,0,f"(not {kcan('(+ 4 _t)',1)})")})))
              (if (> (`local.Val`) (`local.Top`)) (set `local.At` _h) (set `local.To` (+ 4 _t)) (set `local.Top` (`local.Val`)))))))
      (elif (== (`local.Crd`) 400) (if (and (<= (+ 30 {ag('KHp',4)}) {kfull(4)}) (< (`local.Top`) 80)) (set `local.At` _h) (set `local.To` 4) (set `local.Top` 80)))
      (elif (== (`local.Crd`) 401) (if (and (<= {ln('OHand')} 4) (and (> {ln('ODeck')} 6) (< (`local.Top`) 85))) (set `local.At` _h) (set `local.To` 4) (set `local.Top` 85)))
      (elif (== (`local.Crd`) 403) (if (and (> {ag('KEn',0)} 0) (< (`local.Top`) 70)) (set `local.At` _h) (set `local.To` 0) (set `local.Top` 70)))
      (elif (== (`local.Crd`) 404) (if (and (> (`local.Free`) 0) (< (`local.Top`) 75)) (set `local.At` _h) (set `local.To` 4) (set `local.Top` 75)))
      (elif (== (`local.Crd`) 405) (if (and (== {v('KBst')} 0) (and (and (== {ag('KSt',4)} 0) {kcan(4,0)}) (< (`local.Top`) 9))) (set `local.At` _h) (set `local.To` 4) (set `local.Top` 9)))))
  (if (>= (`local.At`) 0) (`self.KUse` 1 (`local.At`) (`local.To`)) {kgo(8)}
    (elif (and (== {ag('KSt',4)} 0) {kcan(4,0)}) (`self.KHitIt` 1 {si(1,0,kcan(4,1))}))
    (else
      (set `local.To` -1)
      (if (and (== {v('KRet')} 0) (and (== {ag('KSt',4)} 0) (>= {ag('KEn',4)} {ag('CRe',ag('KMon',4))}))) (for _t (range 3) (if {kcan('(+ 5 _t)',0)} (set `local.To` (+ 5 _t)))))
      (if (> (`local.To`) 0)
        (`self.KLose` 4 {ag('CRe',ag('KMon',4))}) (`self.KSwap` 4 (`local.To`)) {s('KRet',1)} {kq(cat(ag('CName',v('CWho')),'" switches to "',kn(ag('KMon',4)),'"."'))} {kgo(8)}
        (else {kq(cat(ag('CName',v('CWho')),'" ends the turn."'))} {kgo(12)})))))
(fn `KOver`
  (locals (Won2 :type Integer) (Pay :type Integer) (Cnt :type Integer))
  (if (> {v('KWon')} 0)
    (set `local.Won2` {ag('CWin',v('CWho'))}) (set `local.Pay` {si(40,f"(+ 150 (* 60 {ag('CTr',v('CWho'))}))",'(> (`local.Won2`) 0)')})
    {aset('CWin',v('CWho'),'(+ 1 (`local.Won2`))')} {s('Coins',f"(+ {v('Coins')} (`local.Pay`))")}
    (set `local.Cnt` 0) (for _i (range 20) (if (> {ag('CWin','_i')} 0) (set `local.Cnt` (+ 1 (`local.Cnt`)))))
    (if (== (`local.Won2`) 0) {s('Treats',f"({M}Min` 20 (+ {v('Treats')} 2))")} (if (== (`local.Cnt`) 20) {s('Coins',f"(+ {v('Coins')} 4000)")}))
    {snd('S_Catch',.7)} (`self.SaveGame`)
    {say(cat(ag('CName',v('CWho')),'": Well played! Here are "',st('(`local.Pay`)'),'" Deth Dollars, fair and square."'),ss(ss('"That was the last of the twenty! Everyone chips in 4000 Deth Dollars. You are the champion of every stoop."',cat('"You also get two Beast treats. You have beaten "',st('(`local.Cnt`)'),'" of 20 card players."'),'(== (`local.Cnt`) 20)'),'"Come back any time. I like losing to good company."','(== (`local.Won2`) 0)'),who=ag('CNp',v('CWho')))}
    (else {snd('S_Empty',.7)} {say(cat(ag('CName',v('CWho')),'": My game! Catch more Beastkins of one element, and your deck gets stronger too."'),who=ag('CNp',v('CWho')))})))
; You pressed OK on a card in your hand
(fn `KPlay`
  (locals (Crd :type Integer) (Free :type Integer) (Hit :type Integer))
  (set `local.Crd` {handc(v('Cursor'))}) (set `local.Free` -1) (set `local.Hit` -1)
  (for _i (range 3) (if (and (< (`local.Free`) 0) (< {ag('KMon','(+ 1 _i)')} 0)) (set `local.Free` (+ 1 _i))))
  {s('KSel',v('Cursor'))} {clr('KQ')}
  (if (< (`local.Crd`) 0) {s('CPh',2)}
    (elif (== {ag('CKs','(`local.Crd`)')} 0) (if (< (`local.Free`) 0) {kno('"Your bench is full."')} (else (`self.KUse` 0 {v('KSel')} (`local.Free`)) {kgo(2)})))
    (elif (< (`local.Crd`) 300)
      (for _i (range 4) (if (and (< (`local.Hit`) 0) (and (== {ag('KMon','_i')} {ag('CPre','(`local.Crd`)')}) (== {ag('KNew','_i')} 0))) (set `local.Hit` _i)))
      (if (< (`local.Hit`) 0) {kno(cat('"It evolves from "',kn(ag('CPre','(`local.Crd`)')),'" that has been in play since last turn."'))} (else {s('CPh',4)} {s('CT',0.0)} {s('Cursor','(`local.Hit`)')})))
    (elif (< (`local.Crd`) 400) (if (== {v('KAtt')} 1) {kno('"You can attach one Spark each turn."')} (else {s('CPh',4)} {s('CT',0.0)} {s('Cursor',0)})))
    (elif (== (`local.Crd`) 400) {s('CPh',4)} {s('CT',0.0)} {s('Cursor',0)})
    (elif (== (`local.Crd`) 402) (if (and (< {ag('KMon',1)} 0) (and (< {ag('KMon',2)} 0) (< {ag('KMon',3)} 0))) {kno('"Your bench is empty."')} (else {s('CPh',4)} {s('CT',0.0)} {s('Cursor',1)})))
    (elif (and (== (`local.Crd`) 403) (<= {ag('KEn',4)} 0)) {kno('"The active rival has no Sparks."')})
    (else (`self.KUse` 0 {v('KSel')} 0) {kgo(2)})))
; You pressed OK on one of your own Beastkins.  KSel is the card being played, or -2 for a retreat
(fn `KAim`
  (locals (Crd :type Integer) (To :type Integer) (Good :type Boolean))
  (set `local.Crd` {si(handc(v('KSel')),-2,f"(>= {v('KSel')} 0)")}) (set `local.To` {v('Cursor')}) (set `local.Good` (>= {ag('KMon',v('Cursor'))} 0))
  (if (and (< (`local.Crd`) 300) (and (>= (`local.Crd`) 0) (or (!= {ag('KMon',v('Cursor'))} {ag('CPre',f"({M}Clamp` (`local.Crd`) 0 255)")}) (> {ag('KNew',v('Cursor'))} 0)))) (set `local.Good` false))
  (if (and (== (`local.Crd`) 400) (>= {ag('KHp',v('Cursor'))} {kfull(v('Cursor'))})) (set `local.Good` false))
  (if (and (or (== (`local.Crd`) 402) (== (`local.Crd`) -2)) (== (`local.To`) 0)) (set `local.Good` false))
  (if (not (`local.Good`)) {snd('S_Empty',.5)}
    (elif (== (`local.Crd`) -2) {clr('KQ')} (`self.KLose` 0 {ag('CRe',ag('KMon',0))}) (`self.KSwap` 0 (`local.To`)) {s('KRet',1)} {kq(cat('"Come in, "',kn(ag('KMon',0)),'"!"'))} {kgo(2)})
    (else {clr('KQ')} (`self.KUse` 0 {v('KSel')} (`local.To`)) {kgo(2)})))
(fn `TickCards`
  (params (Dt :type Float))
  (locals (Top :type Integer) (At :type Integer) (Yes :type Boolean))
  {s('CT',f"(+ {v('CT')} Dt)")} (set `local.Yes` (and {v('Ok')} (> {v('CT')} 0.15)))
  (switch `int` {v('CPh')}
    (:`0`
      {s('Cursor',mod(f"(+ (+ {v('Cursor')} (+ {v('NavX')} (* 5 {v('NavY')}))) 10)",10))} {s('KEl',v('Cursor'))}
      (if {v('Back')} {s('CPh',11)} (elif (`local.Yes`) (`self.KDeal`))))
    (:`1`
      {wrap('Cursor',7)}
      (if (`local.Yes`)
        (if (!= {ag('CKs',ag('CHand',v('Cursor')))} 0) {kno('"Start with a basic Beastkin."')}
          (else
            (`self.KPut` 0 {ag('CHand',v('Cursor'))}) ({AR}Array_Remove` {v('CHand')} {v('Cursor')})
            (set `local.Top` -1) (set `local.At` 0)
            (for _i (range {ln('OHand')}) (if (and (== {ag('CKs',ag('OHand','_i'))} 0) (> {ag('CHp',f"({M}Clamp` {ag('OHand','_i')} 0 255)")} (`local.Top`))) (set `local.At` _i) (set `local.Top` {ag('CHp',f"({M}Clamp` {ag('OHand','_i')} 0 255)")})))
            (`self.KPut` 4 {ag('OHand','(`local.At`)')}) ({AR}Array_Remove` {v('OHand')} (`local.At`)) {clr('KQ')}
            {kq(cat(ag('CName',v('CWho')),'" starts with "',kn(ag('KMon',4)),'"."'))} (set `local.At` ({M}RandomIntegerInRange` 0 1))
            {kq(ss('"Coin flip: heads! You go first."','"Coin flip: tails. They go first."','(== (`local.At`) 0)'))} (`self.KBegin` (`local.At`))))))
    (:`2`
      {s('Cursor',mod(f"(+ (+ {v('Cursor')} (+ {v('NavX')} (* 3 {v('NavY')}))) 6)",6))} {s('KSel',-1)}
      (if {v('Back')} {s('CPh',11)} {s('CT',0.0)})
      (if (and (`local.Yes`) (== {v('CPh')} 2)) {clr('KQ')} {s('CT',0.0)} {snd('S_Hit',.4,1.2)}
        (switch `int` {v('Cursor')}
          (:`0` (if (> {ln('CHand')} 0) {s('CPh',3)} {s('Cursor',0)} (else {kno('"Your hand is empty."')})))
          (:`1` {s('CPh',5)} {s('Cursor',0)})
          (:`2` {s('CPh',6)} {s('Cursor',4)})
          (:`3`
            (if (== {v('KRet')} 1) {kno('"You can retreat once each turn."')}
              (elif (> {ag('KSt',0)} 0) {kno('"It cannot move right now."')})
              (elif (< {ag('KEn',0)} {ag('CRe',ag('KMon',0))}) {kno(cat('"Retreating costs "',st(ag('CRe',ag('KMon',0))),ss('" Spark."','" Sparks."',f"(== {ag('CRe',ag('KMon',0))} 1)")))})
              (elif (and (< {ag('KMon',1)} 0) (and (< {ag('KMon',2)} 0) (< {ag('KMon',3)} 0))) {kno('"Your bench is empty."')})
              (else {s('KSel',-2)} {s('CPh',4)} {s('Cursor',1)})))
          (:`4` {s('CPh',12)})
          (:`5` {s('CPh',11)}))))
    (:`3`
      (if (> {ln('CHand')} 0) {s('Cursor',mod(f"(+ (+ {v('Cursor')} {v('NavY')}) {ln('CHand')})",f"({M}Max` 1 {ln('CHand')})"))})
      (if {v('Back')} {s('CPh',2)} {s('Cursor',0)} {s('CT',0.0)} (elif (`local.Yes`) (`self.KPlay`))))
    (:`4`
      {s('Cursor',mod(f"(+ (+ {v('Cursor')} (+ {v('NavX')} {v('NavY')})) 4)",4))}
      (if {v('Back')} {s('CPh',si(3,2,f"(>= {v('KSel')} 0)"))} {s('Cursor',f"({M}Max` 0 {v('KSel')})")} {s('CT',0.0)} (elif (`local.Yes`) (`self.KAim`))))
    (:`5`
      {wrap('Cursor',2)}
      (if {v('Back')} {s('CPh',2)} {s('Cursor',1)} {s('CT',0.0)}
        (elif (`local.Yes`)
          (if (> {ag('KSt',0)} 0) {kno(ss('"It is fast asleep."','"It is frozen stiff."',f"(== {ag('KSt',0)} 1)"))}
            (elif {kcan(0,v('Cursor'))} {clr('KQ')} (`self.KHitIt` 0 {v('Cursor')}))
            (else {kno(cat('"Needs "',st(ag('CCo',f"(+ (* 2 {ag('KMon',0)}) {v('Cursor')})")),'" Sparks, "',st(ag('CNe',f"(+ (* 2 {ag('KMon',0)}) {v('Cursor')})")),'" of its own element."'))})))))
    (:`6`
      {s('Cursor',mod(f"(+ (+ {v('Cursor')} (+ {v('NavX')} (* 4 {v('NavY')}))) 8)",8))}
      (if (or {v('Back')} (`local.Yes`)) {s('CPh',2)} {s('Cursor',2)} {s('CT',0.0)}))
    (:`7`
      (if (or (<= {ln('KQ')} 0) (or (and {v('Ok')} (> {v('CT')} 0.12)) (> {v('CT')} 1.7)))
        (if (> {ln('KQ')} 0) ({AR}Array_Remove` {v('KQ')} 0))
        {s('CT',0.0)} {s('KHit',-1)}
        (if (<= {ln('KQ')} 0) {s('CPh',v('CNext'))} (if (or (== {v('CNext')} 2) (== {v('CNext')} 9)) {s('Cursor',si(0,1,f"(== {v('CNext')} 2)"))}) (if (== {v('CNext')} 3) {s('Cursor',f"({M}Clamp` {v('Cursor')} 0 ({M}Max` 0 (- {ln('CHand')} 1)))")}))))
    (:`8` (if (> {v('CT')} 0.25) {clr('KQ')} (`self.KRival`)))
    (:`9`
      {s('Cursor',f"(+ 1 {mod('(+ (+ '+v('Cursor')+' (+ '+v('NavX')+' '+v('NavY')+')) 2)',3)})")}
      (if (`local.Yes`) (if (>= {ag('KMon',v('Cursor'))} 0) {clr('KQ')} (`self.KSwap` 0 {v('Cursor')}) {kq(cat('"Your turn to shine, "',kn(ag('KMon',0)),'"!"'))} {kgo(12)} (else {snd('S_Empty',.5)}))))
    (:`10` (`self.KOver`))
    (:`11`
      (if (`local.Yes`) {say(cat(ag('CName',v('CWho')),'": Another time, then. The table is not going anywhere."'),who=ag('CNp',v('CWho')))}
        (elif {v('Back')} {s('CPh',si(2,0,f"(>= {ag('KMon',0)} 0)"))} {s('Cursor',si(0,v('KEl'),f"(>= {ag('KMon',0)} 0)"))} {s('CT',0.0)})))
    (:`12` {clr('KQ')} (`self.KEndT`))))
(fn `TapRow`
  (params (To :type Integer) (Two :type Boolean))
  (if (== {v('Cursor')} To) {s('Ok','true')}
    (else {s('Cursor','To')} {s('Msg','""')} {s('Arm',0)} {s('Confirming','false')}
      (if Two {snd('S_Hit',.3,1.4)} (else {s('Ok','true')})))))
; A tap on the picture, in its own 384 x 216 units, handed to the screen that is open
(fn `TapPic`
  (params (AtX :type Float) (AtY :type Float))
  (if (== {v('Mode')} 21) (if {tpin(8,190,26,152)} {tprow(tpcell('AtY',26,42),'true')} (elif {tpin(196,380,26,150)} (if (< {tpcell('AtY',26,12.4)} {ln('PSpecies')}) {tprow(f"(+ 3 {tpcell('AtY',26,12.4)})",'true')}))))
  (switch `int` {v('Mode')}
    (:`0`
      (if (> {v('SlotStep')} 0) (if {tpin(62,322,110,194)}
          (if (and (and (== {v('SlotStep')} 3) {v('Confirming')}) (== {tpcell('AtY',110,28)} {v('Cursor')}))
            (bind _ta {si(0,1,'(< AtX 196.0)')})
            (if (== _ta {v('Arm')}) {s('Ok','true')} (else {s('Arm','_ta')} {snd('S_Hit',.3,1.4)}))
            (else {tprow(tpcell('AtY',110,28),"(> (`self.SlotStep`) 1)")})))
        (elif {tpin(122,262,127,187)} (if (< {tpcell('AtY',127,15)} {si(4,2,v('HasSave'))}) {tprow(tpcell('AtY',127,15))}))))
    (:`1` {s('TapN',-1)})
    (:`2` (`self.TapFight` AtX AtY))
    (:`3` {s('TapN',-1)})
    (:`4` (`self.TapMenu` AtX AtY))
    (:`5` {s('TapN',-1)})
    (:`6` {s('TapN',-1)})
    (:`7`
      (if {tpin(172,378,23,188)}
        {s('Cursor',tpcell('AtY',23,15))}
        (if (> {v('Cursor')} 8) {s('Ok','true')}
          (elif (> AtX 310.0) {s('NavX',1)}) (elif (> AtX 250.0) {s('NavX',-1)}))))
    (:`8` (`self.TapShop` AtX AtY))
    (:`9`
      (if (not {v('Fly')})
        {s('TapN',-1)}
        (for _i (range 13) (if (and (< ({M}Abs` (- AtX {fl(ag('MapX','_i'))})) 11.0) (< ({M}Abs` (- AtY {fl(ag('MapY','_i'))})) 11.0)) {s('TapN','_i')}))
        (if (>= {v('TapN')} 0) {tprow(v('TapN'),'true')} (elif {tpin(6,378,182,212)} {s('Ok','true')}))))
    (:`10` (`self.TapPuzzle` AtX AtY))
    (:`11` {s('TapN',-1)})
    (:`12` {s('TapN',-1)})
    (:`13` {s('TapN',-1)})
    (:`14` {s('TapN',-1)})
    (:`15` {s('TapN',-1)})
    (:`16` (if {tpin(21,361,69,181)} {tprow(f"(+ (* 10 {tpcell('AtY',69,16)}) {tpcell('AtX',21,34)})")}))
    (:`17` (if {tpin(8,380,30,154)} {tprow(tpcell('AtX',8,124),'true')}))
    (:`18` {s('TapN',-1)})
    (:`19`
      (switch `int` {v('CPh')}
        (:`0` (if {tpin(22,362,92,148)} {tprow(f"(+ (* 5 {tpcell('AtY',92,28)}) {tpcell('AtX',22,68)})",'true')}))
        (:`1` (if {tpin(6,190,24,150)} {tprow(f"({M}Min` 6 {tpcell('AtY',24,18)})",'true')}))
        (:`2` (if {tpin(6,378,176,214)} {tprow(f"(+ (* 3 {tpcell('AtY',176,19)}) {tpcell('AtX',6,124)})")}))
        (:`3` (if {tpin(6,190,24,150)} (if (< (+ {si(f"({M}Max` 0 (- {v('Cursor')} 6))",0,f"(> {v('Cursor')} 6)")} {tpcell('AtY',24,18)}) {ln('CHand')}) {tprow(f"(+ {si(f'(- {v("Cursor")} 6)',0,f'(> {v("Cursor")} 6)')} {tpcell('AtY',24,18)})",'true')}) (else {s('Back','true')})))
        (:`4` (if {tpin(6,160,80,150)} {tprow(si(0,f"(+ 1 ({M}Clamp` {tpcell('AtX',6,32)} 0 2))",'(>= AtX 102.0)'),'true')} (else {s('Back','true')})))
        (:`5` (if {tpin(6,378,158,214)} {tprow(tpcell('AtY',158,28),'true')} (else {s('Back','true')})))
        (:`6` {s('Back','true')})
        (:`7` {s('Ok','true')})
        (:`8` {s('TapN',-1)})
        (:`9` (if {tpin(6,102,80,150)} {tprow(f"(+ 1 {tpcell('AtX',6,32)})",'true')}))
        (:`10` {s('TapN',-1)})
        (:`11` (if (< AtX 192.0) {s('Ok','true')} (else {s('Back','true')})))
        (:`12` {s('TapN',-1)})))))
(fn `TapMenu`
  (params (AtX :type Float) (AtY :type Float))
  (switch `int` {v('Sub')}
    (:`0` (if {tpin(236,374,9,206)}
      (bind _r ({M}Min` {si(8,10,v('Phone'))} {tpcell('AtY',16,17)}))
      (if (== _r 1) {s('Cursor',1)}
        ; the volume bar goes to where it was touched
        (if (> AtX 304.0) {s('Volume',f"(* 0.1 ({M}Conv_IntToDouble` ({M}Round` (* 10.0 ({M}FClamp` (/ (- AtX 312.0) 48.0) 0.0 1.0)))))")} {VOL} {snd('S_Hit',.4,1.2)})
        (else {tprow('_r')}))
      (elif {tpin(10,230,170,210)} {s('Sub',11)} {s('Cursor',0)} {s('FxT',0.0)} {s('Msg','""')} {snd('S_Hit',.4,1.2)})))
    (:`1`
      (if (== {v('NoteO')} 1) (if (and (> AtX 110.0) (< AtX 274.0)) {s('Ok','true')} (else {s('NavX',si(1,-1,'(>= AtX 192.0)'))}))
        (elif (> {v('TeamO')} 0)
        (bind _px (+ 60.0 (* 184.0 {fl(div(v('Cursor'),5))}))) (bind _py ({M}FMin` 127.0 (+ 46.0 (* 36.0 {fl(mod(v('Cursor'),5))}))))
        (if (and (and (>= AtX _px) (< AtX (+ _px 126.0))) (and (>= AtY _py) (< AtY (+ _py 79.0))))
          (bind _o (+ 1 {tpcell('AtY',0,11).replace('(- AtY 0.0)','(- AtY (+ _py 20.0))')}))
          (if (and (>= _o 1) (<= _o 5))
            (if (!= _o {v('TeamO')}) {s('TeamO','_o')} {s('Arm',0)})
            {s('Ok','true')})
          (else {s('Back','true')})))
        (elif {tpin(10,374,24,204)}
          (bind _tn (+ (* 5 {tpcell('AtX',10,184)}) {tpcell('AtY',24,36)}))
          (if (< _tn {ln('PHP')}) {tprow('_tn')}))))
    (:`2`
      (if (== {v('NoteO')} 1) (if (and (> AtX 110.0) (< AtX 274.0)) {s('Ok','true')} (else {s('NavX',si(1,-1,'(>= AtX 192.0)'))}))
        (elif {tpin(20,370,26,166)}
          (bind _nn (+ (* 40 {div(v('Note'),40)}) (+ (* 10 {tpcell('AtY',26,35)}) {tpcell('AtX',20,35)})))
          (if (== _nn {v('Note')}) {s('Ok','true')} (elif (< _nn {ALL}) {s('Note','_nn')} {s('Msg','""')} {snd('S_Hit',.3,1.4)})))
        (elif {tpin(290,376,4,26)} {s('Note',mod(f"(+ (* 40 {div(v('Note'),40)}) 40)",280))} {s('Msg','""')} {snd('S_Hit',.4,1.2)})))
    (:`3`
      (if (== {v('NoteO')} 1) (if (and (> AtX 110.0) (< AtX 274.0)) {s('Ok','true')} (else {s('NavX',si(1,-1,'(>= AtX 192.0)'))}))
        (elif {tpin(8,374,191,212)} {s('MBtn',f"({M}Clamp` {tpcell('AtX',8,52)} 0 6)")} {s('Ok','true')})
        (elif {tpin(272,380,2,19)}
        {s('Page',si(si(f"(- {v('Page')} 1)",div(ln('SHP'),40),f"(> {v('Page')} 0)"),si(f"(+ {v('Page')} 1)",0,f"(< {v('Page')} {div(ln('SHP'),40)})"),'(< AtX 326.0)'))} {s('Arm',0)} {s('Msg','""')} {snd('S_Hit',.4,1.2)})
        (elif (or {tpin(9,83,19,169)} {tpin(97,377,19,169)})
          (bind _gr {tpcell('AtY',19,30)}) (bind _gc {si(tpcell('AtX',9,37),f"(+ 2 {tpcell('AtX',97,35)})",'(< AtX 90.0)')})
          {s('MBtn',-1)}
          (if (and (== _gr {v('GR')}) (== _gc {v('GC')})) {s('Ok','true')}
            (else {s('GR','_gr')} {s('GC','_gc')} {s('Arm',0)} {s('Msg','""')} {snd('S_Hit',.3,1.4)})))))
    (:`4`
      (if {tpin(256,374,24,166)} {s('Ok','true')}
        (elif {tpin(10,254,26,164)} {tprow(f"({M}Min` 57 (+ (* 12 {div(v('Cursor'),12)}) (+ (* 6 {tpcell('AtX',10,122)}) {tpcell('AtY',26,23)})))",'true')})
        (elif {tpin(190,290,4,24)} {s('Cursor',mod(f"(+ (* 12 {div(v('Cursor'),12)}) 12)",60))} {s('Msg','""')} {snd('S_Hit',.4,1.2)})))
    (:`5` (if {tpin(4,134,22,162)} {tprow(f"({M}Min` 13 {tpcell('AtY',22,9.8)})")} (elif {tpin(184,332,24,130)} {s('Ok','true')})))
    (:`11` (if {tpin(16,196,28,160)} {s('Cursor',f"(+ (* 5 {tpcell('AtY',28,44)}) ({M}Min` 4 {tpcell('AtX',16,36)}))")} {snd('S_Hit',.3,1.4)}))
    (:`12` (if {tpin(8,182,28,148)} {tprow(f"({M}Min` 4 {tpcell('AtY',28,24)})",'true')}
      (elif {tpin(190,376,84,140)} {s('NavX',si(1,-1,'(>= AtX 283.0)'))})
      (elif {tpin(190,376,140,166)} {s('Ok','true')})))
    (:`13` (if {tpin(8,172,26,162)} {tprow(f"({M}Min` 16 (+ ({M}Clamp` (- {v('Cursor')} 5) 0 6) {tpcell('AtY',26,12)}))",'true')}))
    (:`14` (if {tpin(12,182,26,186)} {tprow(si(f"({M}Min` 8 {tpcell('AtY',26,14)})",f"({M}Clamp` (+ 9 {tpcell('AtY',156,14)}) 9 10)",'(< AtY 154.0)'))}))
    (:`10` (if {tpin(4,134,25,126)} {tprow(f"({M}Min` 8 {tpcell('AtY',25,11.2)})")}))
    (:`6`
      (if {tpin(48,336,39,129)}
        {s('Cursor',tpcell('AtY',39,18))}
        (if (or (== {v('Cursor')} 0) (== {v('Cursor')} 4)) (if (> AtX 140.0) {s('NavX',si(1,-1,'(> AtX 190.0)'))})
          (elif (and (> AtX 140.0) (< AtX 284.0)) {aset('Theme',f"(+ (* 3 {v('Part')}) (- {v('Cursor')} 1))",f"({M}Clamp` ({M}Round` (* 255.0 (/ (- AtX 148.0) 128.0))) 0 255)")}))
        (elif {tpin(54,334,134,158)} {s('Part',f"({M}Clamp` {tpcell('AtX',54,70)} 0 3)")} {snd('S_Hit',.3,1.4)})))
    (:`7` {s('NavX',si(1,-1,'(>= AtX 192.0)'))})
    (:`8` (if {tpin(8,186,26,206)} (bind _ml {sel(f"({M}Clamp` (+ ({M}Clamp` (- {sel(v('Cursor'),MAT)} 7) 0 19) {tpcell('AtY',26,12)}) 0 33)",[r_ for r_,_ in MLINES])}) (if (>= _ml 0) {tprow('_ml')}) (elif {tpin(194,376,36,126)} {s('NavX',si(1,-1,'(>= AtX 285.0)'))})))
    (:`9`
      (if {tpin(18,224,28,184)} {tprow(tpcell('AtY',28,26),'true')}
        (elif (and (> {v('Cursor')} 0) {tpin(242,362,152,172)})
          (if (> {ag('Rides',f"({M}Max` 0 (- {v('Cursor')} 1))")} 0) {aset('RideC',f"({M}Max` 0 (- {v('Cursor')} 1))",tpcell('AtX',242,20))} {snd('S_Hit',.4,1.3)}))))))
; Shops: tap an item to look at it, then tap it or its picture to buy
(fn `TapShop`
  (params (AtX :type Float) (AtY :type Float))
  (if {tpin(222,380,4,154)} {s('Ok','true')}
    (elif {tpin(200,380,184,212)} {s('RideKey','true')})
    (elif {tpin(10,214,24,144)}
      (bind _top {si(f"({M}Clamp` (- {v('Cursor')} 2) 0 {si(23,22,'(== '+v('Shop')+' 0)')})",si(f"({M}Clamp` (- {v('Cursor')} 2) 0 {si(8,si(3,si(11,1,'(== '+v('Shop')+' 5)'),'(== '+v('Shop')+' 4)'),'(== '+v('Shop')+' 2)')})",0,f"(or (== {v('Shop')} 2) (>= {v('Shop')} 4))"),f"(< {v('Shop')} 2)")})
      (bind _it (+ _top {tpcell('AtY',24,24)}))
      (if (< _it {sel(v('Shop'),[28,27,13,5,8,16,6])}) {tprow('_it','true')}))))
; Battle menus
(fn `TapFight`
  (params (AtX :type Float) (AtY :type Float))
  (switch `int` {v('Phase')}
    (:`0` {s('TapN',-1)})
    (:`1` (if {tpin(4,152,40,64)} {s('MvOff',f"(- 1 {v('MvOff')})")} {snd('S_Hit',.4,1.5)} (elif {tpin(200,378,174,206)} {tprow(f"(+ (* 3 {tpcell('AtY',174,16)}) ({M}Min` 2 {tpcell('AtX',200,58)}))")})))
    (:`2` (if {tpin(4,152,40,64)} {s('MvOff',f"(- 1 {v('MvOff')})")} {snd('S_Hit',.4,1.5)} (elif {tpin(12,282,175,208)} {tprow(f"(+ (* 3 {tpcell('AtY',175,11)}) {tpcell('AtX',12,90)})")})))
    (:`3` {s('TapN',-1)})
    (:`4` (if {tpin(10,374,24,204)}
      (bind _bn (+ (* 5 {tpcell('AtX',10,184)}) {tpcell('AtY',24,36)}))
      (if (< _bn {ln('PHP')}) {tprow('_bn','true')})))
    (:`5` (if {tpin(12,378,175,208)}
      (bind _sn (+ (* 3 {tpcell('AtX',12,122)}) {tpcell('AtY',175,11)}))
      (if (< _sn 7) {tprow('_sn')})))
    (:`6` (if {tpin(12,248,176,208)} {tprow(f"(+ (* 2 {tpcell('AtY',176,16)}) {tpcell('AtX',12,118)})")}))
    (:`7` (if {tpin(196,378,114,165)} {tprow(tpcell('AtY',114,17))}))
    (:`8`
      (bind _pg (* 6 {div(v('Cursor'),6)}))
      (if {tpin(12,256,175,208)}
        (bind _wn (+ _pg (+ (* 3 {tpcell('AtX',12,122)}) {tpcell('AtY',175,11)})))
        (if (< _wn {ln('OwnList')}) {tprow('_wn')})
        (elif {tpin(256,378,170,212)} {s('Cursor',si('(+ _pg 6)',0,f"(< (+ _pg 6) {ln('OwnList')})"))} {snd('S_Hit',.4,1.2)})))
    (:`9` {s('NavX',si(1,-1,'(>= AtX 192.0)'))})))
; Puzzles: slide the stone, flip the lamp, play the pad or turn the number that was touched
(fn `TapPuzzle`
  (params (AtX :type Float) (AtY :type Float))
  (switch `int` {v('PKind')}
    (:`0` (if {tpin(14,206,12,204)}
      (bind _cz (/ 192.0 {fl(v('PN'))}))
      (bind _ts (+ (* {v('PN')} ({M}Clamp` ({M}FFloor` (/ (- AtY 12.0) _cz)) 0 (- {v('PN')} 1))) ({M}Clamp` ({M}FFloor` (/ (- AtX 14.0) _cz)) 0 (- {v('PN')} 1))))
      (if (== _ts {v('PSel')}) {s('Back','true')} (elif (!= _ts {v('PB')}) {s('PSel','_ts')} {snd('S_Hit',.25,1.4)}))))
    (:`1` (if {tpin(22,198,20,196)}
      (bind _lz (/ 176.0 {fl(v('PN'))}))
      {s('PB',f"(+ (* {v('PN')} ({M}FFloor` (/ (- AtY 20.0) _lz))) ({M}FFloor` (/ (- AtX 22.0) _lz)))")} {s('Ok','true')}))
    (:`2`
      (if {tpin(28,186,26,184)}
        (bind _dx (- AtX 107.0)) (bind _dy (- AtY 105.0))
        (if (> (+ ({M}Abs` _dx) ({M}Abs` _dy)) 26.0)
          (if (> ({M}Abs` _dx) ({M}Abs` _dy)) {s('NavX',si(1,-1,'(> _dx 0.0)'))} (else {s('NavY',si(1,-1,'(> _dy 0.0)'))})))
        (elif {tpin(220,376,8,208)} {s('Ok','true')})))
    (:`3`
      (if {tpin(24,200,18,64)} {s('PB',tpcell('AtX',24,44))} {s('NavY',si(-1,1,'(< AtY 40.0)'))}
        (elif {tpin(220,376,8,208)} {s('Ok','true')})))))
; One day lasts ten minutes of play.  A season lasts two days: spring, summer, autumn, winter
(fn `TickSky`
  (params (Dt :type Float))
  (locals (Now :type Integer) (Hr :type Float))
  (if (<= {v('DayN')} 0) {s('DayN',1)} {s('TimeMin',480.0)})
  (if (and (>= {v('Mode')} 1) (<= {v('Mode')} 3)) {s('TimeMin',f"(+ {v('TimeMin')} (* 2.4 {mn('Dt',.1)}))")})
  (if (>= {v('TimeMin')} 1440.0) {s('TimeMin',f"(- {v('TimeMin')} 1440.0)")} {s('DayN',f"(+ {v('DayN')} 1)")})
  (set `local.Now` {mod(div(f"(- {v('DayN')} 1)",2),4)})
  {s('SeasonT',mx(0.0,f"(- {v('SeasonT')} Dt)"))}
  (if (!= (`local.Now`) {v('Season')}) {s('Season','(`local.Now`)')} {s('SeasonT',5.0)})
  (set `local.Hr` (/ {v('TimeMin')} 60.0))
  {s('Night',f"({M}FClamp` (+ (- 1.0 ({M}FClamp` (/ (- (`local.Hr`) 4.7) 1.8) 0.0 1.0)) ({M}FClamp` (/ (- (`local.Hr`) 18.6) 2.0) 0.0 1.0)) 0.0 1.0)")}
  {s('Warm',f"(+ {mx(0.0,f'(- 1.0 (/ ({M}Abs` (- (`local.Hr`) 6.2)) 1.5))')} {mx(0.0,f'(- 1.0 (/ ({M}Abs` (- (`local.Hr`) 18.4)) 1.9))')})")})
; The DETH MEDIA card: 60 beats a second, with sounds on their cues; any menu key skips it
(fn `TickSplash`
  (params (Dt :type Float))
  {s('SplT',f"(+ {v('SplT')} (* 60.0 {mn('Dt',0.05)}))")}
  (if (and (== {v('SplN')} 0) (>= {v('SplT')} 10.0)) {s('SplN',1)} {snd('FX_Smack',.5,.7)})
  (if (and (== {v('SplN')} 1) (>= {v('SplT')} 70.0)) {s('SplN',2)} {snd('FX_Boom',.9,1.0)} {snd('FX_Gun',.8,.8)})
  (if (and (== {v('SplN')} 2) (>= {v('SplT')} 98.0)) {s('SplN',3)} {snd('FX_Boom',.9,1.15)} {snd('FX_Gun',.8,.95)})
  (if (and (== {v('SplN')} 3) (>= {v('SplT')} 176.0)) {s('SplN',4)} {snd('FX_Magic',.4,.7)})
  (if (and (== {v('SplN')} 4) (>= {v('SplT')} 250.0)) {s('SplN',5)} {snd('FX_Perk',.4,.8)})
  (if (or (>= {v('SplT')} 420.0) (and (> {v('SplT')} 20.0) (or {v('Ok')} (or {v('Back')} {v('MenuKey')}))))
    {s('Mode',0)} {s('Cursor',0)} (`self.PlayMusic` 0)))
(fn `SetArea`
  (params (Where :type Integer))
  {s('Area','Where')}
  {s('Sol',ag('SolT','Where'))}
  (if (or (or (== Where 3) (== Where 4)) (or (and (>= Where 15) (< Where 21)) (>= Where 26))) {s('Ride',0)})
  {s('Afloat','false')} {clr('NHere')} {s('WanI',0)} {s('WanT',1.0)} {s('WanC',1.0)}
  (if (!= {ln('NF')} {ln('NA')}) ({AR}Array_Resize` {v('NF')} {ln('NA')}))
  ; Everyone goes back to where they live, and only people in this room are kept in mind
  (for _i (range {ln('NA')})
    (if (== {ag('NA','_i')} Where)
      (if (== {ag('Wan','_i')} 1)
        {aset('NX','_i',ag('HX','_i'))} {aset('NY','_i',ag('HY','_i'))} {aset('NF','_i',0)}
        {aset('SKey',ag('PSlot','_i'),f"(+ (+ (* 4096 Where) (* 64 {ag('HY','_i')})) {ag('HX','_i')})")})
      (if (or (or (and (< Where 26) (!= Where 4)) (>= Where 33)) (== {ROOMP(ag('HX','_i'),ag('HY','_i'))} {ROOMP(v('PX'),v('PY'))})) {add('NHere','_i')})))
  (if (>= Where 33) (if (> {ag('Trophies',HALL)} 0) {aset('Trial',HALL,1)}) (if (and (>= Where 36) (> {ag('Trial',HALL)} 0)) {aset('FlDone',IDX,1)}) (`self.ResetBoulders`)))
(fn `PutTile`
  (params (X :type Integer) (Y :type Integer) (Ch :type String))
  {s('Sol',cat(f'({ST}GetSubstring` {v("Sol")} 0 (+ (* Y 64) X))','Ch',f'({ST}GetSubstring` {v("Sol")} (+ (+ (* Y 64) X) 1) 3072)'))})
; People stroll around near their spot, one at a time
(fn `Wander`
  (locals (K :type Integer) (D :type Integer) (X :type Integer) (Y :type Integer) (Go2 :type Boolean))
  (for _q (range 5)
    (if (and (>= {v('WanT')} 1.0) (> {ln('NHere')} 0))
      (set `local.K` {ag('NHere',f"({M}RandomInteger` {ln('NHere')})")})
      (set `local.D` ({M}RandomInteger` 4))
      (if (== {ag('Wan','(`local.K`)')} 1)
        (set `local.X` (+ {ag('NX','(`local.K`)')} {nx('(`local.D`)')})) (set `local.Y` (+ {ag('NY','(`local.K`)')} {ny('(`local.D`)')}))
        (set `local.Go2` {al("(== "+tile('(`local.X`)','(`local.Y`)')+' ".")',f"(not ({AR}Array_Contains` {v('Front')} (+ (+ (* 4096 {v('Area')}) (* 64 (`local.Y`))) (`local.X`))))",
          f"(<= ({M}Abs_Int` (- (`local.X`) {ag('HX','(`local.K`)')})) 3)",f"(<= ({M}Abs_Int` (- (`local.Y`) {ag('HY','(`local.K`)')})) 2)",
          f"(not (and (== (`local.X`) {v('PX')}) (== (`local.Y`) {v('PY')})))",f"(not (and (== (`local.X`) {v('AX')}) (== (`local.Y`) {v('AY')})))",
          *['(!= '+tile(f'(+ (`local.X`) {a})',f'(+ (`local.Y`) {b})')+' ">")' for a,b in ((1,0),(-1,0),(0,1),(0,-1))])})
        (if (`local.Go2`)
          (`self.PutTile` {ag('NX','(`local.K`)')} {ag('NY','(`local.K`)')} ".") (`self.PutTile` (`local.X`) (`local.Y`) "@")
          {aset('NX','(`local.K`)','(`local.X`)')} {aset('NY','(`local.K`)','(`local.Y`)')} {aset('NF','(`local.K`)','(`local.D`)')}
          {aset('SKey',ag('PSlot','(`local.K`)'),f"(+ (+ (* 4096 {v('Area')}) (* 64 (`local.Y`))) (`local.X`))")}
          {s('WanI','(+ (`local.K`) 1)')} {s('WanX',nx('(`local.D`)'))} {s('WanY',ny('(`local.D`)'))} {s('WanT',0.0)})))))
; Walk through a door, or be sent somewhere
(fn `Go`
  (params (Where :type Integer) (X :type Integer) (Y :type Integer) (Face :type Integer))
  (locals (Quiet :type Boolean))
  (set `local.Quiet` (== (== {v('Area')} 0) (== Where 0)))
  {s('PX','X')} {s('PY','Y')}
  (`self.SetArea` Where)
  {s('FX','X')} {s('FY','Y')} {s('AX','X')} {s('AY','Y')} {s('BX','X')} {s('BY','Y')} {s('Dir','Face')} {s('ADir','Face')}
  {s('WarpT',1.0)} {s('Grace',5)} {s('Under','"."')} {s('Moving','false')} {s('Region',-1)}
  (`self.Whereabouts`)
  {snd('S_Throw',.4,1.3)}
  (`self.PlayMusic` 1))
(fn `CountBest`
  {s('Best',0)}
  (for _i (range {ln('PLevel')}) {s('Best',f"({M}Max` {v('Best')} {ag('PLevel','_i')})")}))
(fn `UseDoor`
  {s('Slot',-1)}
  (for _i (range {ln('WKey')}) (if (== {ag('WKey','_i')} (+ (+ (* 4096 {v('Area')}) (* 64 {v('PY')})) {v('PX')})) {s('Slot','_i')}))
  {s('Knock','false')}
  (if (>= {v('Slot')} 0) (if (and (>= {ag('WA',v('Slot'))} 19) (<= {ag('WA',v('Slot'))} 20)) (`self.CountBest`) {s('Knock',f"(< {v('Best')} 63)")}))
  (if {v('Knock')} {s('DoorHold','true')} {snd('S_Empty',.7)}
    (if (not (and (== {v('Story')} 12) (<= {ag('Beat',58)} 0)))
      {say('ANCIENT RUINS. The stone door does not move. Something behind it is far too strong for you.',cat('"It opens for a hunter with a level 63 Beastkin. Your strongest is level "',st(v('Best')),'"."'))})
  (elif (>= {v('Slot')} 0) (`self.DriveFrom`) (`self.Go` {ag('WA',v('Slot'))} {ag('WX',v('Slot'))} {ag('WY',v('Slot'))} {ag('WD',v('Slot'))})
    {s('DoorHold',f'(and (== {v(chr(65)+"rea")} 0) (== '+tile(v('PX'),f"(- {v('PY')} 1)")+' ">"))')} (`self.DriveTo`))))
(fn `Whereabouts`
  (locals (Reg :type Integer))
  (if {AREA0}
    (set `local.Reg` {si(1,si(2,si(3,si(4,si(0,5,f"(and (>= {v('PY')} 34) (and (>= {v('PX')} 19) (<= {v('PX')} 45)))"),f"(and (>= {v('PX')} 45) (> {v('PY')} 21))"),f"(and (>= {v('PX')} 33) (< {v('PY')} 16))"),f"(and (< {v('PX')} 19) (>= {v('PY')} 26))"),f"(and (< {v('PX')} 27) (< {v('PY')} 17))")})
    (elif (== {v('Area')} 2) (set `local.Reg` 10))
    (elif {INHALL} (set `local.Reg` (+ {REGF} {IDX})))
    (elif (>= {v('Area')} 26) (set `local.Reg` (+ (+ 74 (* 16 (- {v('Area')} 26))) {ROOMP(v('PX'),v('PY'))})))
    (elif (>= {v('Area')} 21) (set `local.Reg` (+ (+ 64 (* 2 (- {v('Area')} 21))) {div(v('PY'),24)})))
    (elif (>= {v('Area')} 19) (set `local.Reg` 62))
    (elif (>= {v('Area')} 15) (set `local.Reg` (+ 46 {CAVE})))
    (elif (>= {v('Area')} 5) (set `local.Reg` (+ 31 {v('Area')})))
    (elif (== {v('Area')} 4) (set `local.Reg` (+ {74+112} {ROOMP(v('PX'),v('PY'))})))
    (elif (>= {v('Area')} 3) (set `local.Reg` (+ 11 (+ (* 4 {div(v('PY'),12)}) {div(v('PX'),16)}))))
    (else (set `local.Reg` {si(8,si(7,si(9,6,f"(and (>= {v('PX')} 36) (and (>= {v('PY')} 15) (<= {v('PY')} 24)))"),f"(and (<= {v('PX')} 29) (and (>= {v('PY')} 15) (<= {v('PY')} 24)))"),f"(>= {v('PY')} 36)")})))
  (if (and (== {v('Area')} 3) (== (`local.Reg`) 26)) (set `local.Reg` 63))
  (if (!= (`local.Reg`) {v('Region')})
    {s('Region','(`local.Reg`)')} {s('RegionT',2.5)}))
; Gear, money, homes and trophies for a new game (or a save from before they existed)
(fn `ResetGear`
  ({AR}Array_Clear` {v('Relic')}) ({AR}Array_Resize` {v('Relic')} 10)
  {' '.join(clr(a) for a in ('OwnW','Spells','Homes','Trophies','Found','Rides','Ruins','Beat','Trial','RideC','FlDone','CWin'))}
  ({AR}Array_Resize` {v('FlDone')} 40) ({AR}Array_Resize` {v('CWin')} 20)
  ({AR}Array_Resize` {v('RideC')} 5) ({AR}Array_Resize` {v('Trial')} 14)
  ({AR}Array_Resize` {v('OwnW')} 58) ({AR}Array_Resize` {v('Spells')} 6) ({AR}Array_Resize` {v('Homes')} 3) ({AR}Array_Resize` {v('Trophies')} 15) ({AR}Array_Resize` {v('Found')} 12) ({AR}Array_Resize` {v('Rides')} 5) ({AR}Array_Resize` {v('Ruins')} 20) ({AR}Array_Resize` {v('Beat')} {NB})
  {aset('OwnW',0,1)} {aset('Spells',0,1)} {aset('Spells',5,1)} {s('Weapon',0)} {s('Treats',0)} {s('Calm',0)} {s('Coins',300)} {s('Charm',0)} ({AR}Array_Resize` {v('Bag')} 3) {aset('Bag',0,3)} {aset('Bag',1,1)} {aset('Bag',2,1)}
  (if (> {ag('Dex',4)} 0) {aset('Trophies',13,1)})
  (`self.Refresh`) {s('HMP',v('MMax'))})
(fn `Refresh`
  {s('MMax',20)} {s('Won7',0)} {s('Badges',0)}
  (for _i (range 15) (if (> {ag('Trophies','_i')} 0) {s('MMax','(+ (`self.MMax`) 3)')} {s('Won7','(+ (`self.Won7`) 1)')} (if (< _i 10) {s('Badges','(+ (`self.Badges`) 1)')})))
  (if {relic(0)} {s('MMax','(+ (`self.MMax`) 10)')}))
; The south road joins Springhollow (area 0) and Lanternport (area 1)
(fn `Travel`
  (`self.DriveFrom`)
  (if {AREA0}
    (`self.SetArea` 1) {s('PY',1)} {s('AY',0)} {s('Dir',0)} {s('ADir',0)} {s('Region',6)}
    (else (`self.SetArea` 0) {s('PY',46)} {s('AY',47)} {s('Dir',3)} {s('ADir',3)} {s('Region',0)}))
  {s('AX',v('PX'))} {s('BX',v('PX'))} {s('BY',v('AY'))} {s('FX',v('PX'))} {s('FY',v('PY'))}
  {s('WarpT',1.0)} {s('RegionT',3.0)} {s('Grace',5)} {s('Under','"."')}
  {snd('S_Throw',.4,1.3)}
  (`self.PlayMusic` 1)
  (`self.DriveTo`))
; Puts the cursor on a slot that has a game, if the one it is on is empty
(fn `UsedRow`
  (if (<= {ag('SlotU',v('Cursor'))} 0) (for _i (range 3) (if (> {ag('SlotU','(- 2 _i)')} 0) {s('Cursor','(- 2 _i)')}))))
; Deletes the game in a slot for good
(fn `RemoveSlot`
  (params (Which :type Integer))
  (bind _gone (`GameplayStatics.DeleteGameInSlot` {slotf('Which')} 0))
  {s('Confirming','false')} {s('Arm',0)} (`self.ReadSlots`)
  (if _gone {snd('S_Throw',.5,.7)} {s('Msg',cat('"Slot "',st('(+ Which 1)'),'" is empty now."'))} (`self.UsedRow`)
    (if (not {v('HasSave')}) {s('SlotStep',0)} {s('Cursor',0)})
    (else {snd('S_Empty',.6)} {s('Msg','"That game could not be removed."')})))
(fn `TickTitle`
  (if (> {v('SlotStep')} 0) (`self.TickSlots`)
  (else
  (bind _n {si(4,2,v('HasSave'))})
  (if (!= {v('NavY')} 0) {wrap('Cursor','_n')})
  (if {v('Ok')}
    {snd('S_Hit')}
    (switch `int` {si(v('Cursor'),'(+ 1 (* 2 '+v('Cursor')+'))',v('HasSave'))}
      ; With a single game there is nothing to choose
      (:`0` (`self.ReadSlots`)
        (if (> (+ {ag('SlotU',0)} (+ {ag('SlotU',1)} {ag('SlotU',2)})) 1) {s('SlotStep',1)} {s('Msg','""')} {s('Cursor',v('SaveN'))} (`self.UsedRow`)
          (elif (> {ag('SlotU',v('SaveN'))} 0) (`self.EnterGame`))
          (else {s('Cursor',v('SaveN'))} (`self.UsedRow`) (if (> {ag('SlotU',v('Cursor'))} 0) (`self.OpenSlot` {v('Cursor')})))))
      (:`1` (`self.ReadSlots`) {s('SlotStep',2)} {s('Confirming','false')} {s('Msg','""')} {s('Cursor',0)}
        (for _i (range 3) (if (<= {ag('SlotU','(- 2 _i)')} 0) {s('Cursor','(- 2 _i)')})))
      (:`2` (`self.ReadSlots`) {s('SlotStep',3)} {s('Confirming','false')} {s('Arm',0)} {s('Msg','""')} {s('Cursor',v('SaveN'))} (`self.UsedRow`))
      (:`3` (`KismetSystemLibrary.QuitGame` (`GameplayStatics.GetPlayerController` 0) "Quit" false)))))))
; Pick a slot: step 1 opens a game, step 2 starts a new one
(fn `TickSlots`
  (if (and (== {v('SlotStep')} 3) {v('Confirming')})
    (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0)) {s('Arm',f"(- 1 {v('Arm')})")} {snd('S_Hit',.3,1.4)})
    (if {v('Ok')} (if (== {v('Arm')} 1) (`self.RemoveSlot` {v('Cursor')}) (else {snd('S_Hit')} {s('Confirming','false')}))
      (elif (or {v('Back')} {v('MenuKey')}) {s('Confirming','false')} {s('Arm',0)}))
  (else
  (if (!= {v('NavY')} 0) {s('Confirming','false')} {s('Msg','""')} {wrap('Cursor',3)})
  (if {v('Ok')}
    {snd('S_Hit')}
    (if (== {v('SlotStep')} 1)
      (if (> {ag('SlotU',v('Cursor'))} 0) (`self.OpenSlot` {v('Cursor')})
        (else {s('Msg','"No game here yet."')} {snd('S_Empty',.6)}))
      (elif (== {v('SlotStep')} 3)
        (if (> {ag('SlotU',v('Cursor'))} 0) {s('Confirming','true')} {s('Arm',0)} {s('Msg','""')}
          (else {s('Msg','"No game here."')} {snd('S_Empty',.6)})))
      (elif (and (> {ag('SlotU',v('Cursor'))} 0) (not {v('Confirming')})) {s('Confirming','true')})
      (else {s('SaveN',v('Cursor'))} {s('SlotStep',0)} (`self.KeepSlot`) (`self.NewGame`)))
    (elif (or {v('Back')} {v('MenuKey')}) {s('Cursor',si(si(si(0,2,f"(== {v('SlotStep')} 1)"),1,f"(!= {v('SlotStep')} 2)"),0,v('HasSave')))} {s('SlotStep',0)} {s('Confirming','false')} {s('Msg','""')})))))

(fn `ReadSlots`
  ({AR}Array_Resize` {v('SlotU')} 3) ({AR}Array_Resize` {v('SlotP')} 3) ({AR}Array_Resize` {v('SlotT')} 3) ({AR}Array_Resize` {v('SlotX')} 3)
  {s('HasSave','false')}
  (for _i (range 3)
    {aset('SlotU','_i',0)} {aset('SlotT','_i','"Empty"')} {aset('SlotX','_i','""')}
    (if (`GameplayStatics.DoesSaveGameExist` {slotf('_i')} 0)
      (bind (_rs _okrs) (cast {C('BP_PocketSave')} (`GameplayStatics.LoadGameFromSlot` {slotf('_i')} 0) :!pure true))
      (if _okrs
        (if (> {ln(sv('PSpecies','_rs'))} 0)
          {s('HasSave','true')} {aset('SlotU','_i',1)} {aset('SlotP','_i',ag(sv('PSpecies','_rs'),0))}
          {aset('SlotT','_i',ss('"Hunter"',sv('PlayerN','_rs'),f"(== {sv('PlayerN','_rs')} \"\")"))}
          {s('SlotW',0)} (for _j (range {ln(sv('Trophies','_rs'))}) (if (> {ag(sv('Trophies','_rs'),'_j')} 0) {s('SlotW',"(+ (`self.SlotW`) 1)")}))
          {aset('SlotX','_i',cat('"Lv "',st(ag(sv('PLevel','_rs'),0)),'"   Trophies "',st(v('SlotW')),'"   Day "',st(f"(+ 1 {sv('DayN','_rs')})")))}
)))))
; Remember which slot was used last
(fn `KeepSlot`
  (bind (_kv _okk) (cast {C('BP_PocketSave')} (`GameplayStatics.CreateSaveGameObject` "{BPP}BP_PocketSave.BP_PocketSave_C") :!pure true))
  (if _okk (set `{BPP}BP_PocketSave.Area` _kv {v('SaveN')}) (`GameplayStatics.SaveGameToSlot` _kv "WildsparkPocketLast" 0)))
; Change to the game in another slot.  The one already open just carries on
(fn `OpenSlot`
  (params (Which :type Integer))
  (locals (Old :type Integer))
  (set `local.Old` {v('SaveN')})
  (if (!= Which (`local.Old`))
    {s('Ride',0)} {s('RunLock','false')} {s('Moving','false')} {s('Extra',0)} {s('Duel',0)} {s('Pending',0)}
    {s('NeedLook','false')} {s('NewStart','false')} {s('SaveBad','false')}
    {s('SaveN','Which')} (`self.LoadGame`)
    (if {v('LoadOk')}
      (`self.CountKinds`) (if (< {ln('Theme')} 12) (`self.Repaint` 0)) {VOL} (`self.KeepSlot`)
      (else {s('SaveN','(`local.Old`)')} {s('Msg','"That game could not be opened."')} {snd('S_Empty',.6)}))
    (else {s('LoadOk','true')}))
  (if {v('LoadOk')} {s('SlotStep',0)} (`self.EnterGame`)))
(fn `EnterGame`
  (`self.PlayMusic` 1) {s('RegionT',2.5)}
  (if {v('NeedLook')} {s('NeedLook','false')} {s('NewStart','false')} {s('Mode',7)} {s('Cursor',0)} (elif (== {v('PlayerN')} "") {s('NewStart',f"(and (== {v('Opening')} 1) (== {v('Story')} 0))")} (`self.OpenName` -1)) (else {s('Mode',1)})))
; Copy one of the ready-made colour sets
(fn `Repaint`
  (params (Which :type Integer))
  ({AR}Array_Resize` {v('Theme')} 12)
  (for _i (range 12) {aset('Theme','_i',ag('ThemeT','(+ (* 12 Which) _i)'))}))
(fn `TickColors`
  (locals (At :type Integer))
  (if (!= {v('NavY')} 0) {wrap('Cursor',5)} {snd('S_Hit',.25,1.4)})
  (if (!= {v('NavX')} 0)
    (if (== {v('Cursor')} 0) {s('Part',mod(f"(+ (+ {v('Part')} {v('NavX')}) 4)",4))}
      (elif (== {v('Cursor')} 4) {s('Paint_',mod(f"(+ (+ {v('Paint_')} {v('NavX')}) 6)",6))} (`self.Repaint` {v('Paint_')}) {snd('S_Hit',.3,1.2)})
      (else
        (set `local.At` (+ (* 3 {v('Part')}) (- {v('Cursor')} 1)))
        {aset('Theme','(`local.At`)',f"({M}Clamp` (+ {ag('Theme','(`local.At`)')} (* {v('NavX')} {si(25,5,v('Run'))})) 0 255)")})))
  (if (or {v('Ok')} (or {v('Back')} {v('MenuKey')})) (`self.SaveGame`) {snd('S_Perk',.4,1.4)} {s('Sub',0)} {s('Cursor',4)}))
(fn `NewGame`
  {s('Ride',0)} {s('RunLock','false')} {s('Afloat','false')}
  ({AR}Array_Resize` {v('Look')} 9) (`self.Preset` 0)
  {s('DayN',0)} {s('Story',0)} {s('Opening',1)} {s('PlayerN','""')} {s('Extra',0)} {s('WrenP',0)} {s('WrenT',0)} {s('WrenD',0)}
  {' '.join(clr(a) for a in TEAM+REST+NEST)} {' '.join(s(a,0) for a in ('EggW','EggS','EggC','EggH'))}
  {add('PSpecies',0)} {add('PLevel',5)} {add('PXP',0)} {add('PHP',mhp(0,5))} {add('PNick','""')}
  ({AR}Array_Resize` {v('Dex')} {ALL})
  {clr('MvMem')} ({AR}Array_Resize` {v('MvMem')} {ALL}) {s('MvOff',0)}
  (for _i (range {ALL}) {aset('Dex','_i',0)})
  {aset('Dex',0,1)}
  (`self.ResetGear`)
  (`self.CountKinds`)
  (`self.SetArea` 0)
  {s('PX',31)} {s('PY',40)} {s('FX',31)} {s('FY',40)} {s('AX',32)} {s('AY',40)} {s('BX',32)} {s('BY',40)} {s('Dir',1)}
  {s('Moving','false')} {s('Grace',6)} {s('Region',0)} {s('Confirming','false')}
  (`self.SaveGame`)
  (`self.PlayMusic` 1)
  {s('NewStart','true')} {s('NeedLook','false')} (`self.OpenExtra` 0))
(fn `Intro`
  {s('Mode',1)})
(fn `Preset`
  (params (Which :type Integer))
  (if (== Which 0) {aset('Look',0,0)} {aset('Look',1,2)} {aset('Look',2,0)} {aset('Look',3,0)} {aset('Look',4,0)} {aset('Look',5,2)} {aset('Look',6,0)} {aset('Look',7,1)} {aset('Look',8,2)}
    (else {aset('Look',0,1)} {aset('Look',1,1)} {aset('Look',2,1)} {aset('Look',3,0)} {aset('Look',4,0)} {aset('Look',5,3)} {aset('Look',6,1)} {aset('Look',7,0)} {aset('Look',8,1)})))
(fn `Shuffle`
  (for _i (range 8) {aset('Look','(+ _i 1)',f"({M}RandomIntegerInRange` 0 (- {ag('StyleC','(+ _i 1)')} 1))")}))
; Character creator: up / down picks a row, left / right changes it
(fn `TickStyle`
  {wrap('Cursor',11)}
  (if (and {v('Back')} (not {v('NewStart')})) {s('Cursor',10)} {s('Ok','true')})
  {s('Turn_',si('1',v('NavX'),f"(and {v('Ok')} (< {v('Cursor')} 9))"))}
  (if (and (!= {v('Turn_')} 0) (< {v('Cursor')} 9))
    (bind _n {ag('StyleC',v('Cursor'))})
    {aset('Look',v('Cursor'),mod(f"(+ (+ {ag('Look',v('Cursor'))} _n) {v('Turn_')})",'_n'))}
    {snd('S_Hit',.35,1.3)}
    ; Girl and boy each start from their own outfit; everything stays available to both
    (if (== {v('Cursor')} 0) (`self.Preset` {ag('Look',0)})))
  (if {v('Ok')}
    (if (== {v('Cursor')} 9) (`self.Shuffle`) {snd('S_Perk',.4,1.4)}
      (elif (== {v('Cursor')} 10)
        {snd('S_Perk',.6)}
        (`self.SaveGame`)
        (if {v('NewStart')} {s('NewStart','false')} (`self.Intro`)
          (else {s('Mode',1)}))))))
(fn `SaveGame`
  (bind (_sv _oks) (cast {C('BP_PocketSave')} (`GameplayStatics.CreateSaveGameObject` "{BPP}BP_PocketSave.BP_PocketSave_C") :!pure true))
  (if _oks
    {' '.join(f'(set `{BPP}BP_PocketSave.{f}` _sv {v(f)})' for f in FIELDS)}
    (bind _did (`GameplayStatics.SaveGameToSlot` _sv {slotf(v('SaveN'))} 0))
    {s('SaveBad','(not _did)')} (if _did {s('HasSave','true')})))
(fn `LoadGame`
  {s('LoadOk','false')}
  (if (`GameplayStatics.DoesSaveGameExist` {slotf(v('SaveN'))} 0)
    (bind _raw (`GameplayStatics.LoadGameFromSlot` {slotf(v('SaveN'))} 0))
    (bind (_ld _okl) (cast {C('BP_PocketSave')} _raw :!pure true))
    (if _okl
      (if (> {ln(sv('PSpecies','_ld'))} 0)
        {' '.join(s(f,sv(f,'_ld')) for f in FIELDS)}
        ({AR}Array_Resize` {v('Dex')} {ALL}) ({AR}Array_Resize` {v('MvMem')} {ALL})
        ({AR}Array_Resize` {v('PNick')} {ln('PHP')}) ({AR}Array_Resize` {v('SNick')} {ln('SHP')})
        (if (< {ln('Look')} 9) ({AR}Array_Resize` {v('Look')} 9) (`self.Preset` 0) {s('NeedLook','true')})
        (if (== {ln('Trophies')} 7)
          ({AR}Array_Resize` {v('Trophies')} 14)
          {' '.join(aset('Trophies',n_,ag('Trophies',o_)) for n_,o_ in ((13,6),(12,5),(11,4),(10,3)))} {' '.join(aset('Trophies',n_,0) for n_ in (3,4,5,6))}
          (if (>= {v('Area')} 2) {s('Area',2)} {s('PX',31)} {s('PY',24)} {s('Dir',0)}))
        (if (< {ln('Beat')} 44)
          ({AR}Array_Resize` {v('Trophies')} 15) ({AR}Array_Resize` {v('Beat')} 44) ({AR}Array_Resize` {v('Rides')} 5) ({AR}Array_Resize` {v('Ruins')} 20)
          (for _b (range 13) {aset('Beat','_b',ag('Trophies','_b'))})
          (if (>= {v('Area')} 2) {s('Area',2)} {s('PX',31)} {s('PY',24)} {s('Dir',0)}))
        (if (< {ln('Beat')} {NB}) ({AR}Array_Resize` {v('Beat')} {NB}))
        (if (== {v('Jam')} 12) {s('Jam',0)})
        ({AR}Array_Resize` {v('RideC')} 5) ({AR}Array_Resize` {v('Trial')} 14)
        (if (> {ag('Beat',59)} 0) {aset('Trial',10,1)} {aset('Trial',11,1)}) (if (> {ag('Beat',61)} 0) {aset('Trial',12,1)} {aset('Trial',13,1)})
        {s('GoalT',9.0)}
        (if (and (== {v('Area')} 4) (< {ln('FlDone')} 40)) {s('Area',f"(+ 33 {div(v('PY'),12)})")} {s('PY',f"(+ 22 (* 24 {div(div(v('PX'),16),2)}))")} {s('PX',f"(+ 15 (* 32 {mod(div(v('PX'),16),2)}))")} {s('Dir',3)})
        ({AR}Array_Resize` {v('Relic')} 10)
        ({AR}Array_Resize` {v('FlDone')} 40) ({AR}Array_Resize` {v('CWin')} 20)
        ; the leader's hall is the top floor now, so an unfinished one starts again downstairs
        (if (and (and (>= {v('Area')} 33) (< {v('Area')} 36)) (and {NDN} (<= {ag('FlDone',f'(+ 12 {HALL})')} 0)))
          {s('Slot',HALL)} {s('Area',f"(+ 36 {div(v('Slot'),4)})")} {s('PX',f"(+ 15 (* 32 {mod(v('Slot'),2)}))")} {s('PY',f"(+ 22 (* 24 {div(mod(v('Slot'),4),2)}))")} {s('Dir',3)})
        (if {INHALL} (if {NDN} {s('PX',f"(+ 15 (* 32 {div(v('PX'),32)}))")} {s('PY',f"(+ 22 (* 24 {div(v('PY'),24)}))")} {s('Dir',3)}))
        (`self.SetArea` {v('Area')})
        {s('Afloat',f'(== {tile(v("PX"),v("PY"))} "w")')}
        (if (< {ln('OwnW')} 12) (`self.ResetGear`)) ({AR}Array_Resize` {v('OwnW')} 58) ({AR}Array_Resize` {v('Found')} 12)
        (if (< {ln('Bag')} 3) ({AR}Array_Resize` {v('Bag')} 3) {aset('Bag',0,3)} {aset('Bag',1,1)} {aset('Bag',2,1)})
        ; A house may stand where an older save stopped
        (if (and {AREA0} (< ({ST}FindSubstring` ".gpavscefwx" {tile(v('PX'),v('PY'))} false false 0) 0)) {s('PX',35)} {s('PY',42)})
        (if (and (not {AREA0}) (and {OUTSIDE} (< ({ST}FindSubstring` ".gpavscefwx" {tile(v('PX'),v('PY'))} false false 0) 0)))
          (for _i (range 13) (if (== {ag('MapA','_i')} {v('Area')}) {s('PX',ag('MapPX','_i'))} {s('PY',ag('MapPY','_i'))})))
        ({AR}Array_Resize` {v('Homes')} 13) (`self.Refresh`)
        {s('FX',v('PX'))} {s('FY',v('PY'))} {s('AX',v('PX'))} {s('AY',v('PY'))} {s('BX',v('PX'))} {s('BY',v('PY'))}
        (for _i (range 4)
          (if (and (== {v('AX')} {v('PX')}) (== {v('AY')} {v('PY')}))
            (if (>= ({ST}FindSubstring` ".gpavsc" {tile("(+ "+v('PX')+" "+nx('_i')+")","(+ "+v('PY')+" "+ny('_i')+")")} false false 0) 0)
              {s('AX',f"(+ {v('PX')} {nx('_i')})")} {s('AY',f"(+ {v('PY')} {ny('_i')})")}
              {s('BX',v('AX'))} {s('BY',v('AY'))})))
        {s('HasSave','true')} {s('LoadOk','true')}))))
(fn `PlayMusic`
  (params (Track :type Integer))
  (locals (T :type Integer))
  (set `local.T` 0)
  (if (== Track 1) (set `local.T` {sel(v('Area'),AR_)}))
  (if (and (== Track 1) (== {v('SceneM')} 1)) (set `local.T` 16)) (if (and (== Track 1) (== {v('SceneM')} 2)) (set `local.T` 10))
  (if (== Track 2) (set `local.T` {si(9,6,f"(or (and (>= {v('FoeS')} 224) (< {v('FoeS')} 244)) (== {v('FoeS')} 4))")})
    (if (> {v('Duel')} 0) (set `local.T` {si(8,si(9,7,f"(or (<= {v('Duel')} 13) (or (== {v('Duel')} 44) (and (>= {v('Duel')} 59) (<= {v('Duel')} 63))))"),f"(<= {v('Duel')} 10)")})))
  ; fights have their own songs, and those never play anywhere else
  (if (>= Track 2)
    (if (and (== {v('BJam')} 0) (and (== (`local.T`) 6) (== ({M}RandomInteger` 2) 0))) (set `local.T` {sel(f'({M}RandomInteger` 2)',[20,21])}))
    (if (and (== {v('BJam')} 0) (and (== (`local.T`) 7) (== ({M}RandomInteger` 2) 0))) (set `local.T` 22))
    (if (and (== {v('BJam')} 0) (and (== (`local.T`) 9) (== ({M}RandomInteger` 2) 0))) (set `local.T` 23))
    (if (== {v('BJam')} 9) (set `local.T` {sel(f'({M}RandomInteger` 8)',BATS)}))
    (if (and (>= {v('BJam')} 1) (<= {v('BJam')} 8)) (set `local.T` {sel(f"({M}Clamp` (- {v('BJam')} 1) 0 7)",BATS)}))
    (if (and (== Track 3) (<= (`local.T`) 0)) (set `local.T` 6))
    (else
      (if (and (>= {v('Jam')} 1) (<= {v('Jam')} 6)) (set `local.T` (- {v('Jam')} 1)))
      (if (>= {v('Jam')} 13) (set `local.T` (- {v('Jam')} 3)))
      (if (== {v('Jam')} 11) (set `local.T` {sel(mod(v('JamK'),16),WALKS)}))))
  (if (and (== {v('Jam')} 12) (!= Track 3)) (set `local.T` -1))
  ; Keep the same tune rolling when a door leads somewhere with the same mood
  (if (not (and (== (`local.T`) {v('Tune')}) (`KismetSystemLibrary.IsValid` {v('Music')})))
    (if (`KismetSystemLibrary.IsValid` {v('Music')}) (`AudioComponent.Stop` {v('Music')}))
    {s('Tune','(`local.T`)')}
    (if (>= (`local.T`) 0) (bind _new (`GameplayStatics.SpawnSound2D` (select `int` (`local.T`) {' '.join(':`%d` "%sAudio/S_Pocket%s.S_Pocket%s"'%(k_,R,n_,n_) for k_,n_ in enumerate(SFILE))} :!type "SoundBase Object Reference") 0.6))
    {s('Music','_new')})))
(fn `CountKinds`
  {s('Kinds',0)}
  (for _i (range {ALL}) (if (> {ag('Dex','_i')} 0) {s('Kinds','(+ (`self.Kinds`) 1)')})))
(fn `HealTeam`
  {s('HMP',v('MMax'))}
  (for _i (range {ln('PHP')}) {aset('PHP','_i',mhp(ag('PSpecies','_i'),ag('PLevel','_i')))})
  (for _j (range {ln('SHP')}) {aset('SHP','_j',mhp(ag('SSpecies','_j'),ag('SLevel','_j')))}))
; ------------------------------------------------------------ walking
(fn `TickWalk`
  (params (Dt :type Float))
  {PC}
  (if {v('Moving')}
    {s('MoveT',f"(+ {v('MoveT')} (* Dt {sf(10.0,sf('(* '+sf(1.25,1.0,relic(8))+' '+sf(9.5,5.2,v('Run'))+')','(+ 9.0 (* 3.0 '+fl(v('Ride'))+'))','(== '+v('Ride')+' 0)'),v('Afloat'))}))")}
    (if (>= {v('MoveT')} 1.0)
      {s('Moving','false')}
      (`self.Arrive`) (if (== {v('Mode')} 1) (`self.NestStep`))))
  {s('GoalT','(- (`self.GoalT`) Dt)')} {s('WanC','(- (`self.WanC`) Dt)')}
  (if (<= {v('WanC')} 0.0) {s('WanC',f'({M}RandomFloatInRange` 0.35 0.8)')} (`self.Wander`))
  ; An ambusher strolls back to their post
  (if (and (== {v('Mode')} 1) (> {v('AmbI')} 0)) {s('AmbT','(- (`self.AmbT`) Dt)')} (if (<= {v('AmbT')} 0.7) {s('AmbI',0)}))
  (if (and (not {v('Moving')}) (and (== {v('Mode')} 1) (<= {v('WarpT')} 0.0))) (`self.CheckStory`))
  (if (and (not {v('Moving')}) (== {v('Mode')} 1))
    (if {v('MenuKey')}
      {s('Mode',4)} {s('Sub',0)} {s('Cursor',0)} {snd('S_Hit',.4,1.2)}
      (elif {v('Ok')} (`self.Interact`))
      (elif {v('RideKey')} (`self.NextRide`))
      (elif (< {v('Held')} 0) {s('DoorHold','false')})
      (elif (not {v('DoorHold')}) {s('Dir',v('Held'))} (`self.TryStep`)))))
; ------------------------------------------------------------ boulder rooms in the dojos
(fn `ResetBoulders`
  {clr('Boul')} {s('BoulI',-1)} {clr('Jig')} {s('JigH',-1)}
  (for _i (range 4) {add('Boul',ag('BoS',f'(+ (* 4 {IDX}) _i)'))})
  ; a finished jigsaw lies there whole, any other one is in pieces
  (for _i (range 12) {add('Jig',si('(* 4 _i)',ag('JigS',f'(+ (* 12 {HALL}) _i)'),DN))}))
; Pick a piece up, then put it down somewhere else; the two pieces trade places
(fn `JigTap`
  (locals (At :type Integer) (Hold :type Integer) (Good :type Integer))
  (set `local.At` (+ (* 4 {div(JY,2)}) {div(JX,2)}))
  (if (< {v('JigH')} 0) {s('JigH','(`local.At`)')} {snd('S_Hit',.5,1.5)}
    (else
      (if (== {v('JigH')} (`local.At`))
        (if (>= {HALL} 5) {aset('Jig','(`local.At`)',"(+ (* 4 "+div(ag('Jig','(`local.At`)'),4)+") "+mod("(+ 1 "+ag('Jig','(`local.At`)')+")",4)+")")})
        (else
          (set `local.Hold` {ag('Jig',v('JigH'))})
          {aset('Jig',v('JigH'),ag('Jig','(`local.At`)'))} {aset('Jig','(`local.At`)','(`local.Hold`)')}))
      {s('JigH',-1)} {snd('S_Hurt',.35,.8)}
      (set `local.Good` 0)
      (for _i (range 12) (if (== {ag('Jig','_i')} (* 4 _i)) (set `local.Good` (+ (`local.Good`) 1))))
      (if (== (`local.Good`) 12)
        {aset('FlDone',IDX,1)} {snd('S_Perk',.7)} (`self.SaveGame`)
        {say('CLICK! The last piece drops in, and the whole floor lights up.','The stone gate grinds open. The stairs up are behind it.')}))))
(fn `PushBoulder`
  (params (X :type Integer) (Y :type Integer))
  (locals (Hit :type Integer) (NextX :type Integer) (NextY :type Integer) (Free :type Boolean))
  {s('BoulI',-1)}
  (if {NDN}
    (if (and (>= {mod('Y',24)} 11) (<= {mod('Y',24)} 12)) {s('Under','"#"')})
    (set `local.Hit` -1)
    (for _i (range {ln('Boul')}) (if (== {ag('Boul','_i')} (+ (* 64 Y) X)) (set `local.Hit` _i)))
    (if (>= (`local.Hit`) 0)
      (set `local.NextX` (+ X {nx(v('Dir'))})) (set `local.NextY` (+ Y {ny(v('Dir'))}))
      (set `local.Free` (and (== {tile('(`local.NextX`)','(`local.NextY`)')} ".") (and (>= {mod('(`local.NextY`)',24)} 14) (<= {mod('(`local.NextY`)',24)} 21))))
      (for _j (range {ln('Boul')}) (if (== {ag('Boul','_j')} (+ (* 64 (`local.NextY`)) (`local.NextX`))) (set `local.Free` false)))
      (if (`local.Free`) {aset('Boul','(`local.Hit`)','(+ (* 64 (`local.NextY`)) (`local.NextX`))')} {s('BoulI','(`local.Hit`)')} {snd('S_Hurt',.35,.55)}
        (else {s('Under','"#"')})))))
(fn `CheckBoulders`
  (locals (Need :type Integer) (On :type Integer))
  (if (and {NDN} (== {ag('FlK',IDX)} 0))
    (set `local.Need` 0) (set `local.On` 0)
    (for _i (range 4) (if (>= {ag('BoG',f'(+ (* 4 {IDX}) _i)')} 0) (set `local.Need` (+ (`local.Need`) 1))))
    (for _j (range 16) (if (and (>= {ag('Boul',mod('_j',4))} 0) (== {ag('Boul',mod('_j',4))} {ag('BoG',f'(+ (* 4 {IDX}) {div("_j",4)})')})) (set `local.On` (+ (`local.On`) 1))))
    (if (>= (`local.On`) (`local.Need`))
      (if (< {IDX} 10) {aset('Trial',HALL,1)} (else {aset('FlDone',IDX,1)})) {s('BoulI',-1)} {snd('S_Perk',.7)} (`self.SaveGame`)
      {say('CLUNK! Every boulder drops into its plate.',ss(cat('"The stone gate grinds open. "',sel(HALL,MAST,'String'),'" is waiting on the other side."'),'"The stone gate grinds open. The stairs up are behind it."',f'(< {IDX} 10)'))})))
(fn `TryStep`
  (bind _tx (+ {v('PX')} {nx(v('Dir'))}))
  (bind _ty (+ {v('PY')} {ny(v('Dir'))}))
  (`self.CountKinds`)
  (if (and (and {v('Afloat')} (> _ty 47)) (or (or (== {v('Area')} 1) (== {v('Area')} 2)) (and (>= {v('Area')} 5) (<= {v('Area')} 14)))) (`self.StartVoyage` 1 {si(v('Area'),'(- '+v('Area')+' 2)','(< '+v('Area')+' 3)')})
  (else
  {s('Under',tile('_tx','_ty'))}
  (if {INHALL} (`self.PushBoulder` _tx _ty))
  (if {al("(== _tx 63)",'(== '+v('Under')+' ">")',f"(>= {v('Area')} 5)",f"(< {v('Area')} 15)",f"(<= {ag('Trophies',f'({M}Clamp` (- '+v('Area')+' 5) 0 9)')} 0)")}
    {snd('S_Empty',.6)} {say('A guard waves you back. The road on is only for hunters who have beaten the dojo in this town.',cat('"Win the trophy of the "',sel(f"({M}Clamp` (- {v('Area')} 5) 0 9)",DOJN,'String'),'" Dojo, and come back!"'))}
  (elif {al('(== '+v('Area')+' 3)','(== _ty 27)','(>= _tx 32)','(== '+v('Under')+' "@")','(== '+v('Dir')+' 3)')} (`self.Spot` {si(20,21,'(< _tx 48)')}))
  (elif (or (>= ({ST}FindSubstring` "{WALK}" {v('Under')} false false 0) 0) (or (and (== {v('Under')} "w") (> {ag('Rides',3)} 0)) (and (== {v('Under')} "x") (>= {v('Kinds')} {GATE}))))
    {s('Afloat',f'(== {v(chr(85)+chr(110)+chr(100)+chr(101)+chr(114))} "w")')}
    {s('BX',v('AX'))} {s('BY',v('AY'))} {s('AX',v('PX'))} {s('AY',v('PY'))}
    (if (!= {v('AX')} {v('BX')})
      {s('ADir',si(2,1,f"(> {v('AX')} {v('BX')})"))}
      (elif (!= {v('AY')} {v('BY')}) {s('ADir',si(0,3,f"(> {v('AY')} {v('BY')})"))}))
    {s('FX',v('PX'))} {s('FY',v('PY'))}
    {s('PX',f"(+ {v('FX')} {nx(v('Dir'))})")} {s('PY',f"(+ {v('FY')} {ny(v('Dir'))})")}
    {s('Moving','true')} {s('MoveT',f"({M}FMod` {mn(v('MoveT'),1.0)} 1.0)")} {s('MoveT',0.0)} {s('Flip','(- 1 (`self.Flip`))')})))))
(fn `Arrive`
  (locals (Zone :type Integer) (Kind :type Integer) (Reg :type Integer) (Sum :type Integer) (Lv :type Integer) (Base :type Integer) (Zk :type Integer) (Pl :type Integer))
  (if (>= ({ST}FindSubstring` "ef" {v('Under')} false false 0) 0) (`self.Travel`) (elif (== {v('Under')} ">") (`self.UseDoor`)) (else
  (`self.Whereabouts`)
  (if {INHALL} (`self.CheckBoulders`))
  (`self.Ambush`) (`self.CallWren`)
  {s('Grace','(- (`self.Grace`) 1)')} {s('Calm',f"({M}Max` 0 (- {v('Calm')} 1))")}
  (set `local.Zone` ({ST}FindSubstring` "gpavsc" {tile(v('PX'),v('PY'))} false false 0))
  {s('Roll',f'({M}RandomFloat`)')}
  (if (and (and (== {v('Mode')} 1) (>= (`local.Zone`) 0)) (and (and (<= {v('Grace')} 0) (and (<= {v('Calm')} 0) (!= {v('Ride')} 3))) (< {v('Roll')} {sf(.065,.13,relic(6))})))
    {s('Roll',f'({M}RandomFloat`)')}
    (set `local.Sum` 0)
    (set `local.Base` {sel('(`local.Zone`)',[3,5,8,10,14,6])})
    (if {ROUTE} (set `local.Base` {ag('RtB','(+ (* 2 (- (`self.Area`) 21)) '+div(v('PY'),24)+')')}) (elif (>= {v('Area')} 15) (set `local.Base` {ag('CLv',CAVE)})) (elif (>= {v('Area')} 5) (set `local.Base` {ag('TLv','(- (`self.Area`) 5)')})))
    (for _i (range {ln('PLevel')}) (set `local.Sum` (+ (`local.Sum`) {ag('PLevel','_i')})))
    (set `local.Lv` (+ (`local.Base`) ({M}RandomIntegerInRange` 0 3)))
    (set `local.Zk` (`local.Zone`)) {s('SkyR',f'({M}RandomFloat`)')}
    (if {OUTSIDE}
      (if (and (> {v('Night')} 0.6) (< {v('SkyR')} 0.4)) (set `local.Zk` 3)
        (elif (> {v('SkyR')} 0.82) (set `local.Zk` {sel(v('Season'),[0,1,2,4])}))))
    ; Each road, town and cave has its own families, and nobody from further on turns up before you hold enough dojo trophies
    (set `local.Pl` (`local.Zk`))
    (if (and (>= {v('Area')} 5) (or (== (`local.Zk`) (`local.Zone`)) (> ({M}RandomFloat`) 0.4)))
      (set `local.Pl` (+ 6 ({M}Min` {v('Badges')} ({M}Clamp` {div('(- (`local.Base`) 6)',3)} 0 9)))))
    (set `local.Kind` (+ 5 (* 3 {ag('PoolF',f"(+ {ag('PoolA','(`local.Pl`)')} ({M}RandomIntegerInRange` 0 (- {ag('PoolN','(`local.Pl`)')} 1)))")})))
    (if (and (< {v('Roll')} 0.08) (and (< {v('Area')} 3) (< (`local.Zone`) 5))) (set `local.Kind` ({M}Min` 3 (`local.Zone`)))
      (elif (and (< {v('Roll')} {sf(.55,.18,'(>= (`local.Lv`) 28)')}) (>= (`local.Lv`) 26)) (set `local.Kind` (+ (`local.Kind`) 2)))
      (elif (and (< {v('Roll')} {sf(.85,.42,'(>= (`local.Lv`) 22)')}) (>= (`local.Lv`) 14)) (set `local.Kind` (+ (`local.Kind`) 1))))
    (if (and (> {ag('Dex',256)} 0) (< ({M}RandomFloat`) 0.012)) (set `local.Kind` 256))
    (`self.StartBattle` (`local.Kind`) (`local.Lv`) {si(8,'(`local.Zone`)',"(and (>= (`self.Area`) 15) (< (`self.Area`) 21))")})))))
; Everything you own that moves, with its paint job
(fn `TickRides`
  (if (!= {v('NavY')} 0) {wrap('Cursor',6)} {s('Msg','""')})
  (bind _k ({M}Max` 0 (- {v('Cursor')} 1)))
  (if (and (!= {v('NavX')} 0) (> {v('Cursor')} 0))
    (if (> {ag('Rides','_k')} 0) {aset('RideC','_k',mod(f"(+ (+ {ag('RideC','_k')} {v('NavX')}) 6)",6))} {snd('S_Hit',.4,1.3)}
      (else {s('Msg','"Buy it first, then pick a color."')} {snd('S_Empty',.5)})))
  (if {v('Ok')}
    (if (== {v('Cursor')} 0) {s('Ride',0)} {s('Mode',1)} (`self.SaveGame`) {snd('S_Throw',.6,1.3)}
      (elif (<= {ag('Rides','_k')} 0) {s('Msg',ss(ss('"The bicycle is 400 Deth Dollars at any RIDES garage. No trophies needed."','"The moped is 900 Deth Dollars at any RIDES garage. No trophies needed."','(== _k 0)'),'"Sold at any RIDES garage once you have three trophies."','(< _k 2)'))} {snd('S_Empty',.6)})
      (elif (== {v('Cursor')} 5) (`self.OpenMap`) (if (== {v('Mode')} 9) (`self.StartVoyage` 2 {v('MapFrom')})))
      (elif (== {v('Cursor')} 4) {s('Msg','"Walk into any water to sail. For the open sea, press ^E at the end of a town dock."')})
      (elif (or {v('Afloat')} (not {OUTSIDE})) {s('Msg','"There is no room to ride in here."')} {snd('S_Empty',.6)})
      (else {s('Ride',v('Cursor'))} {s('Mode',1)} (`self.SaveGame`) {snd('S_Throw',.6,1.3)}))
    (elif (or {v('Back')} {v('MenuKey')}) (`self.SaveGame`) {s('Sub',5)} {s('Call',-1)} {s('Cursor',5)} {s('Msg','""')})))
(fn `NextRide`
  (locals (Got :type Boolean) (C :type Integer))
  (if (not {OUTSIDE}) {say('There is no room to ride in here.')}
    (elif {v('Afloat')} {snd('S_Empty',.6)})
    (else
      (for _i (range 3)
        (set `local.C` {mod("(+ (+ (`self.Ride`) _i) 1)",4)})
        (if (not (`local.Got`))
          (if (or (== (`local.C`) 0) (> {ag('Rides',"({M}Max` 0 (- (`local.C`) 1))".replace('{M}',M))} 0)) (set `local.Got` true) {s('Ride','(`local.C`)')})))
      {s('Mode',1)}
      (if (and (== {v('Ride')} 0) (<= (+ (+ {ag('Rides',0)} {ag('Rides',1)}) {ag('Rides',2)}) 0))
        {say('You do not own a ride yet. Every town has a RIDES garage.')}
        (else {snd('S_Throw',.6,1.3)})))))
(fn `OpenMap`
  (if {OUTSIDE}
    {s('Fly','false')} {s('Msg','""')} {s('Mode',9)}
    (for _i (range {ln('MapA')}) (if (== {ag('MapA','_i')} {v('Area')}) {s('MapFrom','_i')}))
    (if {ROUTE} (bind _rt (+ (* 2 (- {v('Area')} 21)) {div(v('PY'),24)})) {s('MapFrom',si(0,'(+ 2 _rt)','(== _rt 0)'))})
    {s('Cursor',v('MapFrom'))} {snd('S_Perk',.4,1.4)}
    (else {say('You need to be outdoors to travel.')})))
(fn `SteerTrip`
  (locals (From :type Integer))
  (set `local.From` {v('MapFrom')})
  (if (and (== {ag('MapK',v('Cursor'))} 0) (<= {ag('Rides',4)} 0)) {s('Msg','"Only a road goes there. Own a plane to fly it."')} {snd('S_Empty',.6)}
    (elif (< {v('Coins')} {v('Fare')}) {s('Msg','"Not enough Deth Dollars to rent one."')} {snd('S_Empty',.6)})
    (else
      {s('Coins',f"(- {v('Coins')} {v('Fare')})")}
      (if (== {ag('MapK',v('Cursor'))} 1)
        ; towns without a harbor borrow the one in Lanternport
        (if (< {ag('PortX','(`local.From`)')} 0) (set `local.From` 1)) (`self.StartVoyage` 1 (`local.From`))
        (else (`self.StartVoyage` 2 (`local.From`)))))))
; Kind 1 is the boat and 2 the plane.  You stay where you were until you dock or land somewhere
(fn `StartVoyage`
  (params (Kind :type Integer) (From :type Integer))
  {s('VoK','Kind')} {s('VoF','From')} {s('VoN','From')} {s('VoU',0.0)} {s('VoV',0.0)} {s('VoT',0.0)} {s('VoD',0)} {s('Msg','""')} {s('Moving','false')}
  (if (== Kind 1) {s('VoX',fl(ag('PortX','From')))} {s('VoY',fl(ag('PortY','From')))}
    (else {s('VoX',f"(* 4.0 {fl(ag('MapX','From'))})")} {s('VoY',f"(* 4.0 {fl(ag('MapY','From'))})")}))
  (if (== Kind 1) {snd('FX_Boat',.55)} (else {snd('FX_Plane',.55)}))
  {s('Mode',20)})
(fn `TickVoyage`
  (params (Dt :type Float))
  (locals (Gox :type Float) (Goy :type Float) (Tx :type Float) (Ty :type Float) (Sp :type Float) (Nearest :type Float) (Di :type Float))
  {PC}
  {s('VoT',f"(+ {v('VoT')} Dt)")}
  (set `local.Gox` {fl(f"(- {si(1,0,dn('D','Right'))} {si(1,0,dn('A','Left'))})")}) (set `local.Goy` {fl(f"(- {si(1,0,dn('S','Down'))} {si(1,0,dn('W','Up'))})")})
  (if (and {v('TOn')} (>= {v('TDir')} 0)) (set `local.Gox` {fl(nx(v('TDir')))}) (set `local.Goy` {fl(ny(v('TDir')))}))
  (set `local.Sp` {sf(sf(170.0,110.0,v('Run')),sf(105.0,68.0,v('Run')),f"(== {v('VoK')} 2)")})
  (if (and (!= (`local.Gox`) 0.0) (!= (`local.Goy`) 0.0)) (set `local.Sp` (* 0.72 (`local.Sp`))))
  (if (!= (`local.Goy`) 0.0) {s('VoD',si(0,3,'(> (`local.Goy`) 0.0)'))})
  (if (!= (`local.Gox`) 0.0) {s('VoD',si(2,1,'(> (`local.Gox`) 0.0)'))})
  {s('VoU',f"({M}FInterpTo` {v('VoU')} (* (`local.Gox`) (`local.Sp`)) Dt 3.5)")} {s('VoV',f"({M}FInterpTo` {v('VoV')} (* (`local.Goy`) (`local.Sp`)) Dt 3.5)")}
  ; each direction is tried alone, so the boat slides along a shore instead of sticking to it
  (set `local.Tx` ({M}FClamp` (+ {v('VoX')} (* Dt {v('VoU')})) 24.0 1511.0))
  (if (or (== {v('VoK')} 2) (== {LAND('(`local.Tx`)',v('VoY'))} 0)) {s('VoX','(`local.Tx`)')} (else {s('VoU',0.0)}))
  (set `local.Ty` ({M}FClamp` (+ {v('VoY')} (* Dt {v('VoV')})) 24.0 839.0))
  (if (or (== {v('VoK')} 2) (== {LAND(v('VoX'),'(`local.Ty`)')} 0)) {s('VoY','(`local.Ty`)')} (else {s('VoV',0.0)}))
  (set `local.Nearest` 34.0) {s('VoN',-1)}
  (for _i (range 13)
    (set `local.Tx` {sf(fl(ag('PortX','_i')),f"(* 4.0 {fl(ag('MapX','_i'))})",f"(== {v('VoK')} 1)")}) (set `local.Ty` {sf(fl(ag('PortY','_i')),f"(* 4.0 {fl(ag('MapY','_i'))})",f"(== {v('VoK')} 1)")})
    (set `local.Di` (+ ({M}Abs` (- {v('VoX')} (`local.Tx`))) ({M}Abs` (- {v('VoY')} (`local.Ty`)))))
    (if (and (>= (`local.Tx`) 0.0) (< (`local.Di`) (`local.Nearest`))) (set `local.Nearest` (`local.Di`)) {s('VoN','_i')}))
  (if {v('Ok')}
    (if (< {v('VoN')} 0) {s('Msg',ss('"No harbor here. Look for a flag by the shore."','"No place to land here. Look for a town."',f"(== {v('VoK')} 1)"))} {s('VoT',0.0)} {snd('S_Empty',.6)}
      (elif (and (>= {v('VoN')} 4) (<= {ag('Trophies',f"({M}Clamp` (- {v('VoN')} 4) 0 9)")} 0)) {s('Msg',cat('"Closed to you. Beat the dojo in "',ag('MapN',f"({M}Max` 0 (- {v('VoN')} 1))"),'" first."'))} {s('VoT',0.0)} {snd('S_Empty',.6)})
      (else
        {s('Msg','""')} {s('Mode',1)} {s('Ride',0)} {s('Cursor',v('VoN'))}
        (if (== {v('VoK')} 1) (`self.Go` {ag('MapA',v('VoN'))} {sel(v('VoN'),DKX)} {sel(v('VoN'),DKY)} 3) (else (`self.Go` {ag('MapA',v('VoN'))} {ag('MapPX',v('VoN'))} {ag('MapPY',v('VoN'))} 0))) {s('DoorHold','true')} (`self.SaveGame`)))
    (elif (or {v('Back')} {v('MenuKey')}) {s('Msg','""')} {s('Mode',1)} {s('WarpT',1.0)} {s('DoorHold','true')} {snd('S_Throw',.4,1.3)})))
; 0 road, 1 sea, 2 sky.  The right vehicle makes a trip free
(fn `SetFare`
  {s('Slot',ag('MapK',v('Cursor')))}
  {s('Fare',sel(v('Slot'),[40,80,120]))}
  (if (or (< {v('Cursor')} 3) (or (> {ag('Rides',4)} 0) (> {ag('Rides',sel(v('Slot'),[2,3,4]))} 0))) {s('Fare',0)}))
(fn `TickMap`
  (if {v('Fly')}
    (if (> {v('FxT')} 1.8)
      {s('Fly','false')} {s('Mode',1)}
      (`self.Go` {ag('MapA',v('Cursor'))} {ag('MapPX',v('Cursor'))} {ag('MapPY',v('Cursor'))} 0)
      (`self.SaveGame`))
    (else
      (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0)) {s('Msg','""')} {s('Cursor',mod("(+ (+ (+ (`self.Cursor`) (`self.NavX`)) (`self.NavY`)) 13)",13))})
      (`self.SetFare`)
      (if (and {v('RideKey')} (not {v('Ok')})) (`self.SteerTrip`)) (if (== {v('Mode')} 9)
      (if {v('Ok')}
        (if (and (== {v('Cursor')} {v('MapFrom')}) (< {v('Area')} 21)) {s('Msg','"You are already here."')} {snd('S_Empty',.6)}
          (elif (and (>= {v('Cursor')} 4) (<= {ag('Trophies',f"({M}Clamp` (- {v('Cursor')} 4) 0 9)")} 0)) {s('Msg',cat('"Locked. Beat the dojo in "',ag('MapN',f"({M}Max` 0 (- {v('Cursor')} 1))"),'" first."'))} {snd('S_Empty',.6)})
          (elif (< {v('Coins')} {v('Fare')}) {s('Msg','"Not enough Deth Dollars for a ticket."')} {snd('S_Empty',.6)})
          (else {s('Coins',"(- (`self.Coins`) (`self.Fare`))")} 
            (`self.StartTrip`)))
        (elif (or {v('Back')} {v('MenuKey')}) {s('Mode',1)} {s('Msg','""')}))))))
; ------------------------------------------------------------ flying and sailing scenes
(fn `StartTrip`
  {s('Mode',18)} {s('TripT',0.0)} {s('TripN',0)} {s('Msg','""')} {s('TripHide','false')} {s('TripFull',f"(!= {v('Slot')} 2)")}
  (if (`KismetSystemLibrary.IsValid` {v('TripSnd')}) (`AudioComponent.Stop` {v('TripSnd')}))
  (bind _ts (`GameplayStatics.SpawnSound2D` (select `int` {v('Slot')} :`0` "/Game/WildsparkPocket/Audio/FX_Car.FX_Car" :`1` "/Game/WildsparkPocket/Audio/FX_Boat.FX_Boat" :`2` "/Game/WildsparkPocket/Audio/FX_Plane.FX_Plane" :`3` "/Game/WildsparkPocket/Audio/FX_Car.FX_Car" :!type "SoundBase Object Reference") 0.55 1.0 {sf(2.4,0.0,f"(== {v('Slot')} 3)")}))
  {s('TripSnd','_ts')})
; What the place around the player is called
(fn `HereName`
  (returns (Name :type String))
  (if (or (< {v('Area')} 3) (and (>= {v('Area')} 5) (< {v('Area')} 15)))
    (return {ag('MapN',f"({M}Clamp` {si(v('Area'),f'(- {v(chr(65)+chr(114)+chr(101)+chr(97))} 2)',f'(< {v(chr(65)+chr(114)+chr(101)+chr(97))} 3)')} 0 12)")})
    (else (return {ag('RegN',f"({M}Max` 0 {v('Region')})")}))))
; Driving your own car over a border shows the road between the two places
(fn `DriveFrom`
  {s('TripA',-1)}
  (if (and (== {v('Ride')} 3) {OUTSIDE}) {s('TripA',v('Area'))} {s('TripFrom','(`self.HereName`)')}))
(fn `DriveTo`
  (if (and (and (>= {v('TripA')} 0) (!= {v('TripA')} {v('Area')})) (and (== {v('Ride')} 3) {OUTSIDE}))
    {s('TripTo','(`self.HereName`)')} {s('Slot',3)} (`self.StartTrip`) {s('TripT',2.35)} {s('TripN',1)}))
; Step into the new town.  Planes land there while the scene is still playing
(fn `LandTrip`
  (if (== {v('TripN')} 0)
    {s('TripN',1)}
    (`self.Go` {ag('MapA',v('Cursor'))} {ag('MapPX',v('Cursor'))} {ag('MapPY',v('Cursor'))} 0)))
; Leave for 2.4 seconds, travel until 6.6, then arrive
(fn `TickTrip`
  (params (Dt :type Float))
  (locals (Done :type Boolean))
  {s('TripT',f"(+ {v('TripT')} {mn('Dt',.1)})")}
  (set `local.Done` (or (>= {v('TripT')} {sf(6.6,9.5,f"(== {v('Slot')} 3)")}) (and (> {v('TripT')} {sf(2.7,0.4,f"(== {v('Slot')} 3)")}) (or {v('Back')} {v('MenuKey')}))))
  {s('TripFull',f"(or (!= {v('Slot')} 2) (and (>= {v('TripT')} 2.4) (< {v('TripT')} 6.6)))")}
  {s('TripHide',f"(and (> {v('TripT')} 0.25) (< {v('TripT')} 8.5))")}
  (if (and (== {v('Slot')} 2) (>= {v('TripT')} 6.6)) (`self.LandTrip`))
  (if (`local.Done`)
    (`self.LandTrip`)
    (if (`KismetSystemLibrary.IsValid` {v('TripSnd')}) (`AudioComponent.Stop` {v('TripSnd')}))
    {s('TripHide','false')} {s('TripFull','false')} {s('Mode',1)} {s('RegionT',3.0)}
    (`self.SaveGame`)))
; ------------------------------------------------------------ ancient sliding stones
(fn `Ruin`
  (params (Which :type Integer))
  {s('PZId','Which')} {s('PKind',0)}
  (if (>= {ag('Ruins','Which')} 2) {say('The chamber is quiet now. Its guardian walks the world with you.')}
    (elif (== {ag('Ruins','Which')} 1) {say(cat(name('(+ 224 Which)'),'" is still here, and it is watching you."'),'^E to face it, ^X to leave.')} {s('Pending','(+ 300 Which)')})
    (else
      {s('PN',si(3,4,'(< Which 12)'))} (`self.Scramble`)
      {s('PSel',si('(- (`self.PB`) 1)','(+ (`self.PB`) 1)','(> '+mod(v('PB'),v('PN'))+' 0)'))} {s('PDone','false')} {s('Hint','false')} {s('Moves',0)} {s('Mode',10)} {snd('S_Perk',.5,.6)})))
(fn `Scramble`
  {clr('PZ')}
  (for _i (range (* {v('PN')} {v('PN')})) {add('PZ','_i')})
  {s('PB',"(- (* (`self.PN`) (`self.PN`)) 1)")} {s('PLast',-1)}
  (for _j (range (* 50 {v('PN')}))
    {s('Slot',f'({M}RandomIntegerInRange` 0 3)')}
    (`self.Slide` {nx(v('Slot'))} {ny(v('Slot'))} true)))
; Moves the stone beside the gap in direction (DX, DY)
(fn `Slide`
  (params (DX :type Integer) (DY :type Integer) (Quiet :type Boolean))
  (locals (C :type Integer) (R :type Integer) (T :type Integer) (B :type Integer))
  (set `local.B` {v('PB')})
  (set `local.C` (- {mod(v('PB'),v('PN'))} DX))
  (set `local.R` (- {div(v('PB'),v('PN'))} DY))
  (set `local.T` (+ (* (`local.R`) {v('PN')}) (`local.C`)))
  (if (and (and (>= (`local.C`) 0) (< (`local.C`) {v('PN')})) (and (>= (`local.R`) 0) (< (`local.R`) {v('PN')})))
    (if (or (not Quiet) (!= (`local.T`) {v('PLast')}))
      ({AR}Array_Swap` {v('PZ')} (`local.B`) (`local.T`))
      {s('PLast','(`local.B`)')} {s('PB','(`local.T`)')}
      (if (not Quiet) {s('Moves','(+ (`self.Moves`) 1)')} {snd('S_Hit',.5,.7)}))
    (else (if (not Quiet) {snd('S_Empty',.4)}))))
; A dojo master: one win each, in order, and only after the dojo's own trial
(fn `DojoTalk`
  (params (Which :type Integer))
  (if (> {ag('Trophies','Which')} 0) {say(cat(sel('Which',MAST,'String'),'": You already have my trophy, hunter. A dojo is won once, and you won it well."'),sel('Which',['The drums still talk about it.','The petals you knocked loose never grew back. I like it that way.','I kept the crack you made in the floor.','The tide remembers you.','My claws are back in their amber. Dreaming of a rematch they will not get.','Sleep well. You earned it.','Look up now and then. That is me, waving.','I SAID IT WAS A GREAT MATCH!','The brambles grew a flower where you stood.','Go on. The pagoda is waiting.'],'String'),who=sel('Which',[12,13,14,18,19,20,21,22,23,24]))}
    (elif (and (> Which 0) (<= {ag('Trophies','({M}Max` 0 (- Which 1))'.replace('{M}',M))} 0)) {snd('S_Empty',.6)} {say(cat('"One dojo at a time, hunter. Win the trophy of the "',sel('({M}Max` 0 (- Which 1))'.replace('{M}',M),DOJN,'String'),'" Dojo first."'),cat('"You will find it in "',sel('({M}Max` 0 (- Which 1))'.replace('{M}',M),HD['town'],'String'),'"."'),who=sel('Which',[12,13,14,18,19,20,21,22,23,24]))})
    (else {say('Before anyone faces me, they clear every floor of this dojo.','Put a boulder on every gold plate and my gate will open.',who=sel('Which',[12,13,14,18,19,20,21,22,23,24]))})))
; ------------------------------------------------------------ trials.  PKind: 1 lamps, 2 echo, 3 code
(fn `OpenTrial`
  (params (Which :type Integer))
  {s('PZId','Which')} {s('PKind',sel('Which',TRY))} {s('PDone','false')} {s('Moves',0)} {s('PB',0)} {s('PLast',-1)} {clr('PZ')} {clr('PG')} {clr('PH')}
  (switch `int` {v('PKind')}
    (:`1`
      {s('PN',si(3,4,'(< Which 5)'))}
      (for _i (range (* {v('PN')} {v('PN')})) {add('PZ',1)})
      (for _j (range (+ 5 {v('PN')})) (`self.Press` ({M}RandomInteger` (* {v('PN')} {v('PN')}))))
      {s('Slot',0)} (for _i (range {ln('PZ')}) {s('Slot',f"(+ {v('Slot')} {ag('PZ','_i')})")})
      (if (== {v('Slot')} {ln('PZ')}) (`self.Press` 0)))
    (:`2` {s('PN',f"(+ 4 {div('Which',3)})")} (for _i (range {v('PN')}) {add('PZ',f'({M}RandomInteger` 4)')}))
    (:`3` {s('PN',4)} (for _i (range 4) {add('PZ',f'({M}RandomInteger` 6)')} {add('PG',0)})))
  {s('Mode',10)} {s('FxT',0.0)} {snd('S_Perk',.5,.7)})
(fn `Press`
  (params (At :type Integer))
  (for _i (range {ln('PZ')})
    (if (<= (+ ({M}Abs_Int` (- {mod('_i',v('PN'))} {mod('At',v('PN'))})) ({M}Abs_Int` (- {div('_i',v('PN'))} {div('At',v('PN'))}))) 1) {aset('PZ','_i',f"(- 1 {ag('PZ','_i')})")})))
(fn `TickTrial`
  (locals (D :type Integer) (R :type Integer) (N :type Integer) (A :type Integer) (B :type Integer))
  (if {v('PDone')}
    (if (> {v('FxT')} 1.3)
      {aset('Trial',v('PZId'),1)} (`self.SaveGame`)
      (if (< {v('PZId')} 10)
        {say('The trial is passed! The whole dojo drums its feet on the floor.',cat(sel(f"({M}Min` 9 {v('PZId')})",MAST,'String'),'" steps into the ring. (^E to fight, ^X to leave)"'))} {s('Pending',f"(+ 1 {v('PZId')})")}
        (else {say('Clunk. Somewhere in the wall, a heavy lock lets go. The stairs are open!')})))
  (elif {v('Back')} {s('Mode',1)} {snd('S_Empty',.5)})
  (else
    (switch `int` {v('PKind')}
      (:`1`
        (if (!= {v('NavX')} 0) {s('PB',f"(+ (* {v('PN')} {div(v('PB'),v('PN'))}) {mod('(+ (+ '+mod(v('PB'),v('PN'))+' '+v('NavX')+') '+v('PN')+')',v('PN'))})")})
        (if (!= {v('NavY')} 0) {s('PB',mod(f"(+ (+ {v('PB')} (* {v('PN')} {v('NavY')})) {ln('PZ')})",ln('PZ')))})
        (if {v('Ok')}
          (`self.Press` {v('PB')}) {s('Moves','(+ (`self.Moves`) 1)')} {snd('S_Hit',.5,1.1)}
          (set `local.N` 0) (for _i (range {ln('PZ')}) (set `local.N` (+ (`local.N`) {ag('PZ','_i')})))
          (if (== (`local.N`) {ln('PZ')}) {s('PDone','true')})))
      (:`2`
        (set `local.N` ({M}FFloor` (/ (- {v('FxT')} 0.8) 0.6)))
        (if (and (and (>= (`local.N`) 0) (< (`local.N`) {v('PN')})) (!= (`local.N`) {v('PLast')}))
          {s('PLast','(`local.N`)')} {snd('S_Hit',.7,'(+ 0.7 (* 0.25 '+fl(ag('PZ','(`local.N`)'))+'))')})
        (if {v('Ok')} {s('FxT',0.0)} {s('PLast',-1)} {s('PB',0)})
        (if (and (>= (`local.N`) {v('PN')}) (or (!= {v('NavX')} 0) (!= {v('NavY')} 0)))
          (set `local.D` {si(si(0,3,f"(> {v('NavY')} 0)"),si(2,1,f"(> {v('NavX')} 0)"),f"(!= {v('NavY')} 0)")})
          (if (== (`local.D`) {ag('PZ',v('PB'))})
            {s('PPad','(`local.D`)')} {s('PFl',v('Clock'))} {s('PB','(+ (`self.PB`) 1)')} {snd('S_Hit',.7,'(+ 0.7 (* 0.25 '+fl('(`local.D`)')+'))')}
            (if (>= {v('PB')} {v('PN')}) {s('PDone','true')})
            (else {snd('S_Empty',.8)} {s('Moves','(+ (`self.Moves`) 1)')} {s('FxT',0.0)} {s('PLast',-1)} {s('PB',0)}))))
      (:`3`
        {s('PB',mod(f"(+ (+ {v('PB')} {v('NavX')}) 4)",4))}
        (if (!= {v('NavY')} 0) {aset('PG',v('PB'),mod(f"(+ (- {ag('PG',v('PB'))} {v('NavY')}) 6)",6))})
        (if {v('Ok')}
          (set `local.R` 0) (set `local.N` 0)
          (for _i (range 4) (if (== {ag('PG','_i')} {ag('PZ','_i')}) (set `local.R` (+ (`local.R`) 1))))
          (for _c (range 6)
            (set `local.A` 0) (set `local.B` 0)
            (for _i (range 4) (if (== {ag('PG','_i')} _c) (set `local.A` (+ (`local.A`) 1))) (if (== {ag('PZ','_i')} _c) (set `local.B` (+ (`local.B`) 1))))
            (set `local.N` (+ (`local.N`) ({M}Min` (`local.A`) (`local.B`)))))
          (if (>= {ln('PH')} 36) (for _i (range 6) ({AR}Array_Remove` {v('PH')} 0)))
          (for _i (range 4) {add('PH',ag('PG','_i'))}) {add('PH','(`local.R`)')} {add('PH','(- (`local.N`) (`local.R`))')}
          {s('Moves','(+ (`self.Moves`) 1)')}
          (if (== (`local.R`) 4) {s('PDone','true')} (else {snd('S_Hit',.6,.8)})))))
    (if {v('PDone')} {s('FxT',0.0)} {snd('S_Catch',.8)}))))
; Goldspire Tower (Side 0) and the Bureau Annex (Side 1), floor by floor
(fn `HqSpot`
  (params (Side :type Integer) (K :type Integer))
  (bind _boss {sel('Side',[58,60])}) (bind _t (+ 10 (* 2 Side)))
  (if (== K 0)
    (if (> {ag('Beat','_boss')} 0) (`self.HqGo` (+ 86 (* 3 Side)))
      (else {snd('S_Empty',.6)} {say('The stairs are roped off. A card reads: Staff only, by order of the front desk.',ss('"Lenora Vault runs this lobby. You will have to get past her first."','"Inspector Marsh runs this lobby. You will have to get past him first."'.replace('him','them'),'(== Side 0)'))}))
    (elif (or (== K 1) (== K 3))
      (if (> {ag('Trial',f"(+ _t {si(0,1,'(== K 1)')})")} 0) {say('The panel is asleep. The stairs are already open.')}
        (else {say('SECURITY PANEL. It controls the door to the stairs.','Try to crack it? (^E to try, ^X to leave)')} {s('Pending',f"(+ (+ 400 _t) {si(0,1,'(== K 1)')})")})))
    (elif (<= {ag('Trial',f"(+ _t {si(0,1,'(== K 2)')})")} 0) {snd('S_Empty',.6)} {say('The stair door is locked. The panel on the left must run it.')})
    (elif (== K 2) (`self.HqGo` (+ 87 (* 3 Side))))
    (else (`self.HqGo` (+ 88 (* 3 Side))))))
(fn `HqGo`
  (params (Rm :type Integer))
  (`self.Go` 31 (+ (* 16 {mod('Rm',4)}) 7) (+ (* 12 {div(mod('Rm',16),4)}) 10) 3))
; Moves the outline one stone over; it hops across the gap, and stays put at the rim
(fn `PickStone`
  (params (DX :type Integer) (DY :type Integer))
  (locals (C :type Integer) (R :type Integer))
  (set `local.C` (+ {mod(v('PSel'),v('PN'))} DX)) (set `local.R` (+ {div(v('PSel'),v('PN'))} DY))
  (if (== (+ (* (`local.R`) {v('PN')}) (`local.C`)) {v('PB')}) (if (and (and (>= (`local.C`) 0) (< (`local.C`) {v('PN')})) (and (>= (`local.R`) 0) (< (`local.R`) {v('PN')})))
    (set `local.C` (+ (`local.C`) DX)) (set `local.R` (+ (`local.R`) DY))))
  (if (and (and (>= (`local.C`) 0) (< (`local.C`) {v('PN')})) (and (>= (`local.R`) 0) (< (`local.R`) {v('PN')})))
    {s('PSel',"(+ (* (`local.R`) "+v('PN')+") (`local.C`))")} {snd('S_Hit',.25,1.4)}
    (else {snd('S_Empty',.25)})))
(fn `TickPuzzle`
  (locals (Old :type Integer))
  (if {v('PDone')}
    (if (or (> {v('FxT')} 3.0) (and {v('Ok')} (> {v('FxT')} 0.6)))
      {aset('Ruins',v('PZId'),1)} (`self.SaveGame`)
      {say('The last stone clicks into place. The whole chamber shakes!',cat('"The ancient "',name("(+ 224 (`self.PZId`))"),'" wakes from its long sleep!"'))}
      {s('Pending',"(+ 300 (`self.PZId`))")})
    (else
      (if (!= {v('NavX')} 0) (`self.PickStone` {v('NavX')} 0) (elif (!= {v('NavY')} 0) (`self.PickStone` 0 {v('NavY')})))
      (if {v('Back')}
        (bind _mx (- {mod(v('PB'),v('PN'))} {mod(v('PSel'),v('PN'))})) (bind _my (- {div(v('PB'),v('PN'))} {div(v('PSel'),v('PN'))}))
        (if (== (+ (* _mx _mx) (* _my _my)) 1)
          (set `local.Old` {v('PB')}) (`self.Slide` (- {mod(v('PB'),v('PN'))} {mod(v('PSel'),v('PN'))}) (- {div(v('PB'),v('PN'))} {div(v('PSel'),v('PN'))}) false) {s('PSel','(`local.Old`)')}
          (else {snd('S_Empty',.5)})))
      (if {v('Ok')} {s('Hint',f"(not {v('Hint')})")})
      (if {v('MenuKey')} {s('Mode',1)} {snd('S_Empty',.5)}
        (else
          {s('Slot',0)}
          (for _i (range {ln('PZ')}) (if (!= {ag('PZ','_i')} _i) {s('Slot',1)}))
          (if (and (== {v('Slot')} 0) (> {v('Moves')} 0)) {s('PDone','true')} {s('FxT',0.0)} {snd('S_Catch',.8)}))))))
(fn `Interact`
  (locals (What :type String))
  (bind _tx (+ {v('PX')} {nx(v('Dir'))}))
  (bind _ty (+ {v('PY')} {ny(v('Dir'))}))
  (set `local.What` {tile('_tx','_ty')})
  (`self.CountKinds`)
  (if {JIGON} (`self.JigTap`)
    (elif (and {INHALL} (and {NDN} (and (>= {mod('_ty',24)} 11) (<= {mod('_ty',24)} 12)))) {say(ss('"The stone gate is shut tight. It opens when the picture on the floor is whole."','"The stone gate is shut tight. It opens when every gold plate has a boulder on it."',f"(== {ag('FlK',IDX)} 1)"))})
    (elif (== (`local.What`) "1")
    (if (>= {v('Kinds')} {ALL})
      {say('Every single kind! The valley has never felt so lively. You did what I only dreamed of.',who=1)}
      (else {say(cat('"Your field notes have "',st(v('Kinds')),'" of 257 creatures. "',ss('"The summit gate should open for you now!"','"Twelve are enough to open the summit gate."',f"(>= {v('Kinds')} {GATE})")),'There are ten elements now, and each one beats two others. Your field notes say who beats whom.',who=1)})))
    (elif (== (`local.What`) "2") {say('Shh! All sorts of creatures hide in the reeds around this pond.','Fire your spark when the ring crosses the middle of the creature. A tired one is much easier to win over.',who=2)})
    (elif (== (`local.What`) "3")
      (if (>= {v('Kinds')} {GATE})
        {say('Twelve kinds already? Then the gate is open. Monolo waits in the ring of light.','It is made of Stone, so bring something with Rhythm!',who=3)}
        (else {say('The gate opens for hunters who have befriended twelve kinds of creature.','Try the pond, the amber ridge in the east and the glow grove in the northwest.',who=3)})))
    (elif (== (`local.What`) "4") {say('CROSSROADS: Pond and glow grove west. Amber ridge east. Summit gate north. Springhollow south.')})
    (elif (== (`local.What`) "5") {say('GLOW GROVE: Moon creatures drift here. Wild levels 10 to 13.')})
    (elif (== (`local.What`) "6") {say('AMBER RIDGE: Shard and Stone creatures live here. Wild levels 8 to 11.')})
    (elif (== (`local.What`) "h")
      (`self.HealTeam`)
      {s('Dir',v('Dir'))}
      (`self.SaveGame`)
      {snd('S_Perk',.6)}
      {say('The cool water sparkles. Your team feels wonderful again!')})
    (elif (== (`local.What`) "7") {say('SOUTH ROAD: Lanternport, city by the harbor. Wild levels 6 to 9.')})
    (elif (== (`local.What`) "q") {say('Welcome to LANTERNPORT! Dot\'s Bodega east, the hoop court and gardens ahead, the harbor south. Springhollow is back north.','The Cozy Nest Daycare is on the top street, under the green and white awning.')})
    (elif (== (`local.What`) "t") {say('HARBOR WALK: Loop Records and Dock Market. Boats may leave by the south edge for the open sea.')})
    (elif (== (`local.What`) "u") {say('HOOP COURT: Open to everyone. Creatures play for free.')})
    (elif (== (`local.What`) "k") {say('Yo, I\'m Tempo! Hear that beat? I made it on two tape decks and a kitchen drum.','Vinylet comes out of the weeds when the bass is right. Thorn moves mess it up, so watch your matchup!',who=5)})
    (elif (== (`local.What`) "l") {say('Name\'s Wharf. I have worked these docks for twenty years.','Bureau trucks go in one end of that green-door building, and Goldspire boxes come out the other. Funny, that.',who=6)})
    (elif (== (`local.What`) "n") {say('Afternoon, baby. Miss Opal. I scrub these white steps every single morning.','Goldspire wants to buy this whole block, and the Bureau keeps taking beasts away in trucks. Somebody ought to stand up to them, baby.',who=7)})
    (elif (== (`local.What`) "@")
      {s('Slot',-1)}
      (for _i (range {ln('SKey')}) (if (== {ag('SKey','_i')} (+ (+ (* 4096 {v('Area')}) (* 64 _ty)) _tx)) {s('Slot',ag('SId','_i'))}))
      (`self.Spot` {v('Slot')}))
    (elif (== (`local.What`) "z") {say('You look through the telescope. Far across the water, a lighthouse blinks. Maybe someday...')})
    (elif (== (`local.What`) "x") {say('The gate is locked. It opens once you have befriended twelve kinds of creature.')})
    (elif (== (`local.What`) "m")
      (if (> {ag('Dex',4)} 0)
        {say('The stone ring hums softly. Monolo walks with you now.')}
        (else (`self.StartBattle` 4 18 4))))))
(fn `Spot`
  (params (Id :type Integer))
  (bind _dj {si('(- Id 10)',si('(- Id 20)',-1,'(and (>= Id 23) (<= Id 29))'),'(and (>= Id 10) (<= Id 12))')})
  (bind _djc ({M}Max` 0 _dj))
  (if (>= Id 1000) {say(ag('PLine','(- Id 1000)'),who='(- Id 885)')}
    (elif (>= Id 960)
      (if (> {ag('Homes','(- Id 957)')} 0) (`self.Go` {ag('EsR','(- Id 960)')} {ag('EsPX','(- Id 960)')} {ag('EsPY','(- Id 960)')} 3)
        (else {say(cat('"FOR SALE: "',ag('HName','(- Id 957)'),'", "',st(ag('HPrice','(- Id 957)')),'" Deth Dollars. Ask at Key Realty in this town."'))})))
    (elif (>= Id 900) {say(cat(ag('CName','(- Id 900)'),'": "',ag('CLine','(- Id 900)')),ss('"Up for another game of Stoop Clash? (^E to play, ^X to leave)"','"Ever played Stoop Clash? Attach Sparks, evolve and attack. Knock out four to win. (^E to play, ^X to leave)"',f"(> {ag('CWin','(- Id 900)')} 0)"),who=ag('CNp','(- Id 900)'))} {s('Pending','(- Id 400)')})
    (elif (>= Id 650) {say(ag('GSTxt','(- Id 650)'))})
    (elif (== Id 620) {s('Shop',6)} {s('Mode',8)} {s('Cursor',0)} {s('Msg','"Welcome in! Wraps, plates, teas and treats. What do you need?"')} {snd('S_Hit',.4,1.2)})
    (elif (== Id 648) (`self.OpenNest`))
    (elif (== Id 640) (if {DN} {say('The bell hums. This floor is finished, and it stays that way.')} (else (`self.ResetBoulders`) {snd('S_Catch',.6,1.4)} {say(ss('"DING! The pieces slide back to where they started."','"DING! The boulders roll back to where they started."',f"(== {ag('FlK',IDX)} 1)"))})))
    (elif (== Id 645)
      (if (> {ag('Rides',3)} 0) {s('Ride',0)} {s('Afloat','false')} (`self.StartVoyage` 1 {si(v('Area'),'(- '+v('Area')+' 2)','(< '+v('Area')+' 3)')})
        (else {say('The dock is clear and the sea is calm, but you need a boat to sail from here.','Any ride garage sells the boat. To rent one for a single trip, open World map, pick a harbor and press ^R.')})))
    (elif (== Id 646) {say(ss('"TOWN DOCK: Your boat is tied up and ready. Walk to the end of the pier and press ^E to set sail for the islands."','"TOWN DOCK: Boats sail from the end of the pier to every harbor and island. Ride garages sell them."',f"(> {ag('Rides',3)} 0)"))})
    (elif (and (== Id 641) (== {ag('FlK',IDX)} 1)) {say('FLOOR JIGSAW: Stand on a piece and press ^E to lift it. Press ^E on another piece and the two trade places.',ss('"Some pieces are turned. Press ^E twice on the same piece to turn it. Make the picture whole and the gate opens."','"Make the picture whole and the gate opens. The bell on the right starts it over."',f"(>= {HALL} 5)"))})
    (elif (== Id 641) {say('BOULDER FLOOR: Walk into a boulder to push it one step. You can push, but never pull.','Put a boulder on every gold plate and the gate opens. If you get stuck, ring the bell on the right to start over.')})
    (elif (== Id 647) {say('You knock. Nobody answers, but something smells good in there. A note on the door says: Gone to the market!')})
    (elif (>= Id 600) (`self.HqSpot` {div('(- Id 600)',5)} {mod('(- Id 600)',5)}))
    (elif (and (>= _dj 0) (or (or (> {ag('Trophies','_djc')} 0) (<= {ag('Trial','_djc')} 0)) (and (> _djc 0) (<= {ag('Trophies',f'({M}Max` 0 (- _djc 1))')} 0)))) (`self.DojoTalk` _dj))
    (elif (and (>= Id 300) (< Id 350)) (`self.RouteSpot` (- Id 300)))
    (elif (and (>= Id 100) (< Id 120)) (`self.Ruin` (- Id 100)))
    (elif (>= Id 440) (`self.Villain` (- Id 440)))
    (elif (== Id 434) (`self.CountCrew` 0) (if (>= {v('Slot')} 4) (`self.Go` {room(8)}) (else {say('GOLDSPIRE HOLDINGS. The glass doors do not move. A voice says: Appointments only.',cat('"Beat four of their brokers and closers, and they will have to see you. You have beaten "',st(v('Slot')),'" of 7."'))})))
    (elif (== Id 435) (`self.CountCrew` 7) (if (>= {v('Slot')} 4) (`self.Go` {room(9)}) (else {say('BUREAU OF QUIET STREETS. A sign reads: Closed for your protection.',cat('"Beat four of their officers, and someone will open up. You have beaten "',st(v('Slot')),'" of 7."'))})))
    (elif (== Id 433) (if (and (> {ag('Beat',59)} 0) (> {ag('Beat',61)} 0)) (if (>= {v('Story')} 18) (`self.Go` {room(15)}) (else {say('Both keys turn, and the lift hums. Then it stops. Going down there without the whole song would be a mistake.',cat('"Your goal: "',ag('BGoal',f"({M}Max` 0 (- {v('Story')} 1))")))})) (else {say('The lift has one extra button, with no number on it. It needs two keys: one gold, one green.','Sterling Crane carries the gold key. Director Holt, at the Bureau, carries the green one.')})))
    (elif (== Id 432) {say('Gold bars, stacked to your chin. Every one is stamped with a tiny beast.')})
    (elif (>= Id 430) (if (> {ag('Beat',62)} 0) {say('The cage is open. Somebody small left a thank-you scratch on the floor.')} (else {say('A little beast looks up at you through the bars. The lock needs a key from the very top.')})))
    (elif (and (>= Id 130) (< Id 150)) {say(ag('TLine','(- Id 130)'),who='(- Id 74)')})
    (elif (>= Id 160) {say(ag('RLine','(- Id 147)'),'^E to fight, ^X to leave.',who='(- Id 135)')} {s('Pending','(- Id 146)')})
    (else
  (switch `int` Id
    (:`0` (if (> {ag('Homes',0)} 0) (`self.Go` {room(0)}) (else {say('FOR SALE: A cozy cottage in Springhollow. Ask at any Key Realty. There is one in every town.')})))
    (:`1` (if (> {ag('Homes',1)} 0) (`self.Go` {room(1)}) (else {say('FOR SALE: A sunny rowhouse apartment. Ask at any Key Realty. There is one in every town.')})))
    (:`2` (if (> {ag('Homes',2)} 0) (`self.Go` {room(2)}) (else {say('FOR SALE: A grand villa with a view of the pagoda. Ask at Key Realty down the street.')})))
    (:`3` (if (>= {v('Badges')} 10) (`self.Go` {room(10)})
      (else {say('The great pagoda is shut. The Hokage San wait inside, one on each floor.',cat('"Only hunters with all ten dojo trophies may enter. You hold "',st(v('Badges')),'" of 10."'))})))
    (:`4` (if (>= {v('HMP')} 4) {s('HMP','(- (`self.HMP`) 4)')} {say('An old rune glows on the stone. You raise your hand and cast Thunder Chord...','The rock rings like a bell, and a passage opens!')} {snd('S_Perk',.7,.7)} {s('Pending',201)}
      (else {say('An old rune glows on the stone. It is waiting for a spell, but you are out of magic. Rest first.')})))
    (:`5` (if (> {v('Won7')} 0) {say('LOOP RECORDS: The clerk spots your trophy and nods. "Back room is for champions. Go on in."'.replace('"','`').replace('`',"'"))} {s('Pending',202)}
      (else {say('LOOP RECORDS: A door in the back reads CHAMPIONS ONLY. Win a trophy and it might open.')})))
    (:`6` {s('Shop',0)} {s('Mode',8)} {s('Cursor',0)} {s('Msg','"Brass: Good steel for good people. Take a look!"')} {snd('S_Hit',.4,1.2)})
    (:`7` {s('Shop',1)} {s('Mode',8)} {s('Cursor',0)} {s('Msg','"Volta: Everything here hums, sparks or booms!"')} {snd('S_Hit',.4,1.2)})
    (:`8` (`self.HealTeam`) (`self.SaveGame`) {snd('S_Perk',.6)} {say('Welcome to the Heal House! I am Juno. Give me one moment...','There! Your team is rested, and your magic is full again.',who=9)})
    (:`9` {s('Shop',2)} {s('Mode',8)} {s('Cursor',f'''({M}Clamp` {si(f"(- {ROOMP(v('PX'),v('PY'))} 10)",si(f"(+ 6 {ROOMP(v('PX'),v('PY'))})",si(2,v('Area'),f"(== {v('Area')} 3)"),f"(== {v('Area')} 4)"),f"(== {v('Area')} 32)")} 0 12)''')} {s('Msg','"Ms. Keys: Every hunter needs a home. Which one is yours?"')} {snd('S_Hit',.4,1.2)})
    (:`10` {say('Welcome to the Thunder Dojo! I am Kojo. My three friends are around level 8, and so am I.','Here, hunters and creatures fight side by side. Swing at me, or throw magic at my team! (^E to fight, ^X to leave)',who=12)} {s('Pending',1)})
    (:`11` {say('I am Amara of the Petal Dojo. We bloom at level 11, and we bite.','Do you hear the crowd? They came to see you. (^E to fight, ^X to leave)',who=13)} {s('Pending',2)})
    (:`12` {say('Bram. Stone Dojo. Level 14.','Hit me as hard as you can. (^E to fight, ^X to leave)',who=14)} {s('Pending',3)})
    (:`13` {say('First of the Hokage San. I am Zuri, and my shards are level 40.','Climb past me if you can. (^E to fight, ^X to leave)',who=15)} {s('Pending',11)})
    (:`14` {say('Malik, second of the Hokage San. The moon is with me tonight, at level 44.','Fight well. (^E to fight, ^X to leave)',who=16)} {s('Pending',12)})
    (:`15` {say('So, you reached the top. I am Grand Master Ife. I have waited a long time for someone like you.','Level 48. Everything you have learned, all at once. (^E to fight, ^X to leave)',who=17)} {s('Pending',13)})
    (:`16` (if (> {ag('Found',0)} 0) {say('The chest is empty. The crystals keep humming.')}
      (else {aset('Found',0,1)} {aset('OwnW',11,1)} {aset('Spells',3,1)} {snd('S_Catch',.8)} (`self.SaveGame`) {say('You found the Moonpetal Katana! Equip it from Gear in your holo cast.','A star chart lies under it. You learned the spell Starfall!')})))
    (:`17` (if (> {ag('Found',1)} 0) {say('The chest is empty, but the bass still sounds perfect in here.')}
      (else {aset('Found',1,1)} {aset('OwnW',10,1)} {s('Coins','(+ (`self.Coins`) 800)')} {snd('S_Catch',.8)} (`self.SaveGame`) {say('You found the Piston Edge, half sword and half gun! Equip it from Gear in your holo cast.','There are 800 Deth Dollars in here too!')})))
    (:`18` (`self.HealTeam`) {snd('S_Perk',.6)}
      (if (and (>= {v('TimeMin')} 360.0) (< {v('TimeMin')} 1080.0)) {s('TimeMin',1230.0)} (`self.SaveGame`) {say(ss('"You take a long nap, and everyone wakes up rested. But the game could not be saved. Check your free disk space."','"You take a long nap in your own bed. It is night when everyone wakes up rested, and your adventure is saved."',v('SaveBad')))}
        (else (if (>= {v('TimeMin')} 1080.0) {s('DayN',f"(+ {v('DayN')} 1)")}) {s('TimeMin',420.0)} (`self.SaveGame`) {say(ss('"You sleep until morning, and everyone is rested. But the game could not be saved. Check your free disk space."','"You sleep until morning in your own bed. Everyone wakes up rested, and your adventure is saved."',v('SaveBad')))})))
    (:`19` {say(cat('"Your trophy shelf shows "',st(v('Won7')),'" of 15 trophies."'))})
    (:`20` (if (> {ag('Trophies',10)} 0) (`self.Go` {room(11)}) (else {snd('S_Empty',.6)} {say('The gate to the stairs is locked. Beat Zuri and it opens.')})))
    (:`21` (if (> {ag('Trophies',11)} 0) (`self.Go` {room(12)}) (else {snd('S_Empty',.6)} {say('The gate to the stairs is locked. Beat Malik and it opens.')})))
    (:`22` {say('LOTUS HEIGHTS: The great pagoda of the Hokage San. Win the ten dojos around the world to enter. RIDES, healing, homes and guns are close by.')})
    (:`23` {say('Nia, Tide Dojo. Level 17, and the water is rising.','Stay on your feet if you can. (^E to fight, ^X to leave)',who=18)} {s('Pending',4)})
    (:`24` {say('Rashad here, keeper of the Amber Dojo. Level 20!','My claws have been in amber for a thousand years. They woke up hungry. (^E to fight, ^X to leave)',who=19)} {s('Pending',5)})
    (:`25` {say('Shh. This is the Moon Dojo. I am Selah, and we fight at level 23.','Keep your eyes open. My friends like the dark. (^E to fight, ^X to leave)',who=20)} {s('Pending',6)})
    (:`26` {say('You climbed all the way to the Wing Dojo? I am Dante. Level 26.','Nothing up here touches the ground. Try to keep up. (^E to fight, ^X to leave)',who=21)} {s('Pending',7)})
    (:`27` {say('IMANI! Echo Dojo! Level 29! Say it back to me!','Louder! All right, now show me how your team sounds. (^E to fight, ^X to leave)',who=22)} {s('Pending',8)})
    (:`28` {say('I am Tunde. The Bramble Dojo grew around me. We are level 32.','Thorns do not chase. They wait. (^E to fight, ^X to leave)',who=23)} {s('Pending',9)})
    (:`29` {say('Odessa, tenth and last. The Drake Dojo stands at level 35.','Past me there is only the pagoda. Earn it. (^E to fight, ^X to leave)',who=24)} {s('Pending',10)})
    (:`30` (`self.HealTeam`) (`self.SaveGame`) {snd('S_Perk',.6)} {say(ss('"HEAL HOUSE: Your team is rested. But the game could not be saved. Check your free disk space."','"HEAL HOUSE: Your team is rested, your magic is full, and your adventure is saved."',v('SaveBad')))})
    (:`31` {s('Shop',3)} {s('Mode',8)} {s('Cursor',0)} {s('Msg','"Every ride here purrs. What are you driving home?"')} {snd('S_Hit',.4,1.2)})
    (:`32` (if (> {ag('Trophies',12)} 0) (`self.Go` 18 47 46 3) (else {say('A wooden door blocks this cave. It is barred from the inside. Somebody behind it is humming, badly.','A sign reads: Only a champion of the Hokage San may knock.')})))
    (:`34` {s('Shop',4)} {s('Mode',8)} {s('Cursor',0)} {s('TalkTo',4)} {s('Msg','"Dot: Hey hon! Plates are on the house. What else can I get you?"')} {snd('S_Hit',.4,1.2)})
    (:`39` {s('Shop',5)} {s('Mode',8)} {s('Cursor',0)} {s('Msg','"Luma: The moon said you were coming. It also said to bring money."')} {snd('S_Hit',.4,1.2)})
    (:`35` {say('The fridges hum. Quarter juice in every color, and one bottle that is looking back at you.')})
    (:`36` {say(sel(f'({M}RandomInteger` 3)',['Hot chips, sour candy, and a can of soup older than you.','Everything on this shelf is orange. Your fingers would be too.','A tiny beast is asleep behind the cookies. You put the box back very gently.'],'String'))})
    (:`37` {snd('S_Perk',.5,1.8)} {say(sel(f'({M}RandomInteger` 3)',['Penny the shop cat blinks at you. Slowly. That means yes.','Penny purrs so hard that the milk crate buzzes.','Penny bats at the light on your wristband. She has opinions about your team.'],'String'))})
    (:`38` {say('BEAST BLASTER. A paper sign on the screen says OUT OF ORDER. It has said that since 1994.')})
    (:`33` {say(ag('TSign',"({M}Clamp` (- (`self.Area`) 5) 0 9)".replace('{M}',M)))})))))
; Hunters, signs and chests along the roads
(fn `RouteSpot`
  (params (Which :type Integer))
  (if (< Which 20)
    (if (> {ag('Beat','(+ 63 Which)')} 0) {say(ag('RtAft','Which'),who='(+ 95 Which)')}
      (else {say(ag('RtPre','Which'),'^E to fight, ^X to leave.',who='(+ 95 Which)')} {s('Pending','(+ 64 Which)')}))
    (elif (< Which 40) {say(ag('RtSign','(- Which 20)'))})
    (elif (> {ag('Found','(- Which 38)')} 0) {say('The chest is empty. You already took the good stuff.')})
    (else {aset('Found','(- Which 38)',1)} {s('Coins','(+ (`self.Coins`) (+ 200 (* 100 (- Which 40))))')} {s('Treats','(+ (`self.Treats`) 3)')} {snd('S_Catch',.8)} (`self.SaveGame`)
      {say(cat('"You found "',st('(+ 200 (* 100 (- Which 40)))'),'" Deth Dollars and three Beast treats!"'))})))
; How many of a gang's seven street crew have lost to you, in Slot
(fn `CountCrew`
  (params (From :type Integer))
  {s('Slot',0)}
  (for _i (range 7) (if (> {ag('Beat','(+ 44 (+ From _i))')} 0) {s('Slot','(+ (`self.Slot`) 1)')})))
(fn `Villain`
  (params (Which :type Integer))
  (if (> {ag('Beat','(+ 44 Which)')} 0) (if (>= Which 14) {say('A candle and fresh flowers.',ag('VAfter','Which'))} (else {say(ag('VAfter','Which'),who='(+ 76 Which)')}))
    (elif (and (>= Which 14) (or (or (== Which 14) (== Which 16)) (or (== Which 18) (or (and (== Which 15) (> {ag('Beat',58)} 0)) (and (== Which 17) (> {ag('Beat',60)} 0)))))) {say(ag('VPre','Which'),'Only one of us walks away from this. Lose, and you wake up in the hospital. (^E to fight, ^X to leave)',who='(+ 76 Which)')} {s('Pending','(+ 45 Which)')})
    (elif (and (== Which 15) (== {ag('Beat',58)} 0)) {say('Mr. Crane does not take walk-ins. Speak to Ms. Vault in the lobby first.',who='(+ 76 Which)')})
    (elif (and (== Which 17) (== {ag('Beat',60)} 0)) {say('I do not talk to the public. That is what Inspector Marsh is for.',who='(+ 76 Which)')})
    (else {say(ag('VPre','Which'),'^E to fight, ^X to leave.',who='(+ 76 Which)')} {s('Pending','(+ 45 Which)')})))
; Street crew who see the hunter in a straight line within five steps walk over and pick a fight.
; Each one only tries it once in a row, and never on a team far below their level
(fn `Ambush`
  (locals (DX :type Integer) (DY :type Integer) (Far :type Integer) (UX :type Integer) (UY :type Integer) (Open :type Boolean))
  (if (and (>= {v('Story')} 2) (and (not {v('Afloat')}) (<= {v('AmbI')} 0)))
    (for _i (range 14)
      (bind _k (+ 75 _i))
      (if (and (and (== {v('Mode')} 1) (== {ag('NA','_k')} {v('Area')})) (and (<= {ag('Beat','(+ 44 _i)')} 0) (and (!= {v('AmbLast')} (+ _k 1)) (>= (+ {ag('PLevel',0)} 3) {ag('RLv','(+ 44 _i)')}))))
        (set `local.DX` (- {v('PX')} {ag('NX','_k')})) (set `local.DY` (- {v('PY')} {ag('NY','_k')}))
        (set `local.Far` (+ ({M}Abs_Int` (`local.DX`)) ({M}Abs_Int` (`local.DY`))))
        (if (and (<= (`local.Far`) 5) (and (>= (`local.Far`) 1) (or (== (`local.DX`) 0) (== (`local.DY`) 0))))
          (set `local.UX` ({M}Clamp` (`local.DX`) -1 1)) (set `local.UY` ({M}Clamp` (`local.DY`) -1 1))
          (set `local.Open` true)
          (for _j (range (- (`local.Far`) 1))
            (if (< ({ST}FindSubstring` ".gpavsc" {tile('(+ '+ag('NX','_k')+' (* (`local.UX`) (+ _j 1)))','(+ '+ag('NY','_k')+' (* (`local.UY`) (+ _j 1)))')} false false 0) 0) (set `local.Open` false)))
          (if (`local.Open`)
            {s('AmbI','(+ _k 1)')} {s('AmbLast','(+ _k 1)')} {s('AmbT',0.0)} {s('AmbD','(- (`local.Far`) 1)')} {s('AmbX','(`local.UX`)')} {s('AmbY','(`local.UY`)')}
            {s('Dir',si(1,si(2,si(3,0,'(> (`local.UY`) 0)'),'(< (`local.UX`) 0)'),'(> (`local.UX`) 0)'))}
            {s('Mode',13)} {snd('S_Perk',.8,1.9)}))))))
(fn `TickAmbush`
  (params (Dt :type Float))
  {s('AmbT','(+ (`self.AmbT`) Dt)')}
  (if (>= {v('AmbT')} (+ 0.8 (/ {fl(v('AmbD'))} 6.0)))
    {s('AmbT',f"(+ 0.7 (/ {fl(v('AmbD'))} 6.0))")}
    (bind _w (- {v('AmbI')} 76))
    {say(ag('VPre','_w'),'You are not walking away from this one! (^E to fight)',who='(+ 76 _w)')} {s('Pending','(+ 45 _w)')} {s('Trap','true')}))
(fn `StartDuel`
  (params (Who :type Integer))
  {s('Duel','Who')} {s('FoeI',0)} {s('ShownI',0)} {s('RMax',f"(+ 40 (* 8 {ag('RLv',RI)}))")} {s('RHP',v('RMax'))}
  (`self.StartBattle` {ag('RTeam',f"(* 3 {RI})")} {ag('RLv',RI)} {si(0,si(sel(f"({M}Clamp` {div("(- (`self.Duel`) 64)",2)} 0 9)",[0,1,4,0,2,3,4,2,0,4]),si(6,si(7,si(8,si(5,si(11,10,f"(and (>= {v('Duel')} 61) (<= {v('Duel')} 62))"),f"(<= {v('Duel')} 58)"),f"(<= {v('Duel')} 44)"),f"(<= {v('Duel')} 13)"),f"(<= {v('Duel')} 10)"),f"(>= {v('Duel')} 64)"),f"(>= {v('Duel')} {WREN})")}))
; ------------------------------------------------------------ shops
; A chopped cheese grows the lead monster by exactly one level, and it changes form if it is ready
(fn `Feed`
  (locals (Was :type Integer) (Grown :type Integer) (NewLv :type Integer))
  (set `local.Was` {ag('PSpecies',0)})
  (set `local.NewLv` (+ {ag('PLevel',0)} 1))
  {aset('PLevel',0,'(`local.NewLv`)')} {aset('PXP',0,0)}
  {aset('PHP',0,f"(+ {ag('PHP',0)} {ag('HPG','(`local.Was`)')})")}
  {snd('FX_Level',.7)}
  {s('Msg',cat(name('(`local.Was`)'),'" gobbles it up and grows to level "',st('(`local.NewLv`)'),'"!"'))}
  (set `local.Grown` {ag('Evo','(`local.Was`)')})
  (if (and (> (`local.Grown`) 0) (>= (`local.NewLv`) {ag('EvoLv','(`local.Was`)')}))
    {aset('PHP',0,f"(+ {ag('PHP',0)} (- {mhp('(`local.Grown`)','(`local.NewLv`)')} {mhp('(`local.Was`)','(`local.NewLv`)')}))")}
    {aset('PSpecies',0,'(`local.Grown`)')}
    (`self.Grew` (`local.Was`) (`local.Grown`) -1) (`self.ShowGrowth` 8)
    {s('Msg',cat('"A burst of light! "',name('(`local.Was`)'),'" grew into "',name('(`local.Grown`)'),'"!"'))}))
; Sorts the store that is open.  ShOrd: which item stands in each row
(fn `SortShop`
  (params (Keep :type Boolean))
  (locals (N :type Integer) (Nm :type Integer) (At :type Integer) (Was :type Integer))
  (set `local.N` {sel(v('Shop'),[28,27,13,5,8,16,6])}) (set `local.Was` {v('Cursor')})
  ({AR}Array_Resize` {v('ShOrd')} 32) ({AR}Array_Resize` {v('ShKey')} 32)
  (for _i (range (`local.N`))
    (bind _wi (+ _i {sel(v('Shop'),[si(si(25,19,'(>= '+'_i'+' 23)'),1,'(>= '+'_i'+' 5)'),si(si(si(31,26,'(>= '+'_i'+' 22)'),8,'(>= '+'_i'+' 16)'),6,'(>= '+'_i'+' 4)'),0,0,0,0,0])}))
    (bind _pr {sel(v('Shop'),[ag('WPrice','_wi'),ag('WPrice','_wi'),ag('HPrice',f'({M}Min` _i 12)'),ag('RideP',f'({M}Min` _i 4)'),meal(f'({M}Min` _i 7)',ag('PLevel',0)),sel(f'({M}Min` _i 15)',MCP),sel(f'({M}Min` _i 5)',ISP)])})
    {aset('ShKey','_i',f"(+ _i (* 64 {sel(v('ShSort'),['0','_pr','(- 1000000 _pr)',ag('ShRk',f'(+ _i (* 32 '+v('Shop')+'))')])}))")})
  (for _j (range (`local.N`))
    (set `local.At` 0) (bind _kj {ag('ShKey','_j')})
    (for _k (range (`local.N`)) (if (< {ag('ShKey','_k')} _kj) (set `local.At` (+ (`local.At`) 1))))
    {aset('ShOrd','(`local.At`)','_j')} (if (and Keep (== _j (`local.Was`))) (set `local.Nm` (`local.At`))))
  {s('Cursor','(`local.Nm`)')} {s('ShFor',v('Shop'))})
(fn `Kin`
  (params (Sp :type Integer))
  ; the youngest form of a family: firsts and holo growths, the ancients, combo growths, then families of three
  {s('KinR',si(256,si('(- Sp 251)',si(ag('CmbA',f'({M}Clamp` (- Sp 244) 0 6)'),si('Sp',si(f"(+ 5 (* 3 {div('(- Sp 5)',3)}))",'Sp','(>= Sp 5)'),'(>= Sp 224)'),'(>= Sp 244)'),'(>= Sp 251)'),'(>= Sp 256)'))})
; Which egg the two in the nests would leave: species + 1, or 0
(fn `EggCheck`
  (locals (A :type Integer) (B :type Integer))
  {s('EggP',0)}
  (if (== {ln('NSpecies')} 2)
    (`self.Kin` {ag('NSpecies',0)}) (set `local.A` {v('KinR')}) (`self.Kin` {ag('NSpecies',1)}) (set `local.B` {v('KinR')})
    (if (== (`local.A`) 256) {s('EggP','(+ (`local.B`) 1)')} (elif (or (== (`local.B`) 256) (== (`local.A`) (`local.B`))) {s('EggP','(+ (`local.A`) 1)')}))))
; Every step counts, for the egg in your bag and for the two in the nests
(fn `NestStep`
  (if (> {v('EggC')} 0) {s('EggH','(- (`self.EggH`) 1)')} (if (<= {v('EggH')} 0) (`self.Hatch`)))
  (if (and (== {v('Mode')} 1) (and (== {v('EggS')} 0) (== {ln('NSpecies')} 2)))
    (`self.EggCheck`)
    (if (> {v('EggP')} 0)
      {s('EggW','(+ (`self.EggW`) 1)')}
      (if (>= {v('EggW')} {EGGN(v('EggP'))})
        {s('EggS',v('EggP'))} {s('EggW',0)} {say('The Cozy Nest Daycare calls: "There is an egg in the nest, dear! Come and get it."'.replace('"',"'"))} {snd('S_Perk',.7,1.3)}))))
(fn `Hatch`
  (locals (Sp :type Integer) (Far :type Integer))
  (set `local.Sp` (- {v('EggC')} 1)) {s('EggC',0)} {s('EggH',0)}
  (set `local.Far` {si(-9,-10,"(< "+ln('PSpecies')+" 10)")})
  (if (== (`local.Far`) -9)
    {add('PSpecies','(`local.Sp`)')} {add('PLevel',5)} {add('PNick','""')} {add('PXP',0)} {add('PHP',mhp('(`local.Sp`)',5))}
    (else {add('SSpecies','(`local.Sp`)')} {add('SLevel',5)} {add('SNick','""')} {add('SXP',0)} {add('SHP',mhp('(`local.Sp`)',5))}))
  (`self.Grew` (`local.Sp`) (`local.Sp`) (`local.Far`)) (`self.ShowGrowth` 1) (`self.CountKinds`))
(fn `OpenNest`
  (if (and (== {ag('Dex',256)} 0) (> {ln('PSpecies')} 0))
    (if (< {ln('PSpecies')} 10)
      {add('PSpecies',256)} {add('PLevel',8)} {add('PNick','""')} {add('PXP',0)} {add('PHP',mhp(256,8))}
      (else {add('SSpecies',256)} {add('SLevel',8)} {add('SNick','""')} {add('SXP',0)} {add('SHP',mhp(256,8))}))
    {aset('Dex',256,1)} (`self.CountKinds`)
    {say('Nana Bea: Welcome to the Cozy Nest! Leave two Beastkins of the same family with me, go for a walk, and you may find an egg.','Nana Bea: This little one is a Mimeo. It copies whoever shares its nest, so it can pair with anybody. Take it, dear!','Mimeo joined you!')}
    {snd('FX_Level',.8)} (`self.SaveGame`)
    (else {s('Mode',21)} {s('Cursor',0)} {s('Msg','""')} (`self.EggCheck`) {snd('S_Hit',.4,1.2)})))
(fn `TickNest`
  (locals (At :type Integer))
  (if (!= {v('NavY')} 0) {wrap('Cursor',f"(+ 3 {ln('PSpecies')})")} {s('Msg','""')})
  (if (!= {v('NavX')} 0) {s('Cursor',si(3,0,f"(< {v('Cursor')} 3)"))} {s('Msg','""')})
  (if {v('Ok')}
    (if (< {v('Cursor')} 2)
      (set `local.At` {v('Cursor')})
      (if (>= (`local.At`) {ln('NSpecies')}) {s('Msg','"This nest is empty. Pick a friend from your team to stay here."')} {snd('S_Empty',.5)}
        (elif (>= {ln('PSpecies')} 10) {s('Msg','"Your team is full. Leave someone in the meadow first."')} {snd('S_Empty',.6)})
        (else
          {s('Msg',cat(nn('(`local.At`)','N'),'" runs back to you, rested and happy."'))}
          {add('PSpecies',ag('NSpecies','(`local.At`)'))} {add('PLevel',ag('NLevel','(`local.At`)'))} {add('PXP',ag('NXP','(`local.At`)'))} {add('PHP',mhp(ag('NSpecies','(`local.At`)'),ag('NLevel','(`local.At`)')))} {add('PNick',ag('NNick','(`local.At`)'))}
          {' '.join(f'({AR}Array_Remove` {v(a)} (`local.At`))' for a in NEST)}
          {s('EggW',0)} (`self.EggCheck`) (`self.SaveGame`) {snd('S_Catch',.5,1.4)}))
      (elif (== {v('Cursor')} 2)
        (if (<= {v('EggS')} 0) {s('Msg',ss('"The egg in your bag is warm. Keep walking!"','"No egg yet."',f"(> {v('EggC')} 0)"))} {snd('S_Empty',.5)}
          (elif (> {v('EggC')} 0) {s('Msg','"You already carry an egg. Hatch that one first."')} {snd('S_Empty',.6)})
          (else {s('EggC',v('EggS'))} {s('EggS',0)} {s('EggH',EGGN(v('EggC')))} {s('Msg','"You tuck the egg into your bag. It hatches while you walk."')} (`self.SaveGame`) {snd('FX_Catch',.6,1.3)})))
      (else
        (set `local.At` (- {v('Cursor')} 3)) (`self.CountStanding` (`local.At`))
        (if (>= {ln('NSpecies')} 2) {s('Msg','"Both nests are taken. Pick one on the left to bring a friend back."')} {snd('S_Empty',.6)}
          (elif (<= {v('Standing')} 0) {s('Msg','"Someone rested must stay with you!"')} {snd('S_Empty',.6)})
          (else
            {s('Msg',cat(nn('(`local.At`)'),'" curls up in a nest."'))}
            {add('NSpecies',ag('PSpecies','(`local.At`)'))} {add('NLevel',ag('PLevel','(`local.At`)'))} {add('NXP',ag('PXP','(`local.At`)'))} {add('NHP',ag('PHP','(`local.At`)'))} {add('NNick',ag('PNick','(`local.At`)'))}
            {' '.join(f'({AR}Array_Remove` {v(a)} (`local.At`))' for a in TEAM)}
            {s('Cursor',f"({M}Min` {v('Cursor')} (+ 2 {ln('PSpecies')}))")} {s('EggW',0)} (`self.EggCheck`) (`self.SaveGame`) {snd('S_Catch',.5,1.1)}))))
    (elif (or {v('Back')} {v('MenuKey')}) {s('Mode',1)} {s('Msg','""')} {snd('S_Hit',.3,.9)})))
(fn `TickShop`
  (locals (Pos :type Integer))
  (if (!= {v('NavY')} 0) {s('Msg','""')} {wrap('Cursor',sel(v('Shop'),[28,27,13,5,8,16,6]))})
  (if {v('RideKey')} {s('ShSort',mod(f"(+ {v('ShSort')} 1)",4))} (`self.SortShop` false) {s('Msg',sel(v('ShSort'),['Back to shelf order.','Lowest price first.','Highest price first.','By name, A to Z.'],'String'))} {snd('S_Hit',.4,1.4)}
    (else
      (set `local.Pos` {v('Cursor')}) {s('Cursor',ag('ShOrd',v('Cursor')))}
      (`self.ShopBuy`)
      (if (== {v('Mode')} 8) {s('Cursor','(`local.Pos`)')}))))
(fn `ShopBuy`
  (locals (It :type Integer))
  (set `local.It` (+ {v('Cursor')} {sel(v('Shop'),[si(si(25,19,'(>= '+v('Cursor')+' 23)'),1,'(>= '+v('Cursor')+' 5)'),si(si(si(31,26,'(>= '+v('Cursor')+' 22)'),8,'(>= '+v('Cursor')+' 16)'),6,'(>= '+v('Cursor')+' 4)'),0,0,0,0,0])}))
  (if {v('Ok')}
    (if (< {v('Shop')} 2)
      (if (> {ag('OwnW','(`local.It`)')} 0)
        {s('Weapon','(`local.It`)')} {s('Msg',cat('"You equip the "',ag('WName','(`local.It`)'),'"."'))} {snd('S_Perk',.4,1.4)}
        (elif (>= {v('Coins')} {ag('WPrice','(`local.It`)')})
          {s('Coins',f"(- {v('Coins')} {ag('WPrice','(`local.It`)')})")} {aset('OwnW','(`local.It`)',1)} {s('Weapon','(`local.It`)')}
          {s('Msg',cat('"Sold! The "',ag('WName','(`local.It`)'),'" is yours, and equipped."'))} {snd('S_Catch',.6)})
        (else {s('Msg','"You need more Deth Dollars. Win some battles and come back!"')} {snd('S_Empty',.6)}))
      (elif (== {v('Shop')} 4)
        (bind _cost {meal(v('Cursor'),ag('PLevel',0))})
        (if (< {v('Coins')} _cost) {s('Msg','"Dot: You are a little short, hon. Win some battles and come back!"')} {snd('S_Empty',.6)}
          (elif (and (== {v('Cursor')} 1) (>= {ag('PLevel',0)} 100)) {s('Msg','"Dot: Baby, that one is as big as they get!"')} {snd('S_Empty',.6)})
          (elif (or (and (== {v('Cursor')} 2) (> {v('Treats')} 15)) (or (and (== {v('Cursor')} 3) (> {v('Calm')} 450)) (and (> {v('Cursor')} 4) (> {ag('Bag',f'({M}Max` 0 (- '+v('Cursor')+' 5))')} 8)))) {s('Msg','"Dot: Use up what you have first, hon."')} {snd('S_Empty',.6)})
          (else
            {s('Coins',f"(- {v('Coins')} {meal(v('Cursor'),ag('PLevel',0))})")}
            (switch `int` {v('Cursor')}
              (:`0` (`self.HealTeam`) {snd('S_Perk',.6)} {s('Msg','"Dot: Eat up! Your whole team is rested, and your magic is full."')})
              (:`1` (`self.Feed`))
              (:`2` {s('Treats',f"(+ {v('Treats')} 5)")} {snd('S_Catch',.5)} {s('Msg','"Dot: Beasts go wild for these. Your next sparks will catch better."')})
              (:`3` {s('Calm',f"(+ {v('Calm')} 150)")} {snd('S_Perk',.5,1.3)} {s('Msg','"Dot: One sip and wild beasts leave you be for a good long walk."')})
              {' '.join('(:`%d` %s %s %s)'%(k+5,aset('Bag',k,'(+ %s 1)'%ag('Bag',k)),snd('S_Catch',.5),s('Msg','"Dot: One %s, packed to go. Open Items in a battle to use it."'%n)) for k,n in enumerate(ITEMS))}
              (:`4` {snd('S_Perk',.5,1.8)}
                (if (== ({M}RandomInteger` 6) 0) {s('Coins','(+ (`self.Coins`) 20)')} {s('Msg','"Penny eats, trots off, and comes back with 20 Deth Dollars. Good cat."')}
                  (else {s('Msg','"Penny crunches loudly and purrs. You feel appreciated."')})))))))
      (elif (== {v('Shop')} 5)
        (bind _mc {sel(v('Cursor'),MCP)}) (bind _msp {sel(v('Cursor'),MSP)})
        (if (or (or (and (== {v('Cursor')} 0) (> {v('Charm')} 0)) (and (and (> {v('Cursor')} 0) (< {v('Cursor')} 5)) (> {ag('Spells','_msp')} 0))) (and (> {v('Cursor')} 5) (> {ag('Relic',f"({M}Max` 0 (- {v('Cursor')} 6))")} 0))) {s('Msg','"Luma: You already carry that one. I can smell it on you."')} {snd('S_Empty',.6)}
          (elif (and (== {v('Cursor')} 5) (>= {v('HMP')} {v('MMax')})) {s('Msg','"Luma: Your magic is full to the brim. Save your money."')} {snd('S_Empty',.6)})
          (elif (< {v('Coins')} _mc) {s('Msg','"Luma: The stars say you need more Deth Dollars. So does my register."')} {snd('S_Empty',.6)})
          (else
            {s('Coins',f"(- {v('Coins')} {sel(v('Cursor'),MCP)})")} {snd('S_Catch',.7)}
            (if (== {v('Cursor')} 0) {s('Charm',1)} {s('Msg','"Luma: Open Spark in a battle and pick Combine. Two partners, one new beast. No take-backs!"')}
              (elif (== {v('Cursor')} 5) {s('HMP',v('MMax'))} {s('Msg','"Luma: Drink it slowly. There, your magic is full."')})
              (elif (> {v('Cursor')} 5) {aset('Relic',f"({M}Max` 0 (- {v('Cursor')} 6))",1)} (`self.Refresh`) {s('Msg',cat('"Luma: The "',sel(v('Cursor'),MAGIC,'String'),'" is yours. Keep it close. It works by itself, day and night."'))})
              (else {aset('Spells',sel(v('Cursor'),MSP),1)} {s('Msg',cat('"You learned "',ag('SpName',sel(v('Cursor'),MSP)),'"! Cast it with Magic in dojo, pagoda and boss fights."'))})))))
      (elif (== {v('Shop')} 6)
        (bind _ic {sel(v('Cursor'),ISP)})
        (if (< {v('Coins')} _ic) {s('Msg','"You need more Deth Dollars. Win some battles and come back!"')} {snd('S_Empty',.6)}
          (elif (or (and (< {v('Cursor')} 3) (> {ag('Bag',f"({M}Min` 2 {v('Cursor')})")} 8)) (or (and (== {v('Cursor')} 3) (> {v('Treats')} 15)) (or (and (== {v('Cursor')} 4) (> {v('Calm')} 450)) (and (== {v('Cursor')} 5) (>= {v('HMP')} {v('MMax')}))))) {s('Msg','"You cannot carry any more of that right now."')} {snd('S_Empty',.6)})
          (else
            {s('Coins',f"(- {v('Coins')} {sel(v('Cursor'),ISP)})")} {snd('S_Catch',.5)} {s('Msg',cat('"One "',sel(v('Cursor'),ISH,'String'),'", all yours. Come again!"'))}
            (switch `int` {v('Cursor')}
              {' '.join('(:`%d` %s)'%(k,aset('Bag',k,'(+ %s 1)'%ag('Bag',k))) for k in range(3))}
              (:`3` {s('Treats',f"(+ {v('Treats')} 5)")}) (:`4` {s('Calm',f"(+ {v('Calm')} 150)")}) (:`5` {s('HMP',v('MMax'))})))))
      (elif (== {v('Shop')} 2)
        (if (> {ag('Homes','(`local.It`)')} 0) {s('Msg','"That one is already your home."')} {snd('S_Empty',.6)}
          (elif (and (> (`local.It`) 1) (< {v('Won7')} 3)) {s('Msg',cat('"The cottage and the apartment are for everyone. The rest need three trophies. You have "',st(v('Won7')),'"."'))} {snd('S_Empty',.6)})
          (elif (>= {v('Coins')} {ag('HPrice','(`local.It`)')})
            {s('Coins',f"(- {v('Coins')} {ag('HPrice','(`local.It`)')})")} {aset('Homes','(`local.It`)',1)}
            {s('Msg','"Here are the keys! Walk up to the door and step inside."')} {snd('S_Catch',.8)})
          (else {s('Msg','"You need more Deth Dollars. Win some battles and come back!"')} {snd('S_Empty',.6)})))
      (else
        (if (> {ag('Rides','(`local.It`)')} 0) {s('Msg','"That one is already yours."')} {snd('S_Empty',.6)}
          (elif (and (> (`local.It`) 1) (< {v('Won7')} 3)) {s('Msg',cat('"The bicycle and the moped are for everyone. The rest need three trophies. You have "',st(v('Won7')),'"."'))} {snd('S_Empty',.6)})
          (elif (>= {v('Coins')} {ag('RideP','(`local.It`)')})
            {s('Coins',f"(- {v('Coins')} {ag('RideP','(`local.It`)')})")} {aset('Rides','(`local.It`)',1)} {snd('S_Catch',.8)}
            {s('Msg',sel('(`local.It`)',['Sold! Press ^R outdoors to hop on, and again to hop off.','Sold! Press ^R outdoors to ride. She is quick!','Sold! Press ^R to drive. Road trips are free, and wild monsters stay away.','Sold! Walk into any water to sail. For the open sea, press ^E at the end of a town dock.','Sold! Fly free from the World map, or pick it in Rides to take the controls.'],'String'))})
          (else {s('Msg','"You need more Deth Dollars. Win some battles and come back!"')} {snd('S_Empty',.6)}))))
    (elif (or {v('Back')} {v('MenuKey')}) (`self.SaveGame`) {s('Msg','""')} {s('Mode',1)})))
; Growth scenes wait in a list and play one after another
(fn `Grew`
  (params (Was :type Integer) (Now :type Integer) (Mix :type Integer))
  {add('GOld','Was')} {add('GNew','Now')} {add('GMix','Mix')}
  (if (<= {ag('Dex','Now')} 0) {aset('Dex','Now',1)}))
(fn `ShowGrowth`
  (params (After :type Integer))
  (if (> {ln('GOld')} 0) {s('GBack','After')} {s('GT',0.0)} {s('Mode',14)} {snd('FX_Magic',.8,.8)}))
(fn `TickGrow`
  (params (Dt :type Float))
  (locals (Was :type Float))
  (set `local.Was` {v('GT')}) (bind _mx {ag('GMix',0)})
  (bind _rv {sf(6.6,sf(3.0,8.0,'(== _mx -1)'),'(<= _mx -9)')})
  {s('GT','(+ (`self.GT`) Dt)')}
  (if (and (< (`local.Was`) _rv) (>= {v('GT')} _rv)) {snd('FX_Win',.7)} {snd('FX_Level',.5)})
  (if (<= _mx -9)
    (if (or (and (< (`local.Was`) 1.0) (>= {v('GT')} 1.0)) (and (< (`local.Was`) 2.6) (>= {v('GT')} 2.6))) {snd('FX_Tick',.6,.7)})
    (if (and (< (`local.Was`) 3.7) (>= {v('GT')} 3.7)) {snd('FX_Smack',.5,1.5)})
    (if (and (< (`local.Was`) 4.8) (>= {v('GT')} 4.8)) {snd('FX_Power',.6,1.2)})
    (elif (!= _mx -1)
      (if (and (< (`local.Was`) 2.8) (>= {v('GT')} 2.8)) {snd('FX_Magic',.7,1.1)})
      (if (and (< (`local.Was`) 3.8) (>= {v('GT')} 3.8)) {snd('FX_ElRhythm',.5)})
      (if (and (< (`local.Was`) 5.2) (>= {v('GT')} 5.2)) {snd('FX_Power',.7)})))
  (if {v('Ok')}
    (if (and (and (!= _mx -1) (> {v('GT')} 0.5)) (< {v('GT')} (- _rv 0.4))) {s('GT','(- _rv 0.35)')}
      (elif (> {v('GT')} (+ _rv 0.6))
        {' '.join(f"({AR}Array_Remove` {v(a)} 0)" for a in ('GOld','GNew','GMix'))}
        (if (> {ln('GOld')} 0) {s('GT',0.0)} {snd('FX_Magic',.8,.8)}
          (else {s('Mode',v('GBack'))} (`self.CountKinds`) (`self.SaveGame`)))))))

(fn `CheckStory`
  (locals (Met :type Boolean) (Arg :type Integer) (Num :type Integer))
  (if (and (> {v('Opening')} 0) (> {v('Story')} 0))
    (`self.OpenExtra` {sel(f"({M}Clamp` {v('Opening')} 0 5)",[1,1,2,2,2,3])})
  (elif (< {v('Story')} {NS})
    (set `local.Arg` {ag('BArg',v('Story'))})
    (switch `int` {ag('BKind',v('Story'))}
      (:`0` (set `local.Met` true))
      (:`1` (set `local.Met` (== {v('Area')} (`local.Arg`))))
      (:`2` (set `local.Met` (> {ag('Beat','(`local.Arg`)')} 0)))
      (:`3` (set `local.Met` (>= {v('Badges')} (`local.Arg`))))
      (:`4` (`self.CountCrew` 0) (set `local.Met` (>= {v('Slot')} (`local.Arg`))))
      (:`5` (`self.CountCrew` 7) (set `local.Met` (>= {v('Slot')} (`local.Arg`))))
      (:`6` (set `local.Met` (> {ag('Dex','(`local.Arg`)')} 0)))
      (:`7` (for _i (range 20) (if (>= {ag('Ruins','_i')} 1) (set `local.Num` (+ (`local.Num`) 1)))) (set `local.Met` (>= (`local.Num`) (`local.Arg`))))
      (:`8` (set `local.Met` (== {v('Region')} (`local.Arg`))))
      (:`9` (set `local.Met` (>= {ln('PSpecies')} (`local.Arg`))))
      (:`10` (set `local.Met` (or {v('Knock')} (and (>= {v('Area')} 19) (<= {v('Area')} 20))))))
    (`self.OpenScene` (or (`local.Met`) (and (>= {ag('BAlt',v('Story'))} 0) (> {ag('Beat',f"({M}Max` 0 {ag('BAlt',v('Story'))})")} 0)))))))
(fn `OpenScene`
  (params (Really :type Boolean))
  (if Really
    {s('SLn',ag('BFirst',v('Story')))} {s('SEnd',ag('BFirst',f"(+ {v('Story')} 1)"))}
    {s('CardT',sf(3.2,0.0,f"(or (== {v('Story')} 0) (!= {ag('BChap',v('Story'))} {ag('BChap',f'({M}Max` 0 (- '+v('Story')+' 1))')}))"))}
    {s('Line',named(ag('STxt',v('SLn'))))} {s('QT',0.0)} {s('Mode',12)}
    (if (> {v('CardT')} 0.0) {snd('S_Perk',.7,.6)})))
(fn `TickScene`
  (params (Dt :type Float))
  (if (> {v('CardT')} 0.0)
    {s('CardT','(- (`self.CardT`) Dt)')}
    (if (and (or {v('Ok')} {v('Back')}) (< {v('CardT')} 2.7)) {s('CardT',0.0)})
    (else
      {s('QT','(+ (`self.QT`) Dt)')}
      (if {v('Back')} (`self.CloseScene`)
        (elif {v('Ok')}
          (if (< (* {v('QT')} 45.0) {fl(f'({ST}Len` {v("Line")})')}) {s('QT',99.0)}
            (else
              {s('SLn','(+ (`self.SLn`) 1)')}
              (if (>= {v('SLn')} {v('SEnd')}) (`self.CloseScene`)
                (else {s('Line',named(ag('STxt',v('SLn'))))} {s('QT',0.0)} {snd('S_Hit',.25,1.3)})))))))))
; The opening of a new game plays between the story's own scenes
(fn `OpenExtra`
  (params (Which :type Integer))
  {s('Extra','(+ Which 1)')} {s('SLn',ag('XFirst','Which'))} {s('SEnd',ag('XFirst','(+ Which 1)'))} {s('CardT',0.0)}
  {s('Line',named(ag('STxt',v('SLn'))))} {s('QT',0.0)} {s('Mode',12)})
(fn `CloseExtra`
  {s('Slot',v('Extra'))} {s('Extra',0)} {snd('S_Perk',.4,1.4)}
  (if (== {v('Slot')} 1) (`self.OpenName` -1)
    (elif (== {v('Slot')} 2) {s('Mode',17)} {s('Cursor',1)} {s('Arm',0)})
    (elif (== {v('Slot')} 3)
      {s('Slot',f"(+ {WREN-2} ({M}Clamp` {v('Opening')} 2 4))")} {s('Opening',5)} (`self.StartDuel` {v('Slot')}))
    (elif (>= {v('Slot')} 5) (`self.SaveGame`) (`self.AskWren`))
    (else {s('Opening',0)} {s('Mode',1)} {s('GoalT',9.0)} (`self.HealTeam`) (`self.SaveGame`))))
; Wren finds you in a dojo town after two, five and eight dojo trophies, and once you are champion
(fn `CallWren`
  (locals (Stage :type Integer))
  (if (and (and (and (== {v('Mode')} 1) (== {v('Opening')} 0)) (and (>= {v('Area')} 5) (< {v('Area')} 15))) (and (and (> {v('Story')} 0) (<= {v('AmbI')} 0)) (and (== {v('Pending')} 0) (!= {v('WrenD')} (+ {v('DayN')} 1)))))
    (set `local.Stage` {si(4,si(3,si(2,si(1,0,f"(>= {v('Badges')} 2)"),f"(>= {v('Badges')} 5)"),f"(>= {v('Badges')} 8)"),f"(> {ag('Trophies',12)} 0)")})
    ; Older saves never wrote down which stray Wren took, but the porch battle remembers
    (if (== {v('WrenP')} 0) {s('WrenP',si(3,si(2,1,f"(> {ag('Beat',84)} 0)"),f"(> {ag('Beat',85)} 0)"))})
    {s('WrenW',f"(+ {WREN2-4} (+ (* 3 (`local.Stage`)) {v('WrenP')}))")}
    (if (> (`local.Stage`) 0)
      (if (== {ag('Beat','(- (`self.WrenW`) 1)')} 0)
        {s('WrenD',f"(+ {v('DayN')} 1)")} {s('Moving','false')} {snd('S_Perk',.7,1.6)}
        (if (< {v('WrenT')} (`local.Stage`)) {s('WrenT','(`local.Stage`)')} (`self.OpenExtra` (+ 3 (`local.Stage`)))
          (else (`self.AskWren`)))))))
(fn `AskWren`
  {say('Wren: Three beasts each, and the winner buys breakfast!','Wren: Not ready? I can come back tomorrow. (^E to fight, ^X to leave)')}
  {s('Trap','false')} {s('Pending',v('WrenW'))})
; One screen spells both the player's name (-1) and a creature's nickname (its place in the team)
(fn `OpenName`
  (params (Who :type Integer))
  {s('NameT','Who')} {s('Typed',ss('""',v('PlayerN'),'(== Who -2)'))}
  (if (>= Who 0) {s('Typed',ag('PNick','Who'))})
  {s('Cursor',0)} {s('Mode',16)})
(fn `TickName`
  (bind _len ({ST}Len` {v('Typed')}))
  (if (!= {v('NavX')} 0) {s('Cursor',f"(+ (* 10 {div(v('Cursor'),10)}) {mod('(+ (+ '+mod(v('Cursor'),10)+' '+v('NavX')+') 10)',10)})")})
  (if (!= {v('NavY')} 0) {s('Cursor',mod(f"(+ (+ {v('Cursor')} (* 10 {v('NavY')})) 70)",70))})
  (if {v('MenuKey')} {s('Cursor',69)} {snd('S_Hit',.3,1.3)}
    (elif {v('Ok')}
      (if (== {v('Cursor')} 69) (`self.FinishName`)
        (elif (== {v('Cursor')} 68) (`self.Rub`))
        (elif (< _len 10) {s('Typed',cat(v('Typed'),f'({ST}GetSubstring` "{KEYS}" {v("Cursor")} 1)'))} {snd('S_Hit',.4,1.3)}
          (if (== _len 9) {s('Cursor',69)}))
        (else {snd('S_Empty',.6)})))
    (elif {v('Back')} (`self.Rub`))))
(fn `Rub`
  (bind _ln ({ST}Len` {v('Typed')}))
  (if (> _ln 0) {s('Typed',f"({ST}Left` {v('Typed')} (- _ln 1))")} {snd('S_Hit',.3,.8)} (else {snd('S_Empty',.5)})))
(fn `FinishName`
  {s('Typed',f"({ST}TrimTrailing` ({ST}Trim` {v('Typed')}))")} {snd('S_Perk',.6)}
  (if (== {v('NameT')} -2) {s('Mode',4)} {s('Sub',2)} {s('NoteO',0)} {s('Msg','""')} (if (!= {v('Typed')} "") (`self.FindNote`))
  (elif (< {v('NameT')} 0)
    {s('PlayerN',ss(v('Typed'),'"Kid"',f"(!= {v('Typed')} \"\")"))}
    (`self.SaveGame`)
    (if {v('NewStart')} {s('Mode',7)} {s('Cursor',0)} (else {s('Mode',1)}))
    (else
      {aset('PNick',v('NameT'),ss('""',v('Typed'),f"(== {v('Typed')} {name(ag('PSpecies',v('NameT')))})"))}
      (`self.SaveGame`)
      {s('Mode',si(1,4,f"(> {v('Opening')} 0)"))} {s('Sub',1)} {s('Cursor',v('NameT'))} {s('Picked',-1)} {s('TeamO',0)}))))
(fn `TickPick`
  (if (!= {v('NavX')} 0) {s('Cursor',mod(f"(+ (+ {v('Cursor')} {v('NavX')}) 3)",3))} {s('Arm',0)})
  (if {v('Ok')}
    (if (== {v('Arm')} 0) {s('Arm',1)} {snd('S_Hit',.4,1.2)}
      (else
        {s('Arm',0)} {s('Opening',f"(+ 2 {v('Cursor')})")} {s('WrenP',f"(+ 1 {v('Cursor')})")}
        {s('Slot',sel(v('Cursor'),[_id(n_) for n_ in PICKS]))}
        {add('PSpecies',v('Slot'))} {add('PLevel',5)} {add('PXP',0)} {add('PHP',mhp(v('Slot'),5))} {add('PNick','""')}
        {aset('Dex',v('Slot'),1)} (`self.CountKinds`) (`self.SaveGame`)
        (`self.OpenName` (- {ln('PSpecies')} 1)) {snd('FX_Level',.8)}))
    (elif {v('Back')} {s('Arm',0)})))
(fn `CloseScene`
  (if (> {v('Extra')} 0) (`self.CloseExtra`) (else (`self.NextStory`))))
(fn `NextStory`
  {s('Story','(+ (`self.Story`) 1)')} {s('Mode',1)} {s('GoalT',9.0)}
  (`self.SaveGame`) {snd('S_Perk',.4,1.4)})
(fn `ClearQueue`
  {' '.join(clr(a) for a in ('QText','QH','QR','QFoe','QOwn','QSp','QLv','QFx','QNick'))}
  {s('QI',-1)})
(fn `Push`
  (params (Text :type String) (Effect :type Integer))
  {add('QNick',nn(0))} {add('QText',named('Text'))} {add('QFoe',v('FoeHP'))} {add('QH',v('HHP'))} {add('QR',v('RHP'))} {add('QOwn',ag('PHP',0))} {add('QSp',ag('PSpecies',0))} {add('QLv',ag('PLevel',0))} {add('QFx','Effect')})
(fn `ElSound`
  (params (El :type Integer))
  (switch `int` El {' '.join('(:`%d` %s)'%(k,snd('FX_El'+n,.8)) for k,n in enumerate(EL))}))
(fn `NextEvent`
  {s('QI','(+ (`self.QI`) 1)')}
  {s('QT',0.0)}
  (if (< {v('QI')} {ln('QText')})
    {s('Line',ag('QText',v('QI')))}
    {s('BtlFx',ag('QFx',v('QI')))} {s('FxT',0.0)}
    {s('TgtFoe',fl(ag('QFoe',v('QI'))))} {s('TgtOwn',fl(ag('QOwn',v('QI'))))}
    {s('ShownH',ag('QH',v('QI')))} {s('ShownR',ag('QR',v('QI')))}
    {s('OwnS',ag('QSp',v('QI')))} {s('OwnN',ag('QNick',v('QI')))} {s('OwnL',ag('QLv',v('QI')))}
    (if (>= {v('BtlFx')} 1000)
      (switch `int` {mod(v('BtlFx'),10)}
        (:`1` {snd('FX_Sip',.8)}) (:`2` {snd('FX_Power',.8)}) (:`3` {snd('FX_Guard',.8)}) (:`4` (`self.ElSound` {mod(div(v('BtlFx'),10),10)})) (:`5` (`self.ElSound` {mod(div(v('BtlFx'),10),10)})) (:`6` {snd('FX_Slash',.6,1.2)})
        (:Default (`self.ElSound` {mod(div(v('BtlFx'),10),10)}))))
    (switch `int` {v('BtlFx')}
      (:`1` {snd('FX_Smack',.7)})
      (:`2` {snd('FX_Hurt',.7)})
      (:`3` (if (and (== {v('Duel')} 0) (== {v('HAct')} 0))
        (switch `int` {sel(v('Weapon'),[0,0,0,0,0,5, 2,5,2,1,1,0, 2,5,2,2,5,2, 2,5,5,3,3,5, 0,1,0,0,1,0, 4,4,4,5,4,4, 0,0,5,1,4,4, 3,5,3,1,3,1, 0,1,0,4,0, 3,0,5,1,2])}
          {' '.join('(:`%d` %s)'%(k,snd(n,.8)) for k,n in enumerate(('FX_Ribbon','FX_Quake','FX_Net','FX_Bubble','FX_Vine','FX_Notes')))})
        (else {snd('FX_Fire',.7)})))
      (:`4` {snd('FX_Catch',.8)} {s('FoeGone','true')})
      (:`5` {snd('FX_Down',.7)} {s('FoeGone','true')})
      (:`6` {snd('FX_Down',.7,.85)} {s('OwnGone','true')})
      (:`7` {snd('FX_Level',.7)})
      (:`8` {s('ShownFoe',v('TgtFoe'))})
      (:`9` {snd('FX_Scratch',.6,1.2)} {s('OwnGone','false')} {s('ShownOwn',v('TgtOwn'))})
      (:`10` {snd('FX_Nope',.6)})
      (:`11` {snd('FX_Slash',.8)})
      (:`12` (if (>= {ag('WHeavy',v('Weapon'))} 1) {snd('FX_Boom',.8)} (elif (== {ag('WGun',v('Weapon'))} 2) {snd('FX_Bow',.9)}) (else {snd('FX_Gun',.8)})))
      (:`13` {snd('FX_Magic',.45)} (`self.ElSound` {v('CastEl')}))
      (:`14` {snd('FX_Smack',.7,.9)})
      (:`15` {snd('FX_Hurt',.7)} (if (== {ag('WGun',ag('RGear',RI))} 1) {snd('FX_Gun',.6,1.1)} (elif (== {ag('WGun',ag('RGear',RI))} 2) {snd('FX_Bow',.8,1.1)}) (else {snd('FX_Slash',.6)})))
      (:`16` {snd('FX_Heal',.8)})
      (:`17` {snd('S_Throw',.6,1.1)} {s('FoeS',ag('RTeam',f"(+ (* 3 {RI}) {v('FoeI')})"))} {s('FoeL',ag('RLv',RI))} {s('FoeMax',mhp(v('FoeS'),v('FoeL')))} {s('FoeGone','false')} {s('ShownFoe',v('TgtFoe'))} {s('ShownI',v('FoeI'))})
      (:`18` {snd('FX_Win',.8)}))))
(fn `TickTalk`
  (params (Dt :type Float))
  {s('QT','(+ (`self.QT`) Dt)')}
  (if {v('Ok')}
    (if (< (* {v('QT')} 45.0) {fl(f'({ST}Len` {v("Line")})')})
      {s('QT',99.0)}
      (elif (>= (+ {v('QI')} 1) {ln('QText')}) {s('Mode',1)} {s('TalkTo',0)} {s('Trap','false')}
        {s('Slot',v('Pending'))} {s('Pending',0)}
        (if (and (>= {v('Slot')} 1) (<= {v('Slot')} {NB})) (`self.StartDuel` {v('Slot')})
          (elif (== {v('Slot')} 201) (`self.Go` {room(13)}))
          (elif (== {v('Slot')} 202) (`self.Go` {room(14)}))
          (elif (>= {v('Slot')} 500) (`self.StartCards` (- {v('Slot')} 500)))
          (elif (>= {v('Slot')} 400) (`self.OpenTrial` (- {v('Slot')} 400)))
          (elif (>= {v('Slot')} 300) (`self.StartBattle` (- {v('Slot')} 76) 60 9))))
      (else {snd('S_Hit',.3,1.3)} (`self.NextEvent`)))
    (elif (and (and {v('Back')} (not {v('Trap')})) (or (>= {v('Pending')} 300) (and (>= {v('Pending')} 1) (<= {v('Pending')} {NB})))) {s('Pending',0)} {s('Mode',1)} {s('TalkTo',0)})))
; ------------------------------------------------------------ battles
(fn `StartBattle`
  (params (Species :type Integer) (Level :type Integer) (Place :type Integer))
  {s('FoeS','Species')} {s('FoeL','Level')} {s('Arena','Place')}
  {s('FoeMax',mhp(v('FoeS'),v('FoeL')))}
  {s('FoeHP',v('FoeMax'))} {s('ShownFoe',fl(v('FoeMax')))} {s('TgtFoe',fl(v('FoeMax')))}
  {s('FoeGone','false')} {s('OwnGone','true')} {s('Won','false')} {s('Aimed',0.0)}
  ; Lead with the first creature that can still stand
  {s('Lead',-1)}
  (for _i (range {ln('PHP')}) (if (and (< {v('Lead')} 0) (> {ag('PHP','_i')} 0)) {s('Lead','_i')}))
  (if (> {v('Lead')} 0) {swap(v('Lead'))})
  (`self.ClearQueue`)
  {s('HHP',HMAX())} {s('ShownH',HMAX())} {s('ShownR',v('RHP'))} {s('HAct',-1)} {s('Chosen',-1)} {s('Msg','""')}
  {s('BuffO',0)} {s('BuffF',0)} {s('GuardO','false')} {s('GuardF','false')} {s('StunO','false')} {s('StunF','false')}
  (if (> {v('Duel')} 0) {push(cat(ag('RName',RI),'" calls out "',name(v('FoeS')),'"!"'),8)} (else
  {push(cat(ss('"The guardian "',ss('"The ancient "','"A wild "',f"(and (>= {v('FoeS')} 224) (< {v('FoeS')} 244))"),f"(== {v('FoeS')} 4)"),name(v('FoeS')),'" appears!"'),8)}))
  {push(cat('"Holo cast on! Let\'s go, "',nn(0),'"!"'),9)}
  {s('NextPhase',1)} {s('Phase',0)} {s('Mode',5)} {s('FadeT',0.0)}
  {snd('S_Perk',.5,1.5)}
  (`self.PlayMusic` 2))
(fn `TickFade`
  (params (Dt :type Float))
  {s('FadeT','(+ (`self.FadeT`) (* Dt 1.1))')}
  (if (>= {v('FadeT')} 1.0)
    {s('Mode',2)}
    (`self.NextEvent`)))
(fn `TickBattle`
  (params (Dt :type Float))
  (switch `int` {v('Phase')}
    (:`0`
      {s('QT','(+ (`self.QT`) Dt)')}
      (if (or (> {v('QT')} (+ {sf(1.5,1.0,f"(== {v('BtlFx')} 3)")} (/ {fl(f'({ST}Len` {v("Line")})')} 45.0))) (and {v('Ok')} (> {v('QT')} {sf(1.1,.35,f"(== {v('BtlFx')} 3)")})))
        (if (< (+ {v('QI')} 1) {ln('QText')})
          (`self.NextEvent`)
          (else (`self.EndPhase`)))))
    (:`1`
      (if {v('RideKey')} {s('MvOff',f"(- 1 {v('MvOff')})")} {s('Ok','false')} {snd('S_Hit',.4,1.5)})
      (if {v('MenuKey')} {s('Note',v('FoeS'))} {s('NoteO',1)} {s('Phase',9)} {snd('S_Hit',.4,1.3)})
      (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0)) {s('Msg','""')})
      {s('Cursor',f"(+ (* 3 {div(v('Cursor'),3)}) {mod('(+ (+ '+mod(v('Cursor'),3)+' '+v('NavX')+') 3)',3)})")}
      (if (!= {v('NavY')} 0) {s('Cursor',mod(f"(+ {v('Cursor')} 3)",6))})
      (if {v('Ok')}
        {snd('S_Hit',.4,1.2)} {s('Msg','""')} {s('HAct',-1)} {s('Chosen',-1)}
        (switch `int` {v('Cursor')}
          (:`0` {s('Phase',2)} {s('Cursor',lastmv())})
          (:`1` {s('Phase',6)} {s('Cursor',0)})
          (:`2` (if (not {HUM}) {s('Msg','"Magic is only for dojos, the pagoda and boss fights."')} {snd('S_Empty',.6)} (elif (<= {v('HHP')} 0) {s('Msg','"You are too winded to cast!"')} {snd('S_Empty',.6)} (else {s('Phase',5)} {s('Cursor',1)}))))
          (:`3` {s('Phase',7)} {s('Arm',0)} {s('Cursor',si(2,0,f"(> {v('Duel')} 0)"))})
          (:`4` {s('Phase',4)} {s('Cursor',0)})
          (:`5` (`self.Turn` 3 0)))))
    (:`2`
      {s('Cursor',f"(+ (* 3 {div(v('Cursor'),3)}) {mod('(+ (+ '+mod(v('Cursor'),3)+' '+v('NavX')+') 3)',3)})")}
      (if (!= {v('NavY')} 0) {s('Cursor',mod(f"(+ (+ {v('Cursor')} (* 3 {v('NavY')})) 9)",9))})
      (if (and {v('Ok')} (>= {v('Cursor')} {nk(ag('PLevel',0))})) {snd('S_Empty',.6)} {s('Ok','false')})
      (if {v('RideKey')} {s('MvOff',f"(- 1 {v('MvOff')})")} {s('Ok','false')} {snd('S_Hit',.4,1.5)})
      (if {v('Ok')} {s('Chosen',v('Cursor'))} {aset('MvMem',ag('PSpecies',0),v('Cursor'))}
        ; Side by side: in a duel the hunter acts in the same turn
        (if (and {HUM} (and (> {v('HHP')} 0) (< {v('HAct')} 0))) {s('Phase',5)} {s('Cursor',0)} {snd('S_Hit',.4,1.2)}
          (else (`self.Turn` 0 {v('Chosen')})))
        (elif {v('Back')} {s('Phase',1)} {s('Cursor',0)})))
    (:`3`
      {s('AimT',f"(+ (`self.AimT`) (* Dt {sf(1.35,1.0,f'(and (== {v("Duel")} 0) (== {v("HAct")} 0))')}))")} {s('Aimed','(+ (`self.Aimed`) Dt)')}
      {s('AimX',f"(* 66.0 {sin('(* 2.5 (`self.AimT`))')})")} {s('AimY',f"(* 30.0 {sin('(* 3.7 (`self.AimT`))')})")}
      (if (and {v('Ok')} (> {v('Aimed')} 0.2)) (`self.Turn` 1 0)
        (elif {v('Back')} {s('Cursor',si(1,0,f"(== {v('HAct')} 0)"))} {s('Phase',7)})))
    (:`4`
      {wrap('Cursor',ln('PHP'))}
      (if (and (!= {v('NavX')} 0) (and (>= (+ {v('Cursor')} (* 5 {v('NavX')})) 0) (< (+ {v('Cursor')} (* 5 {v('NavX')})) {ln('PHP')}))) {s('Cursor',f"(+ {v('Cursor')} (* 5 {v('NavX')}))")})
      (if {v('Ok')}
        (if (and (> {v('Cursor')} 0) (> {ag('PHP',v('Cursor'))} 0))
          (`self.Turn` 2 {v('Cursor')})
          (else {snd('S_Empty',.6)}))
        (elif (and {v('Back')} (> {ag('PHP',0)} 0)) {s('Phase',1)} {s('Cursor',4)})))
    (:`5`
      (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0)) {s('Msg','""')})
      {wrap('Cursor',7)}
      (if (and (!= {v('NavX')} 0) (and (>= (+ {v('Cursor')} (* 3 {v('NavX')})) 0) (< (+ {v('Cursor')} (* 3 {v('NavX')})) 7))) {s('Cursor',f"(+ {v('Cursor')} (* 3 {v('NavX')}))")})
      (if {v('Ok')}
        {s('Slot',f"({M}Max` 0 (- {v('Cursor')} 1))")}
        (if (and (> {v('Cursor')} 0) (<= {ag('Spells',v('Slot'))} 0)) {s('Msg','"You have not learned that spell yet."')} {snd('S_Empty',.6)}
          (elif (and (> {v('Cursor')} 0) (< {v('HMP')} {ag('SpCost',v('Slot'))})) {s('Msg','"Not enough magic."')} {snd('S_Empty',.6)})
          (else {s('Msg','""')} {s('HAct',v('Cursor'))}
            (if (== {v('Duel')} 0) (`self.Turn` 4 0)
              (elif (>= {v('Chosen')} 0) (`self.Turn` 0 {v('Chosen')}))
              (else {s('Phase',2)} {s('Cursor',lastmv())}))))
        (elif {v('Back')} {s('Phase',1)} {s('Cursor',0)} {s('Msg','""')})))
    ; Items: heals take the turn, switching weapons does not
    (:`6`
      (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0)) {s('Msg','""')})
      (if (!= {v('NavX')} 0) {s('Cursor',f"(- (+ {v('Cursor')} 1) (* 2 {mod(v('Cursor'),2)}))")})
      (if (!= {v('NavY')} 0) {s('Cursor',mod(f"(+ {v('Cursor')} 2)",4))})
      (if {v('Ok')}
        {s('Slot',-1)}
        (if (== {v('Cursor')} 3)
          (if (and (> {v('Duel')} 0) (not {HUM})) {s('Msg','"No weapons in this fight."')} {snd('S_Empty',.6)}
            (else
              {clr('OwnList')} {s('Cursor',0)}
              (for _w (range 58) (if (> {ag('OwnW','_w')} 0) (if (== _w {v('Weapon')}) {s('Cursor',ln('OwnList'))}) {add('OwnList','_w')}))
              {s('Msg','""')} {s('Phase',8)} {snd('S_Hit',.4,1.2)}))
          (elif (<= {ag('Bag',v('Cursor'))} 0) {s('Msg','"None left. Dot sells more."')} {snd('S_Empty',.6)})
          (elif (== {v('Cursor')} 2)
            (for _i (range {ln('PHP')}) (if (and (< {v('Slot')} 0) (<= {ag('PHP','_i')} 0)) {s('Slot','_i')}))
            (if (< {v('Slot')} 0) {s('Msg','"Everyone is awake already."')} {snd('S_Empty',.6)}
              (else {aset('Bag',2,f"(- {ag('Bag',2)} 1)")} (`self.Turn` 5 2))))
          (elif (and (>= {ag('PHP',0)} {mhp(ag('PSpecies',0),ag('PLevel',0))}) (or (not {HUM}) (>= {v('HHP')} {HMAX()}))) {s('Msg','"Already at full health."')} {snd('S_Empty',.6)})
          (else {aset('Bag',v('Cursor'),f"(- {ag('Bag',v('Cursor'))} 1)")} (`self.Turn` 5 {v('Cursor')})))
        (elif {v('Back')} {s('Phase',1)} {s('Cursor',1)} {s('Msg','""')})))
    ; Spark drop-down: catch with a spark or with the weapon in hand
    (:`7`
      (if (!= {v('NavY')} 0) {wrap('Cursor',3)} {s('Msg','""')} {s('Arm',0)})
      (if {v('Ok')}
        (if (< {v('Cursor')} 2)
          (if (> {v('Duel')} 0) {s('Msg','"That friend already has a hunter!"')} {snd('S_Empty',.6)}
            (else {s('HAct',si(-1,0,f"(== {v('Cursor')} 0)"))} {s('Phase',3)} {s('AimT',f'({M}RandomFloatInRange` 0.0 6.0)')} {s('Aimed',0.0)} {snd('S_Hit',.4,1.2)}))
          (elif (<= {v('Charm')} 0) {s('Msg','"You need a Combo Charm from the magic shop in Lanternport."')} {snd('S_Empty',.6)})
          (else
            (`self.FindPair` 1)
            (if (< {v('PairF')} 0)
              {s('Msg',cat('"Needs two grown, awake Lv 20 partners: "',name(ag('CmbA',v('HintN'))),'" and "',name(ag('CmbB',v('HintN'))),'" kin."'))}
              {s('HintN',mod("(+ (`self.HintN`) 1)",7))} {s('Arm',0)} {snd('S_Empty',.5)}
              (elif (!= {v('Arm')} 3) {s('Arm',3)} {snd('S_Perk',.5,1.2)}
                {s('Msg',cat(nn(v('PairA')),'" + "',nn(v('PairB')),'" = "',name('(+ 244 (`self.PairF`))'),'" forever. ^E to do it!"'))})
              (else {s('Arm',0)} (`self.Turn` 6 0)))))
        (elif {v('Back')} {s('Phase',1)} {s('Cursor',3)} {s('Msg','""')} {s('Arm',0)})))
    (:`8`
      {wrap('Cursor',ln('OwnList'))}
      (if (and (!= {v('NavX')} 0) (and (>= (+ {v('Cursor')} (* 3 {v('NavX')})) 0) (< (+ {v('Cursor')} (* 3 {v('NavX')})) {ln('OwnList')}))) {s('Cursor',f"(+ {v('Cursor')} (* 3 {v('NavX')}))")})
      (if {v('Ok')}
        {s('Weapon',ag('OwnList',v('Cursor')))} {s('Msg',cat('"You ready the "',ag('WName',v('Weapon')),'"."'))} {snd('S_Perk',.4,1.4)}
        {s('Cursor',si(3,0,f"(== {v('Duel')} 0)"))} {s('Phase',1)}
        (elif {v('Back')} {s('Phase',6)} {s('Cursor',3)})))
    (:`9` (`self.TickCard` 2))))
(fn `EndPhase`
  (switch `int` {v('NextPhase')}
    (:`1` {s('Phase',1)} {s('Cursor',0)})
    (:`2` {s('Phase',1)})
    (:`3` {s('Phase',1)})
    (:`4` {s('Phase',4)} {s('Cursor',0)})
    (:`5`
      {s('Duel',0)} {s('HMP',f"({M}Min` {v('MMax')} (+ {v('HMP')} {si(6,2,'(and '+relic(9)+' (or '+v('Won')+' (<= '+v('FoeHP')+' 0)))')}))")}
      (if (and {relic(7)} (or {v('Won')} (<= {v('FoeHP')} 0))) (for _i (range {ln('PHP')}) (if (> {ag('PHP','_i')} 0) {aset('PHP','_i',f"({M}Min` {mhp(ag('PSpecies','_i'),ag('PLevel','_i'))} (+ {ag('PHP','_i')} (+ 1 {div(mhp(ag('PSpecies','_i'),ag('PLevel','_i')),6)})))")})))
      {s('Mode',si(6,1,f"(and {v('Won')} (== {v('FoeS')} 4))"))} {s('Grace',5)}
      (`self.PlayMusic` {si(0,1,f"(== {v('Mode')} 6)")})
      (`self.SaveGame`) (`self.ShowGrowth` {v('Mode')}))
    (:`6`
      {s('Slot',v('Duel'))} {s('Duel',0)} {clr('GOld')} {clr('GNew')} {clr('GMix')}
      (`self.HealTeam`)
      (if (and (>= {v('Slot')} 59) (<= {v('Slot')} 63))
        (`self.Go` 3 20 19 0)
        (`self.PlayMusic` 1)
        (`self.SaveGame`)
        {say('You wake up in a hospital bed at Heal House. Everything hurts, but you are alive.','The nurses patched up your whole team too. Take a breath. Then go back and finish it.')}
        (else
    (`self.SetArea` 0) {s('PX',35)} {s('PY',42)} {s('FX',35)} {s('FY',42)} {s('AX',35)} {s('AY',41)} {s('BX',35)} {s('BY',41)} {s('Dir',2)} {s('Grace',5)} {s('Region',0)}
      (`self.PlayMusic` 1)
      (`self.SaveGame`)
      {say('You hurried back to Springhollow, and the spring restored your team.')})))))
(fn `Turn`
  (params (Kind :type Integer) (Arg :type Integer))
  (`self.ClearQueue`)
  {s('NextPhase',1)} {s('Phase',0)} {s('Forced',f"(<= {ag('PHP',0)} 0)")}
  (switch `int` Kind
    (:`0`
      (if (> (+ {ag('Spd',v('FoeS'))} {div(v('FoeL'),4)}) (+ {ag('Spd',ag('PSpecies',0))} {div(ag('PLevel',0),4)}))
        (`self.FoeTurn`)
        (if (> {ag('PHP',0)} 0) (`self.Attack` false Arg))
        (`self.HunterAct`)
        (else
          (`self.Attack` false Arg)
          (`self.HunterAct`)
          (if (> {v('FoeHP')} 0) (`self.FoeTurn`)))))
    (:`1` (`self.Spark`))
    (:`2`
      {swap('Arg')} {s('BuffO',0)} {s('GuardO','false')} {s('StunO','false')}
      {push(cat('"Your turn, "',nn(0),'"!"'),9)}
      (if (not {v('Forced')}) (`self.FoeTurn`)))
    (:`3`
      {s('Roll',f'({M}RandomFloat`)')}
      (if (or (> {v('Duel')} 0) (< {v('Roll')} 0.8))
        {push(ss(ss('"You bow and step out of the ring."',ss('"You slip away before they can stop you."',ss('"You get out alive. This is not over."','"You call it a day and step back."',f"(and (>= {v('Duel')} 59) (<= {v('Duel')} 63))"),f"(and (>= {v('Duel')} 45) (<= {v('Duel')} 58))"),f"(<= {v('Duel')} 13)"),'"You got away safely."',f"(> {v('Duel')} 0)"))} {s('NextPhase',5)}
        (else {push('"No way out this time!"')} (`self.FoeTurn`))))
    (:`4` (`self.HunterAct`) (if (> {v('FoeHP')} 0) (`self.FoeTurn`)))
    (:`5`
      (if (== Arg 2)
        {aset('PHP',v('Slot'),div(mhp(ag('PSpecies',v('Slot')),ag('PLevel',v('Slot'))),2))}
        {push(cat('"You pour a Wake-up Tea. "',nn(v('Slot')),'" is back on its feet!"'),16)}
        (else
          {aset('PHP',0,f"({M}Min` {mhp(ag('PSpecies',0),ag('PLevel',0))} (+ {ag('PHP',0)} {div(mhp(ag('PSpecies',0),ag('PLevel',0)),si(2,1,'(== Arg 0)'))}))")}
          (if (and {HUM} (> {v('HHP')} 0)) {s('HHP',f"({M}Min` {HMAX()} (+ {v('HHP')} {div(HMAX(),si(2,1,'(== Arg 0)'))}))")})
          {push(cat(ss('"You share a Corner Wrap. "','"You share a Block Plate. "','(== Arg 0)'),nn(0),'" feels better!"'),16)}))
      (`self.FoeTurn`))
    ; Two partners become one, right in the ring, and the new one steps up
    (:`6`
      {s('Slot',f"({M}Max` {ag('PLevel',v('PairA'))} {ag('PLevel',v('PairB'))})")}
      (`self.Grew` {ag('PSpecies',v('PairA'))} (+ 244 (`self.PairF`)) {ag('PSpecies',v('PairB'))})
      {aset('PSpecies',v('PairA'),'(+ 244 (`self.PairF`))')} {aset('PLevel',v('PairA'),v('Slot'))} {aset('PXP',v('PairA'),0)} {aset('PNick',v('PairA'),'""')} {aset('PHP',v('PairA'),mhp('(+ 244 (`self.PairF`))',v('Slot')))}
      {' '.join(f"({AR}Array_Remove` {v(a)} {v('PairB')})" for a in TEAM)}
      (if (< {v('PairB')} {v('PairA')}) {s('PairA','(- (`self.PairA`) 1)')})
      (if (> {v('PairA')} 0) {swap(v('PairA'))})
      {s('BuffO',0)} {s('GuardO','false')} {s('StunO','false')}
      {push(cat('"The combo charm glows, and "',nn(0),'" steps up!"'),9)}
      (`self.FoeTurn`)))
  (if (== {v('NextPhase')} 1) (`self.CheckEnd`))
  (`self.NextEvent`)
  (if (== Kind 6) (`self.ShowGrowth` 2)))
(fn `FoeTurn`
  (if (== {v('NextPhase')} 1)
  {s('Roll',f'({M}RandomFloat`)')}
  {s('FMove',f"({M}RandomIntegerInRange` 0 (- {nk(v('FoeL'))} 1))")}
  (`self.Attack` true {v('FMove')})
  (`self.RivalAct`)))
; The rival hunter fights beside their creature
(fn `RivalAct`
  (locals (Dmg :type Integer))
  (if (== {v('NextPhase')} 1)
  (if (and {HUM} (> {v('RHP')} 0))
    {s('Roll',f'({M}RandomFloat`)')}
    (set `local.Dmg` ({M}Max` 1 {tr(f"(* (* 0.42 (+ 4.0 {fl(ag('RLv',RI))})) ({M}RandomFloatInRange` 0.8 1.2))")}))
    (if (and (> {v('HHP')} 0) (or (< {v('Roll')} 0.5) (<= {ag('PHP',0)} 0)))
      {s('HHP',f"({M}Max` 0 (- {v('HHP')} {si(f'({M}Max` 1 '+div('(* 7 (`local.Dmg`))',10)+')','(`local.Dmg`)',relic(2))}))")}
      {push(cat(ag('RName',RI),'" comes at you with the "',ag('WName',ag('RGear',RI)),'"!"'),15)}
      (if (<= {v('HHP')} 0) {push('"You are knocked out! The battle is over..."',6)} {s('NextPhase',6)})
      (elif (> {ag('PHP',0)} 0)
        {aset('PHP',0,f"({M}Max` 0 (- {ag('PHP',0)} (`local.Dmg`)))")}
        {push(cat(ag('RName',RI),'" strikes "',nn(0),'" with the "',ag('WName',ag('RGear',RI)),'"!"'),2)})))))
; Your own move.  HAct: -1 none, 0 weapon, 1-6 spells
(fn `HunterAct`
  (if (== {v('NextPhase')} 1)
  (if (and (and (>= {v('HAct')} 0) (> {v('HHP')} 0)) (or (== {v('HAct')} 6) (or (> {v('FoeHP')} 0) (and (> {v('Duel')} 0) (> {v('RHP')} 0)))))
    (if (== {v('HAct')} 0)
      {s('AtRival',f"(and (> {v('Duel')} 0) (> {v('RHP')} 0))")}
      {push(cat(ss('"You fire the "','"You swing the "',f"(> {ag('WGun',v('Weapon'))} 0)"),ag('WName',v('Weapon')),'"!"'),si(12,11,f"(> {ag('WGun',v('Weapon'))} 0)"))}
      {s('Roll',f'({M}RandomFloat`)')}
      (if (> (* 100.0 {v('Roll')}) {fl(ag('WAcc',v('Weapon')))}) {push('"It misses!"')}
        (else (`self.HunterHit` {ag('WPow',v('Weapon'))} {ag('WEl',v('Weapon'))})))
      (elif (== {v('HAct')} 6)
        {s('HMP',f"(- {v('HMP')} {ag('SpCost',5)})")}
        {s('HHP',f"({M}Min` {HMAX()} (+ {v('HHP')} {div(HMAX(),2)}))")}
        (if (> {ag('PHP',0)} 0) {aset('PHP',0,f"({M}Min` {mhp(ag('PSpecies',0),ag('PLevel',0))} (+ {ag('PHP',0)} {div(mhp(ag('PSpecies',0),ag('PLevel',0)),2)}))")})
        {push('"You cast Mending Light. Warmth flows through you both!"',16)})
      (else
        {s('CastEl',f"(- {v('HAct')} 1)")}
        {s('HMP',f"(- {v('HMP')} {ag('SpCost',v('CastEl'))})")}
        {s('AtRival',f"(<= {v('FoeHP')} 0)")}
        {push(cat('"You cast "',ag('SpName',v('CastEl')),'"!"'),13)}
        (`self.HunterHit` {si(div('(* 6 '+ag('SpPow',v('CastEl'))+')',5),ag('SpPow',v('CastEl')),relic(1))} {v('CastEl')}))))))
(fn `Rally`
  (locals (Up :type Boolean))
  (for _i (range {ln('PHP')}) (if (> {ag('PHP','_i')} 0) (set `local.Up` true)))
  (if (not (`local.Up`)) {aset('PHP',0,1)} {push(cat(nn(0),'" gets back up for you!"'),16)}))
(fn `HunterHit`
  (params (Pow :type Integer) (El :type Integer))
  (locals (Dmg :type Integer) (Mult :type Float))
  (bind _gap {ag('Chart',f"(+ (* 10 ({M}Min` El 9)) {ag('Elem',v('FoeS'))})")})
  (set `local.Mult` {sf(1.0,sf(1.6,sf(0.65,1.0,'(== _gap 2)'),'(== _gap 1)'),f"(or {v('AtRival')} (== El 10))")})
  (set `local.Dmg` ({M}Max` 1 {tr(f"(* (* (* 0.1 {fl('Pow')}) (+ 4.0 {fl(ag('PLevel',0))})) (* (`local.Mult`) ({M}RandomFloatInRange` 0.88 1.12)))")}))
  (if {v('AtRival')}
    {s('RHP',f"({M}Max` 0 (- {v('RHP')} (`local.Dmg`)))")}
    {push(cat(ag('RName',RI),'" staggers back!"'),14)}
    (if (<= {v('RHP')} 0) {push(cat(ag('RName',RI),ss('" is struck down! The battle is over!"','" is knocked out! The battle is over!"',f"(and (>= {v('Duel')} 59) (<= {v('Duel')} 63))")),5)} {s('Won','true')} (`self.Rally`) (`self.GiveXP`) (`self.WinDuel`) {s('NextPhase',5)})
    (else
      {s('FoeHP',f"({M}Max` 0 (- {v('FoeHP')} (`local.Dmg`)))")}
      {push(ss('"It hits hard!"',ss('"It barely tickles..."','"A solid hit."','(< (`local.Mult`) 0.9)'),'(> (`local.Mult`) 1.3)'),1)})))
(fn `WinDuel`
  (locals (Pay :type Integer) (Sp :type Integer) (First :type Boolean))
  (set `local.First` (== {ag('Beat',RI)} 0))
  (set `local.Pay` {div(ag('RPay',RI),si(1,3,'(`local.First`)'))})
  (if {relic(4)} (set `local.Pay` {div('(* 5 (`local.Pay`))',4)}))
  {s('Coins',f"(+ {v('Coins')} (`local.Pay`))")}
  (if (and (>= {v('Duel')} 59) (<= {v('Duel')} 63)) (if (> {v('RHP')} 0) {push(cat(ag('RName',RI),'" fights on alone, but there is nothing left to fight with..."'))} {s('RHP',0)}) {push(cat(ag('RName',RI),'" falls, and will not get up again."'),14)})
  {push(cat(ss(ag('RName',RI),'""',f"(or (< {v('Duel')} 59) (> {v('Duel')} 63))"),ss(ss('" bows. You win "',ss('" laughs and shakes your hand. You win "','" backs off. You win "',f"(>= {v('Duel')} {WREN})"),f"(<= {v('Duel')} 44)"),'"In the silence, you find "',f"(or (< {v('Duel')} 59) (> {v('Duel')} 63))"),st('(`local.Pay`)'),'" Deth Dollars!"'),18)}
  (if (`local.First`)
    {aset('Beat',RI,1)}
    (if (>= {v('Duel')} {WREN2}) {s('Treats',f"({M}Min` 20 (+ {v('Treats')} 5))")}
      {push(sel(f"({M}Clamp` {div(f"(- {v('Duel')} {WREN2})",3)} 0 3)",["Wren: Beaten fair and square. That goes on page two. Page one is still the navy suits.","Wren: You did not go easy on me. Thank you. I am going to go and print something loud.","Wren: So close! My beasts are smiling. Look at them. That is the best picture I never took.","Wren: Front page: A FRIEND WON. That is the whole story. Come on, I owe you breakfast."],'String'),7)}
      {push('"Wren hands you five Beast treats, only slightly crushed."',7)})
    (if (or (<= {v('Duel')} 13) (== {v('Duel')} 44))
      {aset('Trophies',si(14,RI,f"(== {v('Duel')} 44)"),1)} (`self.Refresh`)
      {push(cat('"You earned a trophy! It goes on the shelf in your home. That makes "',st(v('Won7')),'" of 15."'),4)} {s('FoeGone','true')})
    (set `local.Sp` {sel(f"({M}Min` 4 {v('Duel')})",[-1,2,4,1,-1])})
    (if (>= (`local.Sp`) 0) {aset('Spells','(`local.Sp`)',1)} {push(cat('"You learned the spell "',ag('SpName','(`local.Sp`)'),'"!"'),7)})
    (if (== {v('Duel')} 13) {push('"The pagoda bells ring out. You are the champion! In the northwest of Lotus Heights, a wooden cave door creaks open..."',7)})
    (if (== {v('Duel')} 44) {push('"Pops: You beat me fair and square, kid. I have never been prouder. Now come here and hug your old man."',7)})
    (if (== {v('Duel')} 60) {s('Treats','(+ (`self.Treats`) 10)')} {push('"You take the gold key, and ten Beast treats that Goldspire never paid for."',7)})
    (if (== {v('Duel')} 62) {push('"You take the green key. It fits something in Goldspire Tower. Why would the Bureau have that?"',7)})
    (if (== {v('Duel')} 63) {aset('OwnW',22,1)} {push('"Every lock in both buildings clicks open at once. The beasts are free, and they are running home!"',7)} {push('"Goldspire and the Bureau are finished. In the vault, you find the Neon Ray. Equip it from Gear in your holo cast."',7)})))
(fn `Attack`
  (params (ByFoe :type Boolean) (Move :type Integer))
  (locals (AS :type Integer) (AL :type Integer) (DS :type Integer) (Dmg :type Integer) (Mult :type Float) (Sk :type Integer) (Ef :type Integer))
  (if (== {v('NextPhase')} 1)
  (set `local.AS` {si(v('FoeS'),ag('PSpecies',0),'ByFoe')})
  (set `local.AL` {si(v('FoeL'),ag('PLevel',0),'ByFoe')})
  (set `local.DS` {si(ag('PSpecies',0),v('FoeS'),'ByFoe')})
  (set `local.Sk` {mi('(`local.AS`)','Move')})
  (set `local.Ef` {ag('MoveD','(`local.Sk`)')})
  (if (or (and ByFoe {v('StunF')}) (and (not ByFoe) {v('StunO')}))
    {push(cat(name('(`local.AS`)'),'" is stunned and cannot move!"'),10)}
    (if ByFoe {s('StunF','false')} (else {s('StunO','false')}))
    (else
  {push(cat(ss('"Wild "','""',f"(and ByFoe (== {v('Duel')} 0))"),name('(`local.AS`)'),'" uses "',ag('MoveN','(`local.Sk`)'),'"!"'),f"(+ (+ {si(2000,1000,'ByFoe')} (* 10 {ag('Elem','(`local.AS`)')})) {si(si(6,5,'(== Move 0)'),'(`local.Ef`)',f'''(and (== (`local.Ef`) 0) (or (== Move 0) (>= {ag('MoveP','(`local.Sk`)')} 17)))''')})")}
  {s('Roll',f'({M}RandomFloat`)')}
  (if (> (* 100.0 {v('Roll')}) {fl(ag('MoveA','(`local.Sk`)'))})
    {push('"It misses!"')}
    (elif (== (`local.Ef`) 2)
      (if ByFoe {s('BuffF',f"({M}Min` 3 (+ {v('BuffF')} 1))")} (else {s('BuffO',f"({M}Min` 3 (+ {v('BuffO')} 1))")}))
      {push(cat(name('(`local.AS`)'),'" powers up! Its attacks hit harder."'),7)})
    (elif (== (`local.Ef`) 3)
      (if ByFoe {s('GuardF','true')} (else {s('GuardO','true')}))
      {push(cat(name('(`local.AS`)'),'" braces for the next hit."'),7)})
    (else
      ; Every element beats two others and is weak to two
      (bind _gap {ag('Chart',f"(+ (* 10 {ag('Elem','(`local.AS`)')}) {ag('Elem','(`local.DS`)')})")})
      (set `local.Mult` {sf(1.0,sf(1.6,sf(0.65,1.0,'(== _gap 2)'),'(== _gap 1)'),'(== Move 0)')})
      (bind _boost {sf('(+ 1.0 (* 0.25 '+fl(v('BuffF'))+'))','(+ 1.0 (* 0.25 '+fl(v('BuffO'))+'))','ByFoe')})
      (bind _guard {sf(.5,1.0,f"(or (and ByFoe {v('GuardO')}) (and (not ByFoe) {v('GuardF')}))")})
      (set `local.Dmg` ({M}Max` 1 {tr(f"(* (* _boost _guard) (* (* (* (* 0.001 (* {fl(ag('MoveP','(`local.Sk`)'))} {fl(ag('Atk','(`local.AS`)'))})) (+ 4.0 {fl('(`local.AL`)')})) (* (`local.Mult`) {sf(.66,1.0,'ByFoe')})) ({M}RandomFloatInRange` 0.88 1.12)))")}))
      (if ByFoe
        {aset('PHP',0,f"({M}Max` 0 (- {ag('PHP',0)} (`local.Dmg`)))")} {s('GuardO','false')}
        (else {s('FoeHP',f"({M}Max` 0 (- {v('FoeHP')} (`local.Dmg`)))")} {s('GuardF','false')}))
      {push(ss('"It hits hard!"',ss('"It barely tickles..."','"A solid hit."','(< (`local.Mult`) 0.9)'),'(> (`local.Mult`) 1.3)'),si(2,1,'ByFoe'))}
      (if (== (`local.Ef`) 1)
        (if ByFoe
          {s('FoeHP',f"({M}Min` {v('FoeMax')} (+ {v('FoeHP')} {div('(`local.Dmg`)',2)}))")}
          (else {aset('PHP',0,f"({M}Min` {mhp(ag('PSpecies',0),ag('PLevel',0))} (+ {ag('PHP',0)} {div('(`local.Dmg`)',2)}))")}))
        {push(cat(name('(`local.AS`)'),'" sips back some strength."'))}
        (elif (== (`local.Ef`) 4)
          {s('Roll',f'({M}RandomFloat`)')}
          (if (< {v('Roll')} 0.35)
            (if ByFoe {s('StunO','true')} (else {s('StunF','true')}))
            {push(cat(name('(`local.DS`)'),'" is dazed!"'))})))))))))
(fn `Spark`
  (`self.SparkRoll`)
  {s('Treats',f"({M}Max` 0 (- {v('Treats')} 1))")})
(fn `SparkRoll`
  (locals (Q :type Float))
  (set `local.Q` (- 1.0 (/ ({M}Sqrt` (+ (* {v('AimX')} {v('AimX')}) (* {v('AimY')} {v('AimY')}))) 38.0)))
  (bind _ws (== {v('HAct')} 0))
  (if _ws
    (if (> {v('Treats')} 0) {push('"You toss a treat to draw it closer."')})
    {push(cat(ss('"You aim to catch with the "','"You sweep to catch with the "',f"(> {ag('WGun',v('Weapon'))} 0)"),ag('WName',v('Weapon')),'"!"'),si(12,11,f"(> {ag('WGun',v('Weapon'))} 0)"))}
    (if (> (`local.Q`) 0.0) {push(cat(sel(sel(v('Weapon'),[0,0,0,0,0,5, 2,5,2,1,1,0, 2,5,2,2,5,2, 2,5,5,3,3,5, 0,1,0,0,1,0, 4,4,4,5,4,4, 0,0,5,1,4,4, 3,5,3,1,3,1, 0,1,0,4,0, 3,0,5,1,2]),['Ribbons of light wrap around ','Rumbling rings rise around ','A net of light drops over ','A shining bubble closes around ','Vines of light curl around ','Glowing notes dance around '],'String'),name(v('FoeS')),'"..."'),3)})
    (else {push(ss('"You toss a treat and fire a spark!"','"You fire a spark!"',f"(> {v('Treats')} 0)"),3)}))
  {s('Roll',f'({M}RandomFloat`)')}
  (if (<= (`local.Q`) 0.0)
    {push(ss('"The catching light sails past!"','"The spark sails past!"','_ws'))} (`self.FoeTurn`)
    (elif (< {v('Roll')} (* (* (* (* {sf(1.1,1.0,relic(3))} {sf(.0135,.01,f"(> {v('Treats')} 0)")}) (* {fl(ag('Rate',v('FoeS')))} {sf(f"(+ 1.0 (* 0.02 {fl(ag('WPow',v('Weapon')))}))",1.0,'_ws')})) (+ 0.35 (* 0.65 (`local.Q`)))) (+ 0.22 (* 0.78 (- 1.0 (/ {fl(v('FoeHP'))} {fl(v('FoeMax'))}))))))
      {push(cat(name(v('FoeS')),'" trusts you now. Caught!"'),4)}
      {s('Won','true')}
      {aset('Dex',v('FoeS'),f"(+ {ag('Dex',v('FoeS'))} 1)")}
      (if (== {v('FoeS')} 4) {aset('Trophies',13,1)} (`self.Refresh`))
      (if (and (>= {v('FoeS')} 224) (< {v('FoeS')} 244)) {aset('Ruins',"(- (`self.FoeS`) 224)",2)})
      (`self.GiveXP`)
      (if (== {ag('Dex',v('FoeS'))} 1)
        (`self.CountKinds`)
        {push(cat('"New field note! "',st(v('Kinds')),'" of 257 kinds found."',ss('" The summit gate opens!"','""',f"(== {v('Kinds')} {GATE})")),7)})
      (if (< {ln('PSpecies')} 10)
        {add('PSpecies',v('FoeS'))} {add('PLevel',v('FoeL'))} {add('PNick','""')} {add('PXP',0)} {add('PHP',f"({M}Max` {div(v('FoeMax'),2)} {v('FoeHP')})")}
        (else
          {add('SSpecies',v('FoeS'))} {add('SLevel',v('FoeL'))} {add('SNick','""')} {add('SXP',0)} {add('SHP',f"({M}Max` {div(v('FoeMax'),2)} {v('FoeHP')})")}
          {push(cat('"Your team is full, so "',name(v('FoeS')),'" heads to the meadow. Swap it in from your holo cast!"'))}))
      {s('NextPhase',5)})
    (else
      {push(ss('"So close! It shakes off the light."','"Only a glancing hit. It breaks free."','(> (`local.Q`) 0.6)'),10)}
      (`self.FoeTurn`))))
(fn `CheckEnd`
  (if (<= {v('FoeHP')} 0)
    {push(cat(ss('"Wild "','""',f"(== {v('Duel')} 0)"),name(v('FoeS')),'" is worn out and slips away."'),5)}
    (if (or (== {v('Duel')} 0) (>= {v('FoeI')} {si(1,2,KIDW%(v('Duel'),v('Duel')))})) (`self.Rally`))
    (`self.GiveXP`)
    (if (== {v('Duel')} 0) {s('NextPhase',5)}
      (elif (< {v('FoeI')} {si(1,2,KIDW%(v('Duel'),v('Duel')))})
        {s('FoeI','(+ (`self.FoeI`) 1)')}
        (bind _nf {ag('RTeam',f"(+ (* 3 {RI}) {v('FoeI')})")})
        {s('FoeHP',mhp('_nf',ag('RLv',RI)))} {s('BuffF',0)} {s('GuardF','false')} {s('StunF','false')}
        {push(cat(ag('RName',RI),'" calls out "',name('_nf'),'"!"'),17)})
      (else (`self.WinDuel`) {s('NextPhase',5)})))
  (if (and (== {v('NextPhase')} 1) (<= {ag('PHP',0)} 0))
    {push(cat(nn(0),'" needs a rest!"'),6)}
    {s('NextPhase',6)}
    (for _i (range {ln('PHP')}) (if (> {ag('PHP','_i')} 0) {s('NextPhase',4)}))
    (if (== {v('NextPhase')} 6) {push('"Your whole team is worn out..."')})))
(fn `GiveXP`
  (locals (Gain :type Integer) (L :type Integer) (X :type Integer) (Nx :type Integer) (Old :type Integer) (Up :type Boolean))
  (set `local.Gain` (* (+ 8 (* {v('FoeL')} 6)) {si(2,1,f"(== {v('FoeS')} 4)")}))
  (if {relic(5)} (set `local.Gain` {div('(* 5 (`local.Gain`))',4)}))
  (if (== {v('Duel')} 0) {s('Coins',f"(+ {v('Coins')} {si(div('(* 5 (+ 6 (* 3 '+v('FoeL')+')))',4),'(+ 6 (* 3 '+v('FoeL')+'))',relic(4))})")})
  {push(cat(nn(0),'" gains "',st('(`local.Gain`)'),'" experience."',ss(cat('" You pocket "',st(si(div('(* 5 (+ 6 (* 3 '+v('FoeL')+')))',4),'(+ 6 (* 3 '+v('FoeL')+'))',relic(4))),'" Deth Dollars."'),'""',f"(== {v('Duel')} 0)")))}
  (for _i (range {ln('PHP')})
    (if (> {ag('PHP','_i')} 0)
      (set `local.L` {ag('PLevel','_i')})
      (set `local.X` (+ {ag('PXP','_i')} {si('(`local.Gain`)',div('(`local.Gain`)',2),'(== _i 0)')}))
      (set `local.Up` false)
      (while (and (< (`local.L`) 100) (>= (`local.X`) {need('(`local.L`)')}))
        (set `local.X` (- (`local.X`) {need('(`local.L`)')}))
        (set `local.L` (+ (`local.L`) 1))
        (set `local.Up` true)
        {aset('PHP','_i',f"(+ {ag('PHP','_i')} {ag('HPG',ag('PSpecies','_i'))})")})
      {aset('PXP','_i',si(0,'(`local.X`)','(>= (`local.L`) 100)'))}
      {aset('PLevel','_i','(`local.L`)')}
      (if (`local.Up`)
        {push(cat(nn('_i'),'" grows to level "',st('(`local.L`)'),'"!"'),7)}
        (set `local.Nx` {ag('Evo',ag('PSpecies','_i'))})
        (if (and (> (`local.Nx`) 0) (>= (`local.L`) {ag('EvoLv',ag('PSpecies','_i'))}))
          (set `local.Old` {ag('PSpecies','_i')})
          {aset('PHP','_i',f"(+ {ag('PHP','_i')} (- {mhp('(`local.Nx`)','(`local.L`)')} {mhp('(`local.Old`)','(`local.L`)')}))")}
          {aset('PSpecies','_i','(`local.Nx`)')}
          (`self.Grew` (`local.Old`) (`local.Nx`) -1)
          {push(cat('"A burst of light! "',name('(`local.Old`)'),'" grew into "',name('(`local.Nx`)'),'"!"'),7)})))))
; ------------------------------------------------------------ menu
; Opens the page of a friend: Side 0 is the team, 1 the meadow
(fn `OpenFriend`
  (params (Side :type Integer) (At :type Integer))
  (if (< At {si(ln('PHP'),ln('SHP'),'(== Side 0)')})
    {s('FrS','Side')} {s('FrI','At')} {s('NoteO',1)} {s('NotePg',0)} {s('Msg','""')} {s('Arm',0)}
    (if (== Side 0) {s('Note',ag('PSpecies','At'))} (else {s('Note',ag('SSpecies','At'))})) {snd('S_Hit',.4,1.3)}
    (else {s('Msg','"Nobody is there. Pick a Beastkin first."')} {snd('S_Empty',.6)})))
(fn `TickFriend`
  (if (or {v('Ok')} (!= {v('NavY')} 0)) {s('NotePg',mod(f"(+ (+ {v('NotePg')} 3) {si(-1,1,'(< '+v('NavY')+' 0)')})",3))} {snd('S_Hit',.3,1.2)})
  (if (!= {v('NavX')} 0) (bind _fp {v('NotePg')}) (bind _fn {si(ln('PHP'),ln('SHP'),'(== '+v('FrS')+' 0)')})
    (`self.OpenFriend` {v('FrS')} {mod(f"(+ (+ {v('FrI')} _fn) ({M}Clamp` {v('NavX')} -1 1))",'_fn')}) {s('NotePg','_fp')})
  (if (or {v('Back')} {v('MenuKey')}) {s('NoteO',0)} {s('NotePg',0)} {snd('S_Hit',.3,.9)}
    (if (== {v('Sub')} 1) {s('Cursor',v('FrI'))})))
; The trophy room: fifteen trophies in three rows
(fn `TickTroph`
  (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0)) {snd('S_Hit',.3,1.4)}
    {s('Cursor',f"(+ (* 5 {mod('(+ (+ '+div(v('Cursor'),5)+' '+v('NavY')+') 3)',3)}) {mod('(+ (+ '+mod(v('Cursor'),5)+' '+v('NavX')+') 5)',5)})")})
  (if (or {v('Back')} {v('MenuKey')}) {s('Sub',5)} {s('Cursor',11)} {s('Call',-1)} {s('Msg','""')}))
; The bag.  Food can be shared with anybody in the team, left and right pick who
(fn `TickItems`
  (locals (Top :type Integer))
  (if (!= {v('NavY')} 0) {wrap('Cursor',5)} {s('Msg','""')} {snd('S_Hit',.25,1.4)})
  (if (!= {v('NavX')} 0) {s('FrI',mod(f"(+ (+ {v('FrI')} {ln('PHP')}) {v('NavX')})",ln('PHP')))} {s('Msg','""')} {snd('S_Hit',.25,1.6)})
  (if (>= {v('FrI')} {ln('PHP')}) {s('FrI',0)})
  (set `local.Top` {mhp(ag('PSpecies',v('FrI')),ag('PLevel',v('FrI')))})
  (if {v('Ok')}
    (if (> {v('Cursor')} 2) {s('Msg',ss('"Treats work by themselves. Each spark you fire uses one."','"Ginger brew works by itself while you walk."',f"(== {v('Cursor')} 3)"))} {snd('S_Hit',.3)}
      (elif (<= {ag('Bag',f"({M}Min` 2 {v('Cursor')})")} 0) {s('Msg','"None left. Item shops and Dot sell more."')} {snd('S_Empty',.6)})
      (elif (and (== {v('Cursor')} 2) (> {ag('PHP',v('FrI'))} 0)) {s('Msg',cat(nn(v('FrI')),'" is wide awake already."'))} {snd('S_Empty',.6)})
      (elif (and (< {v('Cursor')} 2) (<= {ag('PHP',v('FrI'))} 0)) {s('Msg',cat(nn(v('FrI')),'" is out cold. Only Wake-up Tea helps now."'))} {snd('S_Empty',.6)})
      (elif (>= {ag('PHP',v('FrI'))} (`local.Top`)) {s('Msg',cat(nn(v('FrI')),'" is at full health."'))} {snd('S_Empty',.6)})
      (else
        {aset('PHP',v('FrI'),f"({M}Min` (`local.Top`) (+ {ag('PHP',v('FrI'))} {si(f'({M}Max` 1 '+div('(`local.Top`)',2)+')','(`local.Top`)','(!= '+v('Cursor')+' 1)')}))")}
        {aset('Bag',v('Cursor'),f"(- {ag('Bag',v('Cursor'))} 1)")} (`self.SaveGame`) {snd('FX_Sip',.8)}
        {s('Msg',cat(nn(v('FrI')),ss('" is back on its feet!"','" feels much better!"',f"(== {v('Cursor')} 2)")))}))
    (elif (or {v('Back')} {v('MenuKey')}) {s('Sub',5)} {s('Call',-1)} {s('Cursor',2)} {s('Msg','""')})))
(fn `TickMagic`
  (if (!= {v('NavY')} 0) {wrap('Cursor',17)} {s('Msg','""')} {snd('S_Hit',.25,1.4)})
  (if (or {v('Back')} {v('MenuKey')}) {s('Sub',5)} {s('Call',-1)} {s('Cursor',3)} {s('Msg','""')}))
(fn `TickMenu`
  (switch `int` {v('Sub')}
    (:`0`
      {wrap('Cursor',si(9,11,v('Phone')))}
      (if (and (== {v('Cursor')} 1) (!= {v('NavX')} 0))
        {s('Volume',f"({M}FClamp` (+ {v('Volume')} (* 0.1 {fl(v('NavX'))})) 0.0 1.0)")}
        {VOL})
      (if (or {v('Back')} {v('MenuKey')}) {s('Mode',1)}
        (elif {v('Ok')}
          {snd('S_Hit',.4,1.2)}
          (switch `int` {v('Cursor')}
            (:`0` {s('Sub',5)} {s('Cursor',0)} {s('Call',-1)} {s('Msg','""')} {snd('S_Perk',.4,1.6)})
            (:`1` {s('Cursor',1)})
            (:`2` (`self.SaveGame`) {snd('S_Perk',.5)} {s('Mode',1)} {say(ss('"The game could not be saved. Check your free disk space, then try again."','"Your adventure is saved."',v('SaveBad')))})
            (:`3` (`self.SaveGame`) {s('Mode',0)} {s('SlotStep',0)} {s('Cursor',0)} (`self.PlayMusic` 0))
            (:`4` {s('Sub',6)} {s('Cursor',0)} {s('Part',0)})
            (:`5` {s('Sub',8)} {s('Cursor',jrow(v('Jam')))} {s('Msg','""')})
            (:`6` {s('TouchM',si(si(0,1,f"(== {v('TouchM')} 1)"),mod('(+ '+v('TouchM')+' 1)',3),v('Phone')))})
            (:`7` {s('PadSet',mod('(+ '+v('PadSet')+' 1)',5))})
            (:`8` (if {v('Phone')} {s('Mode',1)} (else {s('Sub',14)} {s('Cursor',0)} {s('KWait',0)} {s('Msg','""')})))
            (:`9` {s('UpM',sel(v('UpM'),[1,3,0,4,2],'Integer'))})
            (:`10` {s('Mode',1)})))))
    (:`1`
      (if (== {v('NoteO')} 1) (`self.TickFriend`) (elif (> {v('TeamO')} 0)
        (if (!= {v('NavY')} 0) {s('TeamO',f"(+ 1 {mod('(+ (+ (- '+v('TeamO')+' 1) '+v('NavY')+') 5)',5)})")} {s('Arm',0)})
        (if {v('Ok')} {snd('S_Hit',.4,1.2)}
          (if (== {v('TeamO')} 1) {s('Picked',v('Cursor'))} {s('TeamO',0)}
            (elif (== {v('TeamO')} 2) {s('TeamO',0)} (`self.OpenFriend` 0 {v('Cursor')}))
            (elif (== {v('TeamO')} 3) {s('TeamO',0)} (`self.OpenName` {v('Cursor')}))
            (elif (== {v('TeamO')} 4)
              (if (!= {v('Arm')} 7) {s('Arm',7)} (else {s('Arm',0)} {s('TeamO',0)} (`self.LetGo` 0 {v('Cursor')}) {s('Cursor',f"({M}Min` {v('Cursor')} (- {ln('PHP')} 1))")})))
            (else {s('TeamO',0)}))
          (elif (or {v('Back')} {v('MenuKey')}) {s('TeamO',0)})))
      (elif (and {v('RideKey')} (< {v('Picked')} 0)) (`self.OpenFriend` 0 {v('Cursor')}))
      (else
      {wrap('Cursor',ln('PHP'))}
      (if (and (!= {v('NavX')} 0) (and (>= (+ {v('Cursor')} (* 5 {v('NavX')})) 0) (< (+ {v('Cursor')} (* 5 {v('NavX')})) {ln('PHP')}))) {s('Cursor',f"(+ {v('Cursor')} (* 5 {v('NavX')}))")})
      (if {v('Ok')}
        {snd('S_Hit',.4,1.2)}
        (if (< {v('Picked')} 0) {s('TeamO',1)} {s('Arm',0)}
          (else
            {' '.join(f"({AR}Array_Swap` {v(a)} {v('Picked')} {v('Cursor')})" for a in TEAM)}
            {s('Picked',-1)}))
        (elif (or {v('Back')} {v('MenuKey')}) (if (>= {v('Picked')} 0) {s('Picked',-1)} (else {s('Sub',5)} {s('Call',-1)} {s('Cursor',0)})))))))
    (:`2`
      (if (== {v('NoteO')} 1) (`self.TickCard` 4)
        (else
          {s('Note',mod(f"(+ (+ {v('Note')} {ALL}) (+ {v('NavX')} (* 10 {v('NavY')})))",ALL))}
          (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0)) {s('Msg','""')})
          (if {v('Ok')} {s('NoteO',1)} {snd('S_Hit',.4,1.3)}
            (elif {v('MenuKey')} (`self.OpenName` -2))
            (elif {v('Back')} {s('Sub',5)} {s('Call',-1)} {s('Cursor',8)} {s('Msg','""')})))))
    (:`3` (if (== {v('NoteO')} 1) (`self.TickFriend`) (else (`self.TickMeadow`))))
    (:`4`
      (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0)) {s('Msg','""')})
      {wrap('Cursor',58)}
      (if (!= {v('NavX')} 0) {s('Cursor',mod(f"(+ {v('Cursor')} (+ 58 (* 6 {v('NavX')})))",58))})
      (if {v('Ok')}
        (if (> {ag('OwnW',v('Cursor'))} 0) {s('Weapon',v('Cursor'))} {s('Msg',cat('"You equip the "',ag('WName',v('Cursor')),'"."'))} {snd('S_Perk',.4,1.4)}
          (else {s('Msg','"You have not found that one yet."')} {snd('S_Empty',.6)}))
        (elif (or {v('Back')} {v('MenuKey')}) (`self.SaveGame`) {s('Sub',5)} {s('Call',-1)} {s('Cursor',1)})))
    (:`5` (`self.TickHolo`))
    (:`6` (`self.TickColors`))
    (:`7`
      {s('Page',f"({M}Clamp` (+ {v('Page')} {v('NavX')}) 0 {ag('BChap',f'({M}Max` 0 (- '+v('Story')+' 1))')})")}
      (if (or {v('Back')} {v('MenuKey')}) {s('Sub',5)} {s('Call',-1)} {s('Cursor',7)}))
    (:`8` (`self.TickMusic`))
    (:`9` (`self.TickRides`))
    (:`10` (`self.TickCalls`))
    (:`11` (`self.TickTroph`))
    (:`12` (`self.TickItems`))
    (:`13` (`self.TickMagic`))
    (:`14` (`self.TickKeys`))))
; Wristband calls: contacts 0-5 are always there, 6-8 are dojo masters you have beaten
; One Beastkin's page.  Up and down turn to the next one you have caught
(fn `TickCard`
  (params (Back2 :type Integer))
  (locals (N :type Integer) (Go2 :type Integer))
  (set `local.Go2` {v('NavX')})
  (if (or {v('Ok')} (!= {v('NavY')} 0)) {s('NotePg','(- 1 (`self.NotePg`))')} {snd('S_Hit',.3,1.2)})
  (if (!= (`local.Go2`) 0)
    (set `local.Go2` ({M}Clamp` (`local.Go2`) -1 1)) (set `local.N` {v('Note')})
    (for _i (range {ALL})
      (if (or (== _i 0) (<= {ag('Dex','(`local.N`)')} 0)) (set `local.N` {mod('(+ (+ (`local.N`) (`local.Go2`)) %d)'%ALL,ALL)})))
    {s('Note','(`local.N`)')} {snd('S_Hit',.3,1.4)})
  (if (or {v('Back')} {v('MenuKey')}) {s('NoteO',0)} {s('NotePg',0)} {snd('S_Hit',.3,.9)} (if (== Back2 2) {s('Phase',1)})))
; Looks for a caught Beastkin by any part of its name, or by element
(fn `FindNote`
  (locals (Hit :type Integer) (N :type Integer))
  (set `local.Hit` -1)
  (for _i (range {ALL})
    (set `local.N` {mod(f"(+ (+ {v('Note')} _i) 1)",ALL)})
    (if (and (< (`local.Hit`) 0) (> {ag('Dex','(`local.N`)')} 0))
      (if (or (>= ({ST}FindSubstring` {name('(`local.N`)')} {v('Typed')} false false 0) 0) (>= ({ST}FindSubstring` {sel(ag('Elem','(`local.N`)'),EL,'String')} {v('Typed')} false false 0) 0)) (set `local.Hit` (`local.N`)))))
  (if (>= (`local.Hit`) 0) {s('Note','(`local.Hit`)')} {snd('S_Perk',.5)} {s('Msg',cat('"Found "',name('(`local.Hit`)'),'". Search again for the next one."'))}
    (else {snd('S_Empty',.6)} {s('Msg',cat('"Nobody you have caught matches "',v('Typed'),'"."'))})))
(fn `TickHolo`
  (if (!= {v('NavY')} 0) {wrap('Cursor',14)} {s('Call',-1)} {s('Msg','""')} {s('Arm',0)})
  (if {v('Ok')}
    {snd('S_Hit',.4,1.2)}
    (switch `int` {v('Cursor')}
      (:`0` {s('NoteO',0)} {s('Sub',1)} {s('Cursor',0)} {s('Picked',-1)} {s('TeamO',0)})
      (:`1` {s('Sub',4)} {s('Cursor',v('Weapon'))} {s('Msg','""')})
      (:`2` {s('Sub',12)} {s('Cursor',0)} {s('FrI',0)} {s('Msg','""')})
      (:`3` {s('Sub',13)} {s('Cursor',0)} {s('Msg','""')})
      (:`4` {s('NoteO',0)} {s('MBtn',-1)} {s('Arm',0)} {s('Sub',3)} {clr('Und')} {s('SortBy',0)} {s('Picked',-1)} {s('GC',0)} {s('GR',0)} {s('Page',0)} {s('Msg','""')})
      (:`5` {s('Sub',9)} {s('Cursor',v('Ride'))} {s('Msg','""')})
      (:`6` {s('NewStart','false')} {s('Mode',7)} {s('Cursor',0)})
      (:`7` {s('Sub',7)} {s('Page',ag('BChap',f"({M}Max` 0 (- {v('Story')} 1))"))})
      (:`8` {s('Sub',2)} {s('NoteO',0)} {s('Msg','""')})
      (:`9` (`self.OpenMap`))
      (:`10` {s('Sub',10)} {s('Cursor',0)} {s('Call',-1)} {s('Msg','""')})
      (:`11` {s('Sub',11)} {s('Cursor',0)} {s('FxT',0.0)} {snd('S_Perk',.5,1.8)} {s('Msg','""')})
      (:`12` (`self.Combo`))
      (:`13` (`self.HoloGrow`)))
    (elif (or {v('Back')} {v('MenuKey')}) {s('Sub',0)} {s('Cursor',0)} {s('Msg','""')})))
(fn `TickCalls`
  (if (!= {v('NavY')} 0) {wrap('Cursor',9)} {s('Call',-1)} {s('Msg','""')} {s('Arm',0)})
  (if {v('Ok')}
    (if (and (>= {v('Cursor')} 6) (<= {ag('Trophies',f"({M}Clamp` (- {v('Cursor')} 6) 0 2)")} 0))
      {s('Call',-1)} {s('Msg','"No signal. Beat this dojo to trade numbers."')} {snd('S_Empty',.6)}
      (else
        {s('Call',v('Cursor'))} {s('FxT',0.0)} {snd('S_Perk',.5,1.8)}
        (if (== {v('Cursor')} 1)
          (if (>= {v('Coins')} 30) {s('Coins','(- (`self.Coins`) 30)')} (`self.HealTeam`) {s('Msg','"Hungry, hon? My delivery drone just dropped snacks for everyone. That is 30 Deth Dollars! Your team is rested."')}
            (else {s('Msg','"Snack delivery is 30 Deth Dollars, hon. Call me when you have it!"')}))
          (else {s('Msg',sel(v('Cursor'),["@M@","","The new beat? Almost done. Spend Deth Dollars on a weapon that matches your spells. Style is a stat!","Tide is good today. Pierlit hide in the weeds by the harbor. Bring something with Stone.","You eating right, baby? Go home, sleep in your own bed. It fixes nearly everything.","I have thirteen homes on my books now, one in every town. Stop in at any Key Realty. The first two need no trophies!","Kojo here! In a duel, swing your weapon at the other hunter and save your magic for their creatures.","Amara speaking. Win all ten dojos and the pagoda opens. The Hokage San use Shard, then Moon, then a mix. Bring Stone, then Shard.","Bram. There is a rune on a rock east of Volt Bolt. Try magic on it."],'String').replace('"@M@"',cat('"Your notes have "',st(v('Kinds')),'" of 256 kinds, and you hold "',st(v('Won7')),'" of 15 trophies. I am so proud of you!"')))}))))
    (elif (or {v('Back')} {v('MenuKey')}) {s('Sub',5)} {s('Call',-1)} {s('Cursor',10)} {s('Msg','""')})))
(fn `FindPair`
  (params (Least :type Integer))
  (set `self.PairF` -1)
  (for _f (range 7)
    (for _i (range {ln('PHP')})
      (bind _a (- {ag('PSpecies','_i')} {ag('CmbA','_f')}))
      (if (and (< (`self.PairF`) 0) (and (and (>= _a 1) (<= _a 2)) (and (>= {ag('PLevel','_i')} 20) (>= {ag('PHP','_i')} Least))))
        (for _j (range {ln('PHP')})
          (bind _b (- {ag('PSpecies','_j')} {ag('CmbB','_f')}))
          (if (and (< (`self.PairF`) 0) (and (and (>= _b 1) (<= _b 2)) (and (>= {ag('PLevel','_j')} 20) (>= {ag('PHP','_j')} Least)))) (set `self.PairF` _f) (set `self.PairA` _i) (set `self.PairB` _j)))))))
; Two grown partners from matching families can become one new creature
(fn `Combo`
  (locals (A :type Integer) (B :type Integer) (F :type Integer) (L :type Integer))
  (`self.FindPair` 0) (set `local.F` {v('PairF')}) (set `local.A` {v('PairA')}) (set `local.B` {v('PairB')})
  {s('Call',-1)}
  (if (< (`local.F`) 0)
    {s('Msg',cat('"Combo growth: bring grown level 20 partners from the "',name(ag('CmbA',v('HintN'))),'" and "',name(ag('CmbB',v('HintN'))),'" families. (^E for another pair)"'))}
    {s('HintN',mod("(+ (`self.HintN`) 1)",7))} {s('Arm',0)} {snd('S_Empty',.5)}
    (elif (!= {v('Arm')} 1) {s('Arm',1)} {snd('S_Perk',.5,1.2)}
      {s('Msg',cat(nn('(`local.A`)'),'" and "',nn('(`local.B`)'),'" can become one "',name('(+ 244 (`local.F`))'),'". It cannot be undone. Press ^E again to do it."'))})
    (else
      {s('Arm',0)}
      (set `local.L` ({M}Max` {ag('PLevel','(`local.A`)')} {ag('PLevel','(`local.B`)')}))
      (`self.Grew` {ag('PSpecies','(`local.A`)')} (+ 244 (`local.F`)) {ag('PSpecies','(`local.B`)')})
      {aset('PSpecies','(`local.A`)','(+ 244 (`local.F`))')} {aset('PLevel','(`local.A`)','(`local.L`)')} {aset('PXP','(`local.A`)',0)} {aset('PNick','(`local.A`)','""')} {aset('PHP','(`local.A`)',mhp('(+ 244 (`local.F`))','(`local.L`)'))}
      {' '.join(f"({AR}Array_Remove` {v(a)} (`local.B`))" for a in TEAM)}
      {s('Msg','"Two hearts, one beat!"')} (`self.ShowGrowth` 4))))
; From the fifth trophy on, the wristband can lend your own light to one of the five valley guardians' kin
(fn `HoloGrow`
  (locals (A :type Integer) (Old :type Integer))
  (set `local.A` -1) {s('Call',-1)}
  (for _i (range {ln('PHP')}) (if (and (< (`local.A`) 0) (and (<= {ag('PSpecies','_i')} 4) (>= {ag('PLevel','_i')} 20))) (set `local.A` _i)))
  (if (< {v('Won7')} 5) {s('Msg',cat('"Holo growth wakes up at your 5th trophy. You have "',st(v('Won7')),'"."'))} {snd('S_Empty',.6)}
    (elif (< (`local.A`) 0) {s('Msg','"Holo growth: bring Drumlo, Quillop, Skelter, Vesperoo or Monolo at level 20, and lend it your light."')} {snd('S_Empty',.6)})
    (elif (!= {v('Arm')} 2) {s('Arm',2)} {snd('S_Perk',.5,1.2)}
      {s('Msg',cat('"Share your light with "',nn('(`local.A`)'),'", and it becomes "',name(f"(+ 251 {ag('PSpecies','(`local.A`)')})"),'" for good. Press ^E again to do it."'))})
    (else
      {s('Arm',0)} (set `local.Old` {ag('PSpecies','(`local.A`)')})
      (`self.Grew` (`local.Old`) (+ 251 (`local.Old`)) -2)
      {aset('PSpecies','(`local.A`)','(+ 251 (`local.Old`))')} {aset('PHP','(`local.A`)',mhp('(+ 251 (`local.Old`))',ag('PLevel','(`local.A`)')))}
      {s('Msg','"Your light and theirs, together!"')} (`self.ShowGrowth` 4))))
; ------------------------------------------------------------ music player
; Jam: 0 lets each place pick, 1-10 one track, 11 shuffle, 12 quiet while your own playlist plays
; The bars listen to the music channel only. Each band is measured against its own recent peak, so quiet and loud tunes both dance
(fn `TickViz`
  (params (Dt :type Float))
  (bind _mg (`AudioMixerBlueprintLibrary.GetMagnitudeForFrequencies` {v('VizF')} "{R}Audio/SM_PocketMusic.SM_PocketMusic"))
  (for _i (range 12)
    (if (< _i {ln('_mg')})
      ; The engine reports plain loudness, so turn it into decibels
      (bind _db (* 8.686 ({M}Loge` {mx('0.00001','(`KismetArrayLibrary.Array_Get` _mg _i)')})))
      {aset('VizP','_i',mx('-46.0',mx('_db',f"(- {ag('VizP','_i')} (* 2.0 Dt))")))}
      (bind _to {sf(c01(f"(+ 1.0 (/ (- _db {ag('VizP','_i')}) 24.0))"),0.0,'(> _db -72.0)')})
      ; Jump up with the beat, sink back gently
      {aset('VizB','_i',mx('_to',f"(- {ag('VizB','_i')} (* 3.2 Dt))"))}
      {aset('VizC','_i',mx(ag('VizB','_i'),f"(- {ag('VizC','_i')} (* 0.55 Dt))"))}
      (else {aset('VizB','_i','0.0')} {aset('VizC','_i','0.0')}))))
(fn `TickJam`
  (params (Dt :type Float))
  (if (and (== {v('Jam')} 11) (and (!= {v('Mode')} 2) (not {v('BPrev')})))
    {s('JamT','(- (`self.JamT`) Dt)')}
    (if (<= {v('JamT')} 0.0) {s('JamT',75.0)} {s('JamK',mod(f"(+ {v('JamK')} (+ 1 ({M}RandomInteger` 15)))",16))} (`self.PlayMusic` 1))))
(fn `TickMusic`
  (if (!= {v('NavY')} 0) {wrap('Cursor',31)} {s('Msg','""')} {snd('S_Hit',.25,1.4)})
  (if (!= {v('NavX')} 0) {s('VizM',mod(f"(+ 9 (+ {v('VizM')} {v('NavX')}))",9))} {snd('S_Hit',.3,1.5)})
  (if {v('Ok')}
    (if (<= {v('Cursor')} 17) {s('Jam',sel(v('Cursor'),JAMS))} {s('JamT',75.0)} {s('Tune',-1)} {s('BPrev','false')} (`self.PlayMusic` 1)
      (elif (<= {v('Cursor')} 27) {s('BJam',f"(- {v('Cursor')} 18)")} {s('Tune',-1)} {s('BPrev','true')} (`self.PlayMusic` 3) {s('Msg',sel(f"({M}Clamp` (- {v('Cursor')} 18) 0 9)",['Each fight picks a battle song that fits.']+['This plays in every fight. Here is a listen.']*8+['A different battle song every fight.'],'String'))})
      (elif (== {v('Cursor')} 28) (`self.OpenLink`))
      (elif (== {v('Cursor')} 29)
        (if (== {v('Link')} "") {s('Msg','"Paste a link first."')} {snd('S_Empty',.6)}
          (else (`KismetSystemLibrary.LaunchURL` {v('Link')}) {s('Jam',12)} (`self.PlayMusic` 1) {s('Msg','"Opened in your web browser. Game music is paused."')})))
      (else (if {v('BPrev')} {s('BPrev','false')} (`self.PlayMusic` 1)) {s('Sub',0)} {s('Cursor',5)} (`self.SaveGame`)))
    (elif (or {v('Back')} {v('MenuKey')}) (if {v('BPrev')} {s('BPrev','false')} (`self.PlayMusic` 1)) {s('Sub',0)} {s('Cursor',5)} (`self.SaveGame`))))
; A small box to type or paste a playlist link into
(fn `OpenLink`
  {PC}
  (bind _w (`|CreateWidget` "{BPP}WBP_BodegaLink.WBP_BodegaLink_C" _pc))
  {s('LinkW','_w')}
  (`UserWidget.AddToViewport` 10 :`self` _w)
  (`WidgetBlueprintLibrary.SetInputMode_UIOnlyEx` _pc _w)
  (set `PlayerController.bShowMouseCursor` _pc true)
  {s('Mode',15)} {s('Msg','""')})
(fn `TickLink` (if (not (`KismetSystemLibrary.IsValid` {v('LinkW')})) {s('Mode',4)}))
(fn `CloseLink`
  (params (Text :type String) (Keep :type Boolean))
  (locals (T :type String))
  {PC}
  (set `local.T` ({ST}Trim` ({ST}TrimTrailing` Text)))
  (if (`KismetSystemLibrary.IsValid` {v('LinkW')}) (`Widget.RemoveFromParent` :`self` {v('LinkW')}))
  {s('LinkW','null')}
  (`WidgetBlueprintLibrary.SetInputMode_GameOnly` _pc)
  (set `PlayerController.bShowMouseCursor` _pc false)
  {s('Mode',4)} {s('Sub',8)}
  (if Keep
    (if (== (`local.T`) "") {s('Link','""')} {s('Msg','"Link cleared."')}
      (elif (or (>= ({ST}FindSubstring` (`local.T`) " " false false 0) 0) (< ({ST}FindSubstring` (`local.T`) "." false false 0) 1)) {s('Msg','"That does not look like a web link."')} {snd('S_Empty',.6)})
      (elif (or (== ({ST}FindSubstring` (`local.T`) "https://" false false 0) 0) (== ({ST}FindSubstring` (`local.T`) "http://" false false 0) 0)) {s('Link','(`local.T`)')} {s('Msg','"Link saved. Pick Open playlist to play it."')} {snd('S_Perk',.5)})
      (elif (>= ({ST}FindSubstring` (`local.T`) ":" false false 0) 0) {s('Msg','"Only http and https links work here."')} {snd('S_Empty',.6)})
      (else {s('Link',cat('"https://"','(`local.T`)'))} {s('Msg','"Link saved. Pick Open playlist to play it."')} {snd('S_Perk',.5)}))
    (`self.SaveGame`)))
; Storage meadow: columns 0-1 are the team, columns 2-9 are one page of resting creatures
(fn `TickMeadow`
  (locals (Here :type Integer) (Side :type Integer) (T :type Integer) (R :type Integer))
  (if (or (!= {v('NavX')} 0) (!= {v('NavY')} 0))
    {s('Msg','""')} {s('Arm',0)}
    (if (>= {v('MBtn')} 0)
      {s('MBtn',mod(f"(+ 7 (+ {v('MBtn')} {v('NavX')}))",7))}
      (if (!= {v('NavY')} 0) {s('MBtn',-1)} {s('GR',si(0,4,f"(> {v('NavY')} 0)"))})
      (else
    (if (or (< (+ {v('GR')} {v('NavY')}) 0) (> (+ {v('GR')} {v('NavY')}) 4)) {s('MBtn',div(f"(* 7 {v('GC')})",10))} (else {s('GR',f"(+ {v('GR')} {v('NavY')})")}))
    {s('GC',f"(+ {v('GC')} {v('NavX')})")}
    ; Walking off the left edge, past the team, turns back a page
    (if (< {v('GC')} 0) {s('GC',9)} {s('Page',si(f"(- {v('Page')} 1)",div(ln('SHP'),40),f"(> {v('Page')} 0)"))}
      (elif (> {v('GC')} 9)
        ; Walking off the right edge turns the page; after the last page it returns to the team
        (if (< {v('Page')} {div(ln('SHP'),40)}) {s('Page','(+ (`self.Page`) 1)')} {s('GC',2)}
          (else {s('Page',0)} {s('GC',0)})))))))
  (set `local.Side` {si(0,1,f"(< {v('GC')} 2)")})
  (set `local.Here` {si(f"(+ (* 5 {v('GC')}) {v('GR')})",f"(+ (+ (* 40 {v('Page')}) (* 8 {v('GR')})) (- {v('GC')} 2))",f"(< {v('GC')} 2)")})
  (if (and {v('Ok')} (>= {v('MBtn')} 0))
    {s('Msg','""')} (bind _bt {v('MBtn')}) (if (!= _bt 2) {s('Arm',0)}) (if (> _bt 0) {s('Ok','false')} {snd('S_Hit',.4,1.2)})
    (switch `int` _bt
      (:`0` {s('MBtn',-1)})
      (:`1` (`self.OpenFriend` (`local.Side`) (`local.Here`)))
      (:`2`
        ; the one you hold, or else the one under the frame.  It asks first
        (set `local.T` {si(v('Picked'),'(`local.Here`)',f"(>= {v('Picked')} 0)")}) (set `local.R` {si(v('PickSide'),'(`local.Side`)',f"(>= {v('Picked')} 0)")})
        (if (>= (`local.T`) {si(ln('PHP'),ln('SHP'),'(== (`local.R`) 0)')}) {s('Msg','"Nobody is there to release."')} {snd('S_Empty',.6)}
          (elif (!= {v('Arm')} 7) {s('Arm',7)} {s('Msg','"Let it go into the wild for good? Press Release again."')} {snd('S_Perk',.5,.8)})
          (else {s('Arm',0)} {s('Picked',-1)} {clr('Und')} (`self.LetGo` (`local.R`) (`local.T`)))))
      (:`3` {s('RideKey','true')})
      (:`4` (if (and (< {v('Picked')} 0) (and (> {ln('Und')} 0) (== {ln('Und')} {ln('SHP')}))) {s('MenuKey','true')} (else {s('Msg','"There is no sort to undo."')} {snd('S_Empty',.6)})))
      (:`5` {s('Page',si(f"(+ {v('Page')} 1)",0,f"(< {v('Page')} {div(ln('SHP'),40)})"))})
      (:`6` {s('Back','true')})))
  (if {v('Ok')}
    {s('Msg','""')}
    (if (< {v('Picked')} 0)
      (if (< (`local.Here`) {si(ln('PHP'),ln('SHP'),'(== (`local.Side`) 0)')})
        {s('Picked','(`local.Here`)')} {s('Arm',0)} {s('PickSide','(`local.Side`)')} {snd('S_Hit',.4,1.2)}
        (else {snd('S_Empty',.6)}))
      (elif (and (== {v('PickSide')} (`local.Side`)) (== (`local.Here`) {v('Picked')}))
        ; the same place again: put it back down
        {s('Picked',-1)} {snd('S_Hit',.3,1.0)})
      (else
        (if (== {v('PickSide')} (`local.Side`))
          ; Same side: change the order
          (if (and (< (`local.Here`) {si(ln('PHP'),ln('SHP'),'(== (`local.Side`) 0)')}) (!= (`local.Here`) {v('Picked')}))
            (if (== (`local.Side`) 0) {' '.join(f"({AR}Array_Swap` {v(a)} {v('Picked')} (`local.Here`))" for a in TEAM)}
              (else {' '.join(f"({AR}Array_Swap` {v(a)} {v('Picked')} (`local.Here`))" for a in REST)}))
            {snd('S_Perk',.4,1.4)})
          (else
            (set `local.T` {si(v('Picked'),'(`local.Here`)',f"(== {v('PickSide')} 0)")})
            (set `local.R` {si('(`local.Here`)',v('Picked'),f"(== {v('PickSide')} 0)")})
            (`self.MoveFriend` (`local.T`) (`local.R`))))
        {clr('Und')} {s('Picked',-1)}))
    (elif (and (and {v('MenuKey')} (< {v('Picked')} 0)) (and (> {ln('Und')} 0) (== {ln('Und')} {ln('SHP')}))) (`self.UndoSort`))
    (elif {v('RideKey')}
      (if (or (>= {v('Picked')} 0) (< {ln('SHP')} 2))
        {s('Msg',ss('"Put this one down first, then sort."','"Not enough friends in the meadow to sort yet."',f"(>= {v('Picked')} 0)"))} {snd('S_Empty',.6)}
        (else (`self.SortMeadow`))))
    (elif (or {v('Back')} {v('MenuKey')})
      {s('Msg','""')}
      (if (>= {v('Picked')} 0) {s('Picked',-1)}
        (else (`self.SaveGame`) {s('Sub',5)} {s('Call',-1)} {s('Cursor',4)})))))
(fn `Trade`
  (params (T :type Integer) (R :type Integer))
  (locals (Tmp :type Integer) (TmpS :type String))
  (set `local.TmpS` {ag('PNick','T')}) {aset('PNick','T',ag('SNick','R'))} {aset('SNick','R','(`local.TmpS`)')}
  {' '.join(f"(set `local.Tmp` {ag(a,'T')}) {aset(a,'T',ag(b,'R'))} {aset(b,'R','(`local.Tmp`)')}" for a,b in zip(TEAM[:4],REST[:4]))})
; Counts team members that can still battle, leaving one slot out
(fn `CountStanding`
  (params (Skip :type Integer))
  {s('Standing',0)}
  (for _i (range {ln('PHP')}) (if (and (!= _i Skip) (> {ag('PHP','_i')} 0)) {s('Standing','(+ (`self.Standing`) 1)')})))
; Says goodbye for good.  Side 0 is the team, 1 is the meadow
; Each press tidies the meadow by the next rule. A key holds the rule on top and the old place in its last 12 bits.
(fn `SortMeadow`
  (locals (N :type Integer) (Sp :type Integer) (Lv :type Integer))
  {s('SortBy',mod(f"(+ {v('SortBy')} 1)",5))}
  (set `local.N` ({M}Min` {ln('SHP')} 4096))
  ; Und remembers where everyone stood before the first sort
  (if (!= {ln('Und')} {ln('SHP')}) {clr('Und')} (for _u (range (`local.N`)) {add('Und','_u')}))
  {clr('SortK')} {clr('SortS')}
  (if (== {v('SortBy')} 3)
    (for _i (range (`local.N`))
      (set `local.Lv` (- 127 ({M}Clamp` {ag('SLevel','_i')} 0 127)))
      {add('SortS',cat(ss(cat('"0"',ag('SNick','_i')),cat('"1"',name(ag('SSpecies','_i'))),f'(!= {ag("SNick","_i")} "")'),'"  "',f"({ST}Right` {cat(chr(34)+'000'+chr(34),st('(`local.Lv`)'))} 3)",f"({ST}Right` {cat(chr(34)+'0000'+chr(34),st('_i'))} 4)"))})
    (`KismetArrayLibrary.SortStringArray` {v('SortS')} false "Ascending")
    (for _n (range (`local.N`)) {add('SortK',f"({ST}Conv_StringToInt` ({ST}Right` {ag('SortS','_n')} 4))")})
    (else
      (for _m (range (`local.N`))
        (set `local.Sp` {ag('SSpecies','_m')}) (set `local.Lv` (- 127 ({M}Clamp` {ag('SLevel','_m')} 0 127)))
        {add('SortK',"(+ _m (* 4096 "+sel(v('SortBy'),[f"(+ (* 256 (+ (* 128 {ag('Elem','(`local.Sp`)')}) (`local.Lv`))) {ag('Rank','(`local.Sp`)')})","(+ (* 256 (`local.Lv`)) "+ag('Rank','(`local.Sp`)')+")","(+ (* 128 "+ag('Rank','(`local.Sp`)')+") (`local.Lv`))","0","(+ (* 128 (`local.Sp`)) (`local.Lv`))"])+"))")})
      (`KismetArrayLibrary.SortIntArray` {v('SortK')} true "Ascending")))
  {clr('UndN')} (for _w (range (`local.N`)) {add('UndN',ag('Und',mod(ag('SortK','_w'),4096)))})
  {s('Und',v('UndN'))}
  (`self.LineUp`)
  {s('Msg',sel(v('SortBy'),['Sorted by element. ^R: by level','Sorted by level, strongest first. ^R: by name','Sorted by kind, A to Z. ^R: by nickname','Nicknames first, A to Z. ^R: by number','Sorted by field note number. ^R: by element'],'String'))}
  {s('Msg',cat(v('Msg'),'"  ^T: undo"'))} {snd('S_Perk',.5,1.3)})
(fn `UndoSort`
  {clr('SortK')} (for _i (range {ln('Und')}) {add('SortK',"(+ _i (* 4096 "+ag('Und','_i')+"))")})
  (`KismetArrayLibrary.SortIntArray` {v('SortK')} true "Ascending")
  (`self.LineUp`) {clr('Und')} {s('SortBy',0)}
  {s('Msg','"Everyone is back where they were before you sorted."')} {snd('S_Perk',.5,.8)})
; Line everyone up behind the old order, then let the old order go
(fn `LineUp`
  (locals (N :type Integer) (At :type Integer))
  (set `local.N` {ln('SortK')})
  (for _j (range (`local.N`))
    (set `local.At` {mod(ag('SortK','_j'),4096)})
    {' '.join(add(b,ag(b,'(`local.At`)')) for b in REST)})
  (for _k (range (`local.N`)) {' '.join(f'({AR}Array_Remove` {v(b)} 0)' for b in REST)})
  {s('Page',0)} {s('Arm',0)} (if (>= {v('GC')} 2) {s('GC',2)} {s('GR',0)}))
(fn `LetGo`
  (params (Side :type Integer) (At :type Integer))
  (if (== Side 1)
    {s('Msg',cat(nn('At','S'),'" runs off into the wild, and looks back once."'))} {' '.join(f'({AR}Array_Remove` {v(b)} At)' for b in REST)} {snd('S_Throw',.7,.8)} (`self.SaveGame`)
    (else
      (`self.CountStanding` At)
      (if (> {v('Standing')} 0)
        {s('Msg',cat(nn('At'),'" runs off into the wild, and looks back once."'))} {' '.join(f'({AR}Array_Remove` {v(a)} At)' for a in TEAM)} {snd('S_Throw',.7,.8)} (`self.SaveGame`)
        (else {s('Msg','"Someone rested must stay with you!"')} {snd('S_Empty',.7)})))))
(fn `MoveFriend`
  (params (T :type Integer) (R :type Integer))
  (if (>= T {ln('PHP')})
    ; Into a free team slot
    {' '.join(add(a,ag(b,'R')) for a,b in zip(TEAM,REST))}
    {' '.join(f'({AR}Array_Remove` {v(b)} R)' for b in REST)}
    {s('Msg',cat(nn(f"(- {ln('PSpecies')} 1)"),'" joins your team!"'))} {snd('S_Perk',.6)}
    (elif (>= R {ln('SHP')})
      ; Out to the meadow
      (`self.CountStanding` T)
      (if (> {v('Standing')} 0)
        {s('Msg',cat(nn('T'),'" goes to rest in the meadow."'))}
        {' '.join(add(b,ag(a,'T')) for a,b in zip(TEAM,REST))}
        {' '.join(f'({AR}Array_Remove` {v(a)} T)' for a in TEAM)}
        {snd('S_Perk',.6,.8)}
        (else {s('Msg','"Someone rested must stay with you!"')} {snd('S_Empty',.6)})))
    (else
      (`self.Trade` T R)
      (`self.CountStanding` -1)
      (if (> {v('Standing')} 0)
        {s('Msg',cat(nn('T'),'" swaps places with "',nn('R','S'),'"!"'))} {snd('S_Perk',.6)}
        (else (`self.Trade` T R) {s('Msg','"Someone rested must stay with you!"')} {snd('S_Empty',.6)}))))
  (if (> (* 40 {v('Page')}) {ln('SHP')}) {s('Page',div(ln('SHP'),40))}))
(fn `TickEnd`
  (if {v('Ok')} {s('Mode',1)} (`self.PlayMusic` 1)))
'''
# ==================================================================== drawing
def P(n): return f'(`{BPP}BP_PocketPawn.{n}` _m)'
ME=f'(bind (_m _okm) (cast {C("BP_PocketPawn")} (`self.GetOwningPawn`) :!pure true))'
def col(h,a=1.0):
    t=[(int(h[i:i+2],16)/255) for i in (0,2,4)]; t=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in t]
    return f'({M}MakeColor` {t[0]:.4f} {t[1]:.4f} {t[2]:.4f} {a})'
W_=col('ffffff'); INK,PAN,CY,GO,SOFT,WH,ROW,SEL,EDGE,DIM,ALT=['(`self.C%s`)'%n for n in ('Ink','Pan','Acc','Hi','Soft','Text','Row','Sel','Edge','Dim','Alt')]
ECOL=['ffe04a','f4ead8','ffb06a','c79bff','9cf05a','58b8ff','ff6a3c','b4f0dc','b8e4ff','ff5ad8','d8d8d8']
def f(x): return str(float(x)) if isinstance(x,(int,float)) else x
def rect(x,y,w,h,c): return f'(`self.Rect` {f(x)} {f(y)} {f(w)} {f(h)} {c})'
def spr(t,x,y,w,h,u,vv,uw,vh,c=W_): return f'(`self.Sprite` "{R}Sprites/{t}.{t}" {f(x)} {f(y)} {f(w)} {f(h)} {f(u)} {f(vv)} {f(uw)} {f(vh)} {c})'
def txt(t,x,y,c=WH,wrap=99,mx_=999): return f'(`self.Text` {t} {f(x)} {f(y)} {c} {wrap} {mx_})'
def q(x): return '"%s"'%x
def TH(i): return f"(* (/ {fl(pa('Theme',i))} 255.0) (/ {fl(pa('Theme',i))} 255.0))"
def LC(a,b,t): return f'({M}LinearColorLerp` {a} {b} {t})'
BK=col('000000')
def cross():
    at=lambda x,y,w,h,c: rect(f'(+ _ax {float(x)})',f'(+ _ay {float(y)})',w,h,c)
    ring=lambda r,c: f'(`self.Sprite` "{R}Sprites/T_PocketTiles.T_PocketTiles" (- _ax {float(r)}) (- _ay {float(r)}) {float(2*r)} {float(2*r)} {160/256} 0.0 {1/16} 0.5 {c})'
    arms=[(-24,-2,10,4),(14,-2,10,4),(-2,-24,4,10),(-2,14,4,10)]
    return ' '.join([ring(18,BK)]+[at(x-1,y-1,w+2,h+2,BK) for x,y,w,h in arms]+[ring(16,'_ac')]+[at(x,y,w,h,'_ac') for x,y,w,h in arms]+[at(-2,-2,4,4,BK),at(-1,-1,2,2,'_ac')])
def box(x,y,w,h): return f'(`self.Panel` {f(x)} {f(y)} {f(w)} {f(h)})'
def ptr(x,y): return ' '.join(rect(f'(+ {f(x)} {a})',f'(+ {f(y)} {b})',2,h,GO) for a,b,h in ((2.0,0.0,8),(4.0,1.0,6),(6.0,2.0,4)))
def bar(x,y,w,fr,c=None): 
    c=c or f'({M}SelectColor` {col("6ee07a")} ({M}SelectColor` {col("ffd65a")} {col("ff5a6a")} (> {fr} 0.22)) (> {fr} 0.5))'
    return rect(x-1 if not isinstance(x,str) else f'(- {x} 1.0)',f'(- {f(y)} 1.0)',w+2,6,INK)+' '+rect(x,y,f'(* {float(w)} ({M}FClamp` {fr} 0.0 1.0))',4,c)
GRO=lambda xp,lv: f"({M}SelectFloat` 1.0 ({M}FClamp` (/ {fl(xp)} {fl(need(lv))}) 0.0 1.0) (>= {lv} 100))"
def rtxt(t,x,y,c=WH): return txt(t,f'(- {f(x)} (* 6.0 {fl("("+ST+"Len` "+t+")")}))',y,c)
def meter(x,y,w,fr,c=None):
    c=c or f'({M}SelectColor` {col("6ee07a")} ({M}SelectColor` {col("ffd65a")} {col("ff5a6a")} (> {fr} 0.22)) (> {fr} 0.5))'
    return rect(x-1,y-1,w+2,8,SOFT)+' '+rect(x,y,w,6,INK)+' '+rect(x,y,f'(* {float(w)} ({M}FClamp` {fr} 0.0 1.0))',6,c)
def meterv(x,y,w,fr):
    c=f'({M}SelectColor` {col("6ee07a")} ({M}SelectColor` {col("ffd65a")} {col("ff5a6a")} (> {fr} 0.22)) (> {fr} 0.5))'
    return rect(x-1,f'(- {y} 1.0)',w+2,8,SOFT)+' '+rect(x,y,w,6,INK)+' '+rect(x,y,f'(* {float(w)} ({M}FClamp` {fr} 0.0 1.0))',6,c)
def midy(t,w): return f'(- 187.0 (* 5.5 {fl(f"(+ {si(1,0,f"(> ({ST}Len` {t}) {w})")} {si(1,0,f"(> ({ST}Len` {t}) {2*w})")})")}))'
STY=[0,0,0,0,0,5, 2,5,2,1,1,0, 2,5,2,2,5,2, 2,5,5,3,3,5, 0,1,0,0,1,0, 4,4,4,5,4,4, 0,0,5,1,4,4, 3,5,3,1,3,1, 0,1,0,4,0, 3,0,5,1,2]
assert len(STY)==58
def walker(row,dirx,fr,x,y,sz=32): return spr('T_PocketWalkers',(x-4 if not isinstance(x,str) else f'(- {x} 4.0)' if sz==32 else f"(- {x} {sf(0.0,4.0,'_kid')})"),y,sz,sz,f'(/ (+ (* {fl(dirx)} 3.0) {fl(fr)}) 12.0)',row/72 if not isinstance(row,str) else row,1/12,1/72)
MARCH=lambda sp=3.2: sel(mod(tr(f"(* {sp} {P('Clock')})"),4),[0,1,0,2])
def mini(sp,dirx,x,y,sz=32,c=W_,fr=0): return spr('T_PocketMinis',x,y,sz,sz,f"(/ {fl('(+ (+ (* 12 '+mod(sp,4)+') (* 3 '+str(dirx)+')) '+str(fr)+')')} 48.0)",f"(/ {fl(div(sp,4))} 65.0)",1/48,1/65,c)
def lerp(a,b): return f'(* 16.0 ({M}Lerp` {fl(P(a))} {fl(P(b))} _t))'
IN=lambda a:f"(== {P('Area')} {a})"
def npcs(cmp):
    X="(+ _ox (* 16.0 "+fl(pa('NX','_k'))+"))"; Y="(+ _oy (* 16.0 "+fl(pa('NY','_k'))+"))"
    return f'''(for _q (range ({AR}Array_Length` {P("NHere")}))
    (bind _k {pa('NHere','_q')})
    (bind _am (== {P('AmbI')} (+ _k 1)))
    (bind _st {sf(f"(* 16.0 ({M}FClamp` (* 6.0 (- {P('AmbT')} 0.7)) 0.0 {fl(P('AmbD'))}))",0.0,'_am')})
    (bind _wm (and (== {P('WanI')} (+ _k 1)) (< {P('WanT')} 1.0)))
    (bind _wk {sf(f"(* -16.0 (- 1.0 {P('WanT')}))",0.0,'_wm')})
    (bind _ox (+ (* _st {fl(P('AmbX'))}) (* _wk {fl(P('WanX'))}))) (bind _oy (+ (* _st {fl(P('AmbY'))}) (* _wk {fl(P('WanY'))})))
    (if ({cmp} _py {Y})
      {spr('T_PocketTiles',f"(- {X} 4.0)",f"(+ {Y} 8.0)",24,8,112/256,0,24/256,.25)}
      (bind _face {si(si(2,si(1,si(0,3,f"(> {P('AmbY')} 0)"),f"(< {P('AmbX')} 0)"),f"(> {P('AmbX')} 0)"),si(sel(P('Dir'),[3,2,1,0]),pa('NF','_k'),f"(== {P('TalkTo')} (+ _k 1))"),'_am')})
      (bind _pace (and _am (and (> _st 0.0) (and (!= {P('Mode')} 3) (!= {P('Mode')} 5)))))
      (bind _dead (and (and (>= _k 89) (<= _k 93)) (> {pa('Beat',f"({M}Clamp` (- _k 31) 0 62)")} 0)))
      (bind _kid (== {pa('Kid','_k')} 1))
      (if _dead
        {rect(f"(+ {X} 6.0)",f"(+ {Y} 0.0)",4,9,INK)} {rect(f"(+ {X} 7.0)",f"(+ {Y} 1.0)",2,7,col('fff4dc'))} {rect(f"(+ {X} 7.0)",f"(- {Y} 3.0)",2,3,col('ffc04a'))}
        (for _f (range 4) {rect(f"(+ {X} (+ -1.0 (* 5.0 {fl('_f')})))",f"(+ {Y} 6.0)",3,3,col('ff7ac8'))} {rect(f"(+ {X} (* 5.0 {fl('_f')}))",f"(+ {Y} 7.0)",1,1,col('fff6a0'))} {rect(f"(+ {X} (* 5.0 {fl('_f')}))",f"(+ {Y} 9.0)",1,3,col('3c9a5c'))})
        (else {walker('(/ '+fl(pa('NR','_k'))+' 72.0)','_face',si(sel(mod(tr('(* 9.0 '+P('Clock')+')'),4),[0,1,0,2]),0,'(or _pace _wm)'),X,f"(- {Y} {sf(10.0,18.0,'_kid')})",sf(24.0,32.0,'_kid'))}))
      (if (and _am (and (== {P('Mode')} 13) (< {P('AmbT')} 0.8)))
        {rect(f"(+ {X} 1.0)",f"(- {Y} 34.0)",14,15,INK)} {rect(f"(+ {X} 2.0)",f"(- {Y} 33.0)",12,13,W_)} {rect(f"(+ {X} 7.0)",f"(- {Y} 31.0)",2,6,col('ff2e88'))} {rect(f"(+ {X} 7.0)",f"(- {Y} 23.0)",2,2,col('ff2e88'))})))'''
def mapch(x,y): return f'({ST}FindSubstring` "gpavsc" ({ST}GetSubstring` {P("Sol")} (+ (* {y} 64) {x}) 1) false false 0)'
CARS_=[(11,12,0),(21,13,1),(51,12,2),(42,26,2),(8,27,3)]
SFX=('_Sp','','_Au','_Wi')
def bysea(t): return f'(select `int` {P("Season")} '+' '.join(f':`{k}` "{R}Sprites/{t}{q}.{t}{q}"' for k,q in enumerate(SFX))+' :!type "Texture2D Object Reference")'
def seas(x,t): a=f'"{R}Sprites/{t}.{t}"'; assert x.count(a)==1; return x.replace(a,bysea(t))
def front(x,y): return seas(f'''(if (>= {mapch(P(x),P(y))} 0) {spr('T_PocketTiles',f"(* 16.0 {fl(P(x))})",f"(* 16.0 {fl(P(y))})",16,16,f"(/ {fl(si(11,mapch(P(x),P(y)),f'(== {mapch(P(x),P(y))} 5)'))} 16.0)",0,1/16,.5)})''','T_PocketTiles')
def pa(a,i): return f'({AR}Array_Get` {P(a)} {i})'
def menu(cur):
    return f"""{rect(196,177,1,28,SOFT)}
      (for _i (range 6)
        (`self.Text` {sel('_i',['Fight','Items','Magic','Spark','Team','Run'],'String')} (+ 214.0 (* 58.0 {fl(mod('_i',3))})) (+ 179.0 (* 16.0 {fl(div('_i',3))})) ({M}SelectColor` {GO} ({M}SelectColor` {DIM} {WH} (and (not {HUMP}) (== _i 2))) (== _i {cur})) 99 999))
      {rect(247,198,7,1,CY)} {rect(248,199,5,1,CY)} {rect(249,200,3,1,CY)} {rect(250,201,1,1,CY)}
      {ptr(f"(+ 202.0 (* 58.0 {fl(mod(cur,3))}))",f"(+ 179.0 (* 16.0 {fl(div(cur,3))}))")}"""
def plen(): return f'({AR}Array_Length` {P("PHP")})'
def rlen(): return f'({AR}Array_Length` {P("SHP")})'
def ecol(i): return f"(select `int` {i} "+' '.join(f':`{k}` {col(c)}' for k,c in enumerate(ECOL))+' :!type "LinearColor Structure")'
def orbs(x,y): # ten jacket orbs in two rows of five; one lights up for each team member, in its element colour
    return f'''(for _o (range 10)
      (if (< _o {plen()})
        {spr('T_PocketHunter',f"(+ {x} (* 5.0 {fl(mod('_o',5))}))",f"(+ {y} (* 6.0 {fl(div('_o',5))}))",4,4,160/176,0,4/176,.05,ecol(pa('Elem',pa('PSpecies','_o'))))}
        (else {spr('T_PocketHunter',f"(+ {x} (* 5.0 {fl(mod('_o',5))}))",f"(+ {y} (* 6.0 {fl(div('_o',5))}))",4,4,164/176,0,4/176,.05)})))'''
def gear(i,x,y,sz=32,c=W_): return spr('T_PocketGear',x,y,sz,sz,f"(/ {fl(mod(i,8))} 8.0)",f"(/ {fl(div(i,8))} 3.0)",1/8,1/3,c)
def arm(i,x,y,w=48,c=W_,flip=False): return spr('T_PocketArms',x,y,w,w*2/3,f"(/ {fl(('(+ 1 '+mod(i,8)+')') if flip else mod(i,8))} 8.0)",f"(/ {fl(div(i,8))} 8.0)",(-1 if flip else 1)/8,1/8,c)
def held(row,t): return spr('T_PocketStyleArmed','X','Y',80,80,f"(/ (+ (* 4.0 {fl(mod(row,4))}) {fl('View')}) 16.0)",f"(/ {fl(div(row,4))} 33.0)",1/16,1/33,t)
def folk(i,x,y,c=W_): return spr('T_PocketFolk',x,y,80,80,f"(/ {fl(mod(i,6))} 6.0)",f"(/ {fl(div(i,6))} 8.0)",1/6,1/8,c)
def look(i): return pa('Look',i)
def rows():
    L=look; clip=f"(or (and (>= {L(4)} 1) (<= {L(4)} 5)) (and (>= {L(4)} 8) (<= {L(4)} 10)))"; piece=lambda i,n,a,b,n2=99,c=0,n3=99,d=0: f"(+ {si(a,si(b,si(c,d,f'(< {L(i)} {n3})') if d else c,f'(< {L(i)} {n2})'),f'(< {L(i)} {n})') if c else si(a,b,f'(< {L(i)} {n})')} {L(i)})"   # new pieces live on rows 72-95
    tint=f"(select `int` {L(3)} "+' '.join(f':`{k}` {col(c)}' for k,c in enumerate(['3c2e30','74462f','d29a52','9a3450','b85c30','e6e2de']))+' :!type "LinearColor Structure")'
    body=[(f"(+ (* 6 {L(0)}) {L(1)})",W_),(piece(7,6,58,80,9,99,13,109),W_),(piece(6,8,50,74,12,91),f'({M}SelectColor` {W_} (`KismetMathLibrary.MakeColor` 1.0 1.0 1.0 0.0) (< {L(5)} 20))'),(piece(5,10,40,62,20,76,27,85),W_)]
    over=[(f"(+ {si(22,12,clip)} {L(2)})",tint),(piece(8,8,64,85),W_),(piece(4,8,32,81),W_)]
    return body,over
def KT(h): return f'({M}Multiply_LinearColorLinearColor` {col(h)} (`local.Lite`))'
def KL(h): return f'({M}Multiply_LinearColorLinearColor` {col(h)} Lite)'
def MVT(m): return ss('"hits harder"',ss('"blocks a hit"',cat(st(pa('MoveP',m)),ss('" drain "',ss('" daze "','"  "',f"(== {pa('MoveD',m)} 4)"),f"(== {pa('MoveD',m)} 1)"),st(pa('MoveA',m)),'"%"'),f"(== {pa('MoveD',m)} 3)"),f"(== {pa('MoveD',m)} 2)")
_rpy=[200,280,360,450,550,650,780,900,1050,1200]; _mpn=['Drumhollow','Blossom Ferry','Cobblecrest','Coral Quay','Emberdune','Moonmere','Skyreach','Gonggorge','Thornwick','Frostfang']
TRN=[d_+' Trophy' for d_ in DOJN]+['Zuri of the Hokage San','Malik of the Hokage San','Ife of the Hokage San','Old Summit Trophy','Champion Trophy']
TRW=[f'Beat {MAST[k_]} (level {RIVALS[k_][1]}) at the {DOJN[k_]} Dojo in {_mpn[k_]}.' for k_ in range(10)]+['Beat Zuri (level 40) on the first floor of the pagoda in Lotus Heights.','Beat Malik (level 44) on the second floor of the pagoda.','Beat Ife (level 48) at the top of the pagoda.','Catch Monolo at the stone ring on Old Summit.','Beat Pops (level 50) in the cave behind the barred door.']
TRG=[f'Deth $ {_rpy[k_]}. Opens the road to {_mpn[k_+1]}.' for k_ in range(9)]+[f'Deth $ {_rpy[9]}. Opens the pagoda if you hold all ten.','Deth $ 2000. Opens the second floor.','Deth $ 2500. Opens the top floor.','Deth $ 4000. Opens the barred door.','A legend at your side.','Deth $ 10000. Nobody is left to beat.']
def trophy(i,x,y,c=W_): return spr('T_PocketTrophies15',x,y,16,16,f"(/ {fl(i)} 15.0)",0,1/15,1,c)
def vehicle(k,d,x,y,sz=48):
    c_=pa('RideC',k); return spr('T_PocketRides',x,y,sz,sz,f"(/ {fl(f'(+ {d} (* 4 {mod(c_,3)}))')} 12.0)",f"(/ {fl(f'(+ {k} (* 5 {div(c_,3)}))')} 10.0)",1/12,1/10)
def rolling(k,d,x,y,sz=48):
    c_=pa('RideC',k); n=f"(+ (* 4 (+ {k} (* 3 (+ {c_} (* 6 (- _turn 1)))))) {d})"
    return f"""(bind _turn {si(mod(tr('(* 4.0 '+P('MoveT')+')'),4),0,f"(and {P('Moving')} (< {k} 3))")})
        (if (> _turn 0) {spr('T_PocketSpin',x,y,sz,sz,f"(/ {fl(mod(n,16))} 16.0)",f"(/ {fl(div(n,16))} 14.0)",1/16,1/14)} (else {vehicle(k,d,x,y,sz)}))"""
TT=P('TripT')
def rider(row,t): return spr('T_PocketHeroCast','X','Y',80,'Cut',f"(/ (+ (* 3.0 {fl(mod(row,3))}) 2.0) 9.0)",f"(/ {fl(div(row,3))} 44.0)",1/9,'(/ Cut 4224.0)',t)
def legs(row,t): return spr('T_PocketStyleRide','X','Y',32,'Long','(/ '+fl('Cell')+' 24.0)',f"(/ (+ 24.0 (* 32.0 {fl(row)})) 4224.0)",1/24,8/4224,t)
def topper(row,t): return spr('T_PocketStyleRide','X','Y',32,32,'(/ '+fl('Cell')+' 24.0)',f"(/ {fl(row)} 132.0)",1/24,1/132,t)
def roadside(n,v0,h,y,f,c,k=1.0): # scenery that scrolls with the distance driven
    return f"""(bind _r{n} ({M}FMod` (* _dd {f}) {512.0*k}))
    (for _j{n} (range 3) {spr('T_PocketRoad',f"(- (+ -256.0 (* {512.0*k} {fl(f'_j{n}')})) _r{n})",y,512*k,h*k,0,v0,1,h/448,c)})"""
def layer(y0,h,y,spd,c,k=1.0,x0=-1024): # one endless strip of scenery
    return f"""(bind _o{y0} ({M}FMod` (* {TT} {spd}.0) {512*k}))
    (for _i{y0} (range 4) {spr('T_PocketTrip',f"(- (+ -768.0 (* {512*k} {fl(f'_i{y0}')})) _o{y0})",y,512*k,h*k,0,y0/1280,1,h/1280,c)})"""
def tx(l): return ' '.join(f':`{k}` "{R}Sprites/{n}.{n}"' for k,n in enumerate(l))+' :!type "Texture2D Object Reference"'
MAPS=['T_PocketMap','T_PocketCity','T_PocketHeights','T_PocketInside','T_PocketRooms7']+['T_PocketTown%d'%i for i in range(10)]+['T_PocketCaves%d'%i for i in range(4)]+['T_PocketRuins0','T_PocketRuins1']+['T_PocketRoute%d'%i for i in range(5)]+['T_PocketRooms%d'%i for i in range(7)]+['T_PocketHalls%d'%i for i in range(10)]
OVER=['T_PocketOver','T_PocketCityOver','T_PocketHeightsOver','T_PocketOver','T_PocketOver']+['T_PocketTownOver%d'%i for i in range(10)]+['T_PocketOver']*6+['T_PocketRouteOver%d'%i for i in range(5)]
def small(row,t): return spr('T_PocketStyle','X','Y',32,32,'(/ '+fl('Cell')+' 12.0)',f"(/ {fl(row)} 132.0)",1/12,1/132,t)
def big(row,t): return spr('T_PocketStyleBig','X','Y','(* 80.0 K)','(* 80.0 K)',f"(/ (+ (* 2.0 {fl(mod(row,4))}) {fl('Back')}) 8.0)",f"(/ {fl(div(row,4))} 33.0)",1/8,1/33,t)
HUMP=f"(and (> {P('Duel')} 0) (or (<= {P('Duel')} 13) (and (>= {P('Duel')} 59) (<= {P('Duel')} 63))))"
def cast(row,t): return spr('T_PocketHeroCast','X','Y',80,96,f"(/ (+ (* 3.0 {fl(mod(row,3))}) {fl('View')}) 9.0)",f"(/ {fl(div(row,3))} 44.0)",1/9,1/44,t)
fx=lambda n:f"(== {P('BtlFx')} {n})"
FT=P('FxT')
CTX='pawn'
D['BP_PocketHUD']=f'''
(event `self.ReceiveDrawHUD`
  (params (SizeX) (SizeY))
  {ME}
  (if _okm
    (`self.Tints`)
    {s('UpK',P('UpM'))} {s('UpOn',f"(and (not {P('Phone')}) (!= {P('UpM')} 2))")}
    ; A 384 x 216 virtual screen, scaled by whole numbers so pixels stay square
    {s('S',mx(1.0,f"({M}Conv_IntToDouble` ({M}FFloor` {mn('(/ ('+M+'Conv_IntToDouble` SizeX) 384.0)','(/ ('+M+'Conv_IntToDouble` SizeY) 216.0)')}))"))}
    (if {P('TOn')} {s('S',mx(1.0,f"(* 0.5 ({M}Conv_IntToDouble` ({M}FFloor` (* 2.0 {mn('(/ ('+M+'Conv_IntToDouble` SizeX) 496.0)','(/ ('+M+'Conv_IntToDouble` SizeY) 216.0)')}))))"))})
    {s('VW',f"(/ ({M}Conv_IntToDouble` SizeX) {v('S')})")} {s('VH',f"(/ ({M}Conv_IntToDouble` SizeY) {v('S')})")}
    {s('Ox',0.0)} {s('Oy',0.0)}
    {rect(0,0,v('VW'),v('VH'),INK)}
    (if (and (and (!= {P('Mode')} 2) (!= {P('Mode')} 20)) (not {P('TripFull')})) (`self.DrawWorld`))
    {s('Ox',f"({M}Conv_IntToDouble` ({M}FFloor` (* 0.5 (- ({M}Conv_IntToDouble` SizeX) (* 384.0 {v('S')})))))")}
    {s('Oy',f"({M}Conv_IntToDouble` ({M}FFloor` (* 0.5 (- ({M}Conv_IntToDouble` SizeY) (* 216.0 {v('S')})))))")}
    (switch `int` {P('Mode')}
      (:`0` (`self.DrawTitle`) (`self.DrawViz` 322.0 6.0))
      (:`1` (`self.DrawRegion`) (`self.DrawClock`) (`self.DrawGoal`) (`self.DrawViz` 322.0 32.0) (`self.DrawSaveBad`))
      (:`2` (`self.DrawBattle`) (if (and (!= {P('Phase')} 4) (!= {P('Phase')} 9)) (`self.DrawViz` {sf(164.0,322.0,HUMP)} 6.0)))
      (:`3` (`self.DrawViz` 322.0 32.0) {box(20,164,344,46)} {txt(P('Line'),30,173,WH,53,tr(f"(* 45.0 {P('QT')})"))}
        (if (> (* 45.0 {P('QT')}) {fl(f'({ST}Len` {P("Line")})')}) {spr('T_PocketTiles',346,f"(+ 195.0 (* 1.5 {sin('(* 6.0 '+P('Clock')+')')}))",10,10,160/256,0,16/256,.5)}))
      (:`4` (`self.DrawMenu`))
      (:`5` (`self.DrawFade`))
      (:`6` (`self.DrawEnd`))
      (:`7` (`self.DrawStyle`))
      (:`8` (`self.DrawShop`))
      (:`9` (`self.DrawMap`))
      (:`10` (if (> {P('PKind')} 0) (`self.DrawTrial`) (else (`self.DrawPuzzle`))))
      (:`11` (`self.DrawSplash`))
      (:`12` (`self.DrawScene`))
      (:`13` (`self.DrawClock`) (`self.DrawViz` 322.0 32.0))
      (:`14` (if (> ({AR}Array_Length` {P('GMix')}) 0) (if (<= {pa('GMix',0)} -9) (`self.DrawHatch`) (elif (!= {pa('GMix',0)} -1) (`self.DrawFuse`)) (else (`self.DrawGrow`)))))
      (:`15` (`self.DrawMusic`))
      (:`16` (`self.DrawName`))
      (:`17` (`self.DrawPick`))
      (:`18` (`self.DrawTrip`))
      (:`19` (`self.DrawCards`))
      (:`20` (`self.DrawVoyage`))
      (:`21` (`self.DrawNest`)))
    (if {P('TOn')} (`self.DrawTouch`))
    (if (and (and (!= {P('Mode')} 11) (!= {P('Mode')} 16)) (or (> {P('PadT')} 0.0) (and (== {P('Mode')} 4) (and (== {P('Sub')} 0) (== {P('Cursor')} 7)))))
      (bind _nm {ss(P('PadName'),ss('"Touch buttons"','"Keyboard and mouse"',f"(== {P('PadIn')} 2)"),f"(== {P('PadIn')} 1)")})
      (bind _w (+ 34.0 (* 6.0 {fl(f'({ST}Len` _nm)')})))
      (bind _px {sf(6.0,'(- 192.0 (* 0.5 _w))',f"(== {P('Mode')} 4)")}) (bind _py {sf(4.0,'4.0',f"(== {P('Mode')} 4)")})
      {box('_px','_py','_w',22)}
      ; a small controller, keyboard or finger
      (if (== {P('PadIn')} 1) {rect('(+ _px 8.0)','(+ _py 8.0)',14,6,GO)} {rect('(+ _px 7.0)','(+ _py 10.0)',4,6,GO)} {rect('(+ _px 19.0)','(+ _py 10.0)',4,6,GO)} {rect('(+ _px 10.0)','(+ _py 10.0)',2,2,INK)} {rect('(+ _px 17.0)','(+ _py 10.0)',2,2,INK)}
        (elif (== {P('PadIn')} 0) {rect('(+ _px 7.0)','(+ _py 7.0)',16,9,GO)} {' '.join(rect(f'(+ _px {9+3*k}.0)','(+ _py 9.0)',2,2,INK) for k in range(4))} {rect('(+ _px 10.0)','(+ _py 13.0)',10,1,INK)})
        (else {rect('(+ _px 11.0)','(+ _py 5.0)',8,12,GO)} {rect('(+ _px 12.0)','(+ _py 7.0)',6,7,INK)}))
      {txt('_nm','(+ _px 27.0)','(+ _py 7.0)',WH)})))
(fn `Rect`
  (params (X :type Float) (Y :type Float) (W :type Float) (H :type Float) (Tint :type "LinearColor Structure"))
  (`self.DrawRect` ({M}Multiply_LinearColorLinearColor` Tint ({M}MakeColor` (- 1.0 {v('Shade')}) (- 1.0 {v('Shade')}) (- 1.0 {v('Shade')}) 1.0)) (+ {v('Ox')} (* X {v('S')})) (+ {v('Oy')} (* Y {v('S')})) (* W {v('S')}) (* H {v('S')})))
(fn `Plain`
  (params (Tex :type "Texture2D Object Reference") (X :type Float) (Y :type Float) (W :type Float) (H :type Float) (U :type Float) (V :type Float) (UW :type Float) (VH2 :type Float) (Tint :type "LinearColor Structure"))
  (`self.DrawTexture` Tex (+ {v('Ox')} (* X {v('S')})) (+ {v('Oy')} (* Y {v('S')})) (* W {v('S')}) (* H {v('S')}) U V UW VH2 ({M}Multiply_LinearColorLinearColor` Tint ({M}MakeColor` (- 1.0 {v('Shade')}) (- 1.0 {v('Shade')}) (- 1.0 {v('Shade')}) 1.0)) "BLEND_Translucent"))(fn `Sprite`
  (params (Tex :type "Texture2D Object Reference") (X :type Float) (Y :type Float) (W :type Float) (H :type Float) (U :type Float) (V :type Float) (UW :type Float) (VH2 :type Float) (Tint :type "LinearColor Structure"))
  (bind (_cr _cg _cb _ca) (`break LinearColor` Tint))
  (if (and {v('UpOn')} (>= _ca 0.999)) (`self.Smooth` Tex X Y W H U V UW VH2 Tint)
    (else (`self.Plain` Tex X Y W H U V UW VH2 Tint))))
(fn `Smooth`
  (params (Tex :type "Texture2D Object Reference") (X :type Float) (Y :type Float) (W :type Float) (H :type Float) (U :type Float) (V :type Float) (UW :type Float) (VH2 :type Float) (Tint :type "LinearColor Structure"))
  (locals (Ti :type Integer) (Ci :type Integer) (Ki :type Integer) (Mi :type Integer))
  (if (or (> ({AR}Array_Length` {v('UpTint')}) 250) (> ({AR}Array_Length` {v('UpKey')}) 900)) ({AR}Array_Clear` {v('UpTint')}) ({AR}Array_Clear` {v('UpKey')}) ({AR}Array_Clear` {v('UpMat')}))
  (set `local.Ti` ({AR}Array_Find` {v('UpTex')} Tex)) (if (< (`local.Ti`) 0) (set `local.Ti` ({AR}Array_Add` {v('UpTex')} Tex)))
  (set `local.Ci` ({AR}Array_Find` {v('UpTint')} Tint)) (if (< (`local.Ci`) 0) (set `local.Ci` ({AR}Array_Add` {v('UpTint')} Tint)))
  (set `local.Ki` (+ (+ (* 1000000 {v('UpK')}) (* 512 (`local.Ti`))) (+ (* 2 (`local.Ci`)) {si(1,0,'(> '+v('Shade')+' 0.0)')})))
  (set `local.Mi` ({AR}Array_Find` {v('UpKey')} (`local.Ki`)))
  (if (< (`local.Mi`) 0)
    (if (== {v('UpK')} 3) (set `self.UpNew` (`KismetMaterialLibrary.CreateDynamicMaterialInstance` "{R}Materials/M_PocketFsr.M_PocketFsr"))
      (elif (== {v('UpK')} 4) (set `self.UpNew` (`KismetMaterialLibrary.CreateDynamicMaterialInstance` "{R}Materials/M_PocketNis.M_PocketNis")))
      (else (set `self.UpNew` (`KismetMaterialLibrary.CreateDynamicMaterialInstance` "{R}Materials/M_PocketUp.M_PocketUp"))))
    (bind _mat {v('UpNew')})
    (`MaterialInstanceDynamic.SetTextureParameterValue` "Tex" Tex :`self` _mat) (`MaterialInstanceDynamic.SetVectorParameterValue` "Tint" Tint :`self` _mat) (`MaterialInstanceDynamic.SetScalarParameterValue` "Dark" {sf(1.0,0.0,'(> '+v('Shade')+' 0.0)')} :`self` _mat)
    ({AR}Array_Add` {v('UpMat')} _mat) (set `local.Mi` ({AR}Array_Add` {v('UpKey')} (`local.Ki`))))
  (bind _tw ({M}Conv_IntToDouble` (`Texture2D.Blueprint_GetSizeX` Tex))) (bind _th ({M}Conv_IntToDouble` (`Texture2D.Blueprint_GetSizeY` Tex)))
  (`self.DrawMaterial` ({AR}Array_Get` {v('UpMat')} (`local.Mi`)) (+ {v('Ox')} (* X {v('S')})) (+ {v('Oy')} (* Y {v('S')})) (* W {v('S')}) (* H {v('S')}) (* _tw (- U 0.5)) (* _th (- V 0.5)) (* _tw UW) (* _th VH2)))

(fn `Panel`
  (params (X :type Float) (Y :type Float) (W :type Float) (H :type Float))
  {rect('(+ X 2.0)','(+ Y 3.0)','W','H',col('0a0820',.45))}
  {rect('(+ X 1.0)','Y','(- W 2.0)','H',INK)} {rect('X','(+ Y 1.0)','W','(- H 2.0)',INK)}
  {rect('(+ X 2.0)','(+ Y 2.0)','(- W 4.0)','(- H 4.0)',EDGE)}
  {rect('(+ X 3.0)','(+ Y 3.0)','(- W 6.0)','(- H 6.0)',PAN)}
  {rect('(+ X 3.0)','(+ Y 3.0)',26,1,CY)} {rect('(+ X 3.0)','(+ Y 3.0)',1,10,CY)})
(fn `Text`
  (params (Str :type String) (X :type Float) (Y :type Float) (Tint :type "LinearColor Structure") (Wrap :type Integer) (Shown :type Integer))
  (locals (Col :type Integer) (Row :type Integer) (Ch :type Integer) (Nxt :type Integer) (Sz :type Float) (Say :type String))
  (set `local.Sz` {v('TextSize')})
  (set `local.Say` Str)
  (if ({ST}Contains` Str "^") {ME} (set `local.Say` ({ST}Replace` ({ST}Replace` ({ST}Replace` ({ST}Replace` ({ST}Replace` ({ST}Replace` ({ST}Replace` ({ST}Replace` Str "^E" {ss(pa('KeyH',4),sel(P("PadK"),['E', 'À', 'Ä', 'Á', 'E'],'String'),f'(== {P("PadK")} 0)')}) "^X" {ss(pa('KeyH',5),sel(P("PadK"),['X', 'Á', 'Å', 'À', 'X'],'String'),f'(== {P("PadK")} 0)')}) "^R" {ss(pa('KeyH',7),sel(P("PadK"),['R', 'Ã', 'Ç', 'Â', 'R'],'String'),f'(== {P("PadK")} 0)')}) "^T" {ss(pa('KeyH',6),sel(P("PadK"),['Tab', 'Ì', 'Ì', '+', 'TAB'],'String'),f'(== {P("PadK")} 0)')}) "^S" {ss(pa('KeyH',8),sel(P("PadK"),['Shift', 'RT', 'R2', 'ZR', 'RUN'],'String'),f'(== {P("PadK")} 0)')}) "^M" {ss(pa('KeyH',9),sel(P("PadK"),['WASD', 'Stick', 'Stick', 'Stick', 'Arrows'],'String'),f'(== {P("PadK")} 0)')}) "^H" {ss(pa('KeyH',10),sel(P("PadK"),['A/D', 'ÈÉ', 'ÈÉ', 'ÈÉ', 'ÈÉ'],'String'),f'(== {P("PadK")} 0)')}) "^V" {ss(pa('KeyH',11),sel(P("PadK"),['W/S', 'ÊË', 'ÊË', 'ÊË', 'ÊË'],'String'),f'(== {P("PadK")} 0)')})))
  (for _i (range ({ST}Len` (`local.Say`)))
    (if (< _i Shown)
      (set `local.Ch` (- ({ST}GetCharacterAsNumber` (`local.Say`) _i) 32))
      (if (>= (`local.Ch`) 160) (set `local.Ch` (- (`local.Ch`) 64)))
      (if (== (`local.Ch`) 0)
        ; Break the line when the next word would not fit
        (set `local.Nxt` ({ST}FindSubstring` (`local.Say`) " " false false (+ _i 1)))
        (if (< (`local.Nxt`) 0) (set `local.Nxt` ({ST}Len` (`local.Say`))))
        (if (> (+ (`local.Col`) (- (`local.Nxt`) _i)) Wrap)
          (set `local.Col` 0) (set `local.Row` (+ (`local.Row`) 1))
          (else (set `local.Col` (+ (`local.Col`) 1))))
        (else
          {spr('T_PocketFont',f"(+ X (* (* 6.0 {fl('(`local.Col`)')}) (`local.Sz`)))",f"(+ Y (* (* 11.0 {fl('(`local.Row`)')}) (`local.Sz`)))",'(* 8.0 (`local.Sz`))','(* 8.0 (`local.Sz`))',f"(/ {fl(mod('(`local.Ch`)',16))} 16.0)",f"(/ {fl(div('(`local.Ch`)',16))} 8.0)",1/16,1/8,'Tint').replace('`self.Sprite`','`self.Plain`')}
          (set `local.Col` (+ (`local.Col`) 1)))))))
; The hunter from the waist up, sitting or standing in a vehicle
(fn `RiderMini`
  (params (X :type Float) (Y :type Float) (Cut :type Float))
  {ME}
  {' '.join(rider(*z).replace("80.0 Cut","36.0 (* 0.45 Cut)") for z in rows()[0]+rows()[1])})
(fn `Rider`
  (params (X :type Float) (Y :type Float) (Cut :type Float))
  {ME}
  {' '.join(rider(*z) for z in rows()[0]+rows()[1])})
; Take off from, and land in, the real town
(fn `TripTown`
  (params (X :type Float) (Y :type Float))
  {ME}
  (bind _c {pa('RideC',4)}) (bind _in (>= {TT} 6.6))
  (bind _k {sf(f"(- 1.0 {c01(f'(/ (- {TT} 6.6) 1.8)')})",c01(f'(/ (- {TT} 0.3) 2.1)'),'_in')})
  (bind _e (* _k _k))
  (bind _roll {c01(f"(/ (- {TT} 8.6) 0.9)")})
  (bind _d {si(si(2,0,'(> _roll 0.0)'),3,'_in')})
  (bind _sz (+ 56.0 (* 64.0 _e)))
  (bind _x (+ X (+ 8.0 (* 330.0 (* _roll _roll))))) (bind _y (- (+ Y 4.0) (* 260.0 _e)))
  {spr('T_PocketRides','(+ (- _x 24.0) (* 46.0 _e))','(- (+ _y (* 40.0 _e)) 26.0)',48,48,f"(/ {fl(f'(+ _d (* 4 {mod("_c",3)}))')} 12.0)",f"(/ {fl(f'(+ 4 (* 5 {div("_c",3)}))')} 10.0)",1/12,1/10,col('08060a',.35))}
  {spr('T_PocketRides','(- _x (* 0.5 _sz))','(- _y (* 0.62 _sz))','_sz','_sz',f"(/ {fl(f'(+ _d (* 4 {mod("_c",3)}))')} 12.0)",f"(/ {fl(f'(+ 4 (* 5 {div("_c",3)}))')} 10.0)",1/12,1/10)}
  ; dust kicked up on the ground
  (for _i (range 8)
    (bind _q ({M}FMod` (+ (* 2.2 {TT}) (* 0.37 {fl('_i')})) 1.0))
    (if (< _e 0.10) {rect(f"(+ (- _x 22.0) (* 6.0 {fl('_i')}))",'(+ (+ Y 12.0) (* 5.0 _q))',3,2,f"({M}MakeColor` 1.0 0.95 0.8 (* 0.6 (- 1.0 _q)))")})))
; Sky, clouds and land or sea sliding by, with the hunter and the lead Beastkin aboard
(fn `DrawTrip`
  {ME}
  (bind _sea (== {P('Slot')} 1)) (bind _own (== {P('Slot')} 3)) (bind _road (or _own (== {P('Slot')} 0))) (bind _n {P('Night')})
  (bind _lt {LC(LC(W_,col('ffd0b0'),P('Warm')),col('5868b0'),'_n')})
  (bind _ld {sel(P('Season'),[800,160,960,1120],'Float')}) (bind _hb {sel(P('Season'),[864,336,1024,1184],'Float')})
  (bind _hull {LC(W_,col('98a4e0'),'_n')})
  (bind _bus (and (== {P('Slot')} 0) (<= {pa('Rides',2)} 0)))
  (bind _twn {si(si(P('Area'),f"(- {P('Area')} 2)",f"(< {P('Area')} 3)"),si(P('MapFrom'),P('Cursor'),f"(< {TT} 6.6)"),'_own')})
  (bind _hk {si(3,sel(f'({M}Clamp` _twn 0 12)',[3,5,4,3,3,4,0,4,1,4,4,2,4]),f"(and _own (>= {P('Area')} 15))")})
  (bind _hv (/ (* 96.0 {fl(f"(+ (* 5 {sel(P('Season'),[1,0,2,3])}) _hk)")}) 2048.0))
  (if {P('TripFull')}
    {spr('T_PocketTrip',-400,0,1200,216,1/512,560/1280,14/512,216/1280)}
    {spr('T_PocketTrip',-400,0,1200,216,17/512,560/1280,14/512,216/1280,f"({M}MakeColor` 1.0 1.0 1.0 {c01(P('Warm'))})")}
    {spr('T_PocketTrip',-400,0,1200,216,33/512,560/1280,14/512,216/1280,f"({M}MakeColor` 1.0 1.0 1.0 _n)")}
    {rect(-400,-300,1200,301,LC(LC(col('3c8ce0'),col('4c4490'),c01(P('Warm'))),col('0c1030'),'_n'))}
    (if (> _n 0.05) (for _i (range 46) {rect(f"(- (* 1.0 {fl(mod('(* 137 _i)',760))}) 190.0)",f"{fl(mod('(* 53 _i)',104))}",1,1,f"({M}MakeColor` 1.0 1.0 0.9 (* _n (+ 0.55 (* 0.45 {sin(f'(+ (* 2.0 {TT}) {fl("_i")})')}))))")}))
    {spr('T_PocketTrip',300,sf(20.0,'(+ 26.0 (* 60.0 _n))','_sea'),50,50,205/512,439/1280,50/512,50/1280,f"({M}MakeColor` 1.0 1.0 1.0 {c01('(- 1.0 (* 4.0 _n))')})")}
    {spr('T_PocketTrip',300,24,40,40,266/512,444/1280,40/512,40/1280,f"({M}MakeColor` 1.0 1.0 1.0 _n)")}
    {layer(0,64,sf(14.0,40.0,'_sea'),9,'_lt')}
    (if _road
      ; pull away, cruise, then roll to a stop
      (bind _u {mn(f"(- {TT} 6.6)",2.2)})
      (bind _dd {sf(f"(* 54.0 (* {TT} {TT}))",sf(f"(+ 312.0 (* 260.0 (- {TT} 2.4)))","(+ 1404.0 (* 260.0 (- _u (/ (* _u _u) 4.4))))",f"(< {TT} 6.6)"),f"(< {TT} 2.4)")})
      (bind _go {mn(f"(/ {TT} 1.2)",c01(f"(/ (- 8.8 {TT}) 1.6)"))})
      {layer(160,64,92,8,'_lt').replace(f'{160/1280}','(/ _ld 1280.0)').replace('_o160','_orl').replace('_i160','_irl')}
      {rect(-400,154,1200,60,LC(col('4cb078'),col('1c2c54'),'_n'))}
      ; the town slides away behind, or comes into view
      (if (or (< {TT} 2.4) (>= {TT} 6.6))
        (bind _tl {sf(f"(* 0.16 (- _dd 1404.0))","(* 0.16 _dd)",f"(>= {TT} 6.6)")})
        (for _i (range 4) (if (== _hk 5) {spr('T_PocketTrip',"(- (+ -768.0 (* 512.0 "+fl('_i')+")) _tl)",44,512,96,0,'(/ _hb 1280.0)',1,96/1280,'_lt')} (else {spr('T_PocketHarbor',"(- (+ -768.0 (* 512.0 "+fl('_i')+")) _tl)",44,512,96,0,'_hv',1,96/2048,'_lt')}))))
      {roadside(0,f"(/ {fl(P('Season'))} 7.0)",64,92,.55,'_lt')}
      ; wild Beastkins race the car along the bank
      (if (and (>= {TT} 2.4) (< {TT} 6.6)) (for _i (range 3) {mini(sel('_i',[8,30,45]),2,f"(+ (- 330.0 (* 40.0 {fl('_i')})) (* 14.0 {sin(f'(+ (* 1.3 {TT}) {fl("_i")})')}))",f"(- 128.0 (* 5.0 ({M}Abs` {sin(f'(+ (* 9.0 {TT}) {fl("_i")})')})))",c='_lt',fr=MARCH(6))}))
      {roadside(1,256/448,60,150,1.0,'_lt')}
      (bind _cx {sf(f"(+ 40.0 (* 5.6 (* {TT} {TT})))",f"(+ 72.0 (* 9.0 {sin(f'(* 0.9 (- {TT} 2.4))')}))",f"(< {TT} 2.4)")})
      (bind _cy (+ 6.0 (* _go (* 1.1 {sin(f'(* 13.0 {TT})')}))))
      {rect('(+ _cx 28.0)',188,176,5,col('0c0818',.35))}
      ; headlights
      (if (> _n 0.05) (for _i (range 14) {rect(f"(+ (+ _cx 212.0) (* 9.0 {fl('_i')}))",f"(- 146.0 (* 1.0 {fl('_i')}))",9,f"(+ 12.0 (* 3.0 {fl('_i')}))",f"({M}MakeColor` 1.0 0.9 0.55 (* _n (- 0.42 (* 0.03 {fl('_i')}))))")}))
      (if _bus
        (bind _vx (+ _cx 22.0)) (bind _vy (+ _cy 88.0))
        {rect('(+ _vx 11.0)','(+ _vy 21.0)',176,38,col('2c3454'))}
        {spr('T_PocketBattlers','(+ _vx 39.0)','(+ _vy 20.0)',28,28*.9,f"(+ 0.0333333 (/ {fl(mod(pa('PSpecies',0),5))} 5.0))",f"(/ {fl(div(pa('PSpecies',0),5))} 52.0)",-1/30,.9/52,'_hull')}
        (`self.RiderMini` (+ _vx 126.0) (+ _vy 20.0) 60.0)
        {spr('T_PocketHarbor','_vx','_vy',192,98,0,1930/2048,192/512,98/2048,'_hull')}
        (else
      {spr('T_PocketVoyage','_cx','_cy',240,240,f"(/ {fl(pa('RideC',2))} 6.0)",2/3,1/6,1/3,'_hull')}
      {spr('T_PocketBattlers','(+ _cx 32.0)','(+ _cy 80.0)',46,46*.9,f"(+ 0.0333333 (/ {fl(mod(pa('PSpecies',0),5))} 5.0))",f"(/ {fl(div(pa('PSpecies',0),5))} 52.0)",-1/30,.9/52,'_hull')}
      (`self.Rider` (+ _cx 70.0) (+ _cy 68.0) 60.0)
      ; turning wheels
      (for _i (range 10)
        (bind _wa (+ (* 0.05 _dd) (* 1.2566 {fl('_i')})))
        {rect(f"(+ (+ _cx {sf(62.0,168.0,'(< _i 5)')}) (* 6.0 ({M}Cos` _wa)))",f"(+ (+ _cy {sf(162.0,165.0,'(< _i 5)')}) (* 6.0 ({M}Sin` _wa)))",2,2,col('4a4658'))})))
      ; dust and wind
      (for _i (range 10)
        (bind _qd ({M}FMod` (+ (* 1.9 {TT}) (* 0.37 {fl('_i')})) 1.0))
        {rect(f"(- (+ _cx 34.0) (* 60.0 _qd))",f"(- 188.0 (* (+ 4.0 {fl(mod('(* 5 _i)',9))}) _qd))",'(+ 2.0 (* 3.0 _qd))','(+ 2.0 (* 3.0 _qd))',f"({M}MakeColor` 0.95 0.9 0.85 (* _go (* 0.5 (- 1.0 _qd))))")}
        {rect(f"(- 800.0 ({M}FMod` (+ (* 700.0 {TT}) (* 171.0 {fl('_i')})) 1200.0))",f"(+ 24.0 (* 13.0 {fl('_i')}))",30,1,f"({M}MakeColor` 1.0 1.0 1.0 (* 0.28 _go))")})
      {roadside(2,f"(/ (+ 320.0 (* 32.0 {fl(P('Season'))})) 448.0)",32,178,1.7,'_lt')}
    (elif _sea
      (bind _har (or (< {TT} 2.4) (>= {TT} 6.6)))
      (if _har
        ; leaving a harbour slides it away, arriving slides it in
        (bind _sl {sf(f"(* 14.0 (- {TT} 6.6))",f"(* 16.0 {TT})",f"(>= {TT} 6.6)")})
        {rect(-400,118,1200,98,LC(col('3898cc'),col('1c2c60'),'_n'))}
        (for _i (range 4) (if (== _hk 5) {spr('T_PocketTrip',"(- (+ -768.0 (* 512.0 "+fl('_i')+")) _sl)",30,512,96,0,'(/ _hb 1280.0)',1,96/1280,'_lt')} (else {spr('T_PocketHarbor',"(- (+ -768.0 (* 512.0 "+fl('_i')+")) _sl)",30,512,96,0,'_hv',1,96/2048,'_lt')})))
        (if (or (== _hk 5) (< _hk 2))
        {spr('T_PocketTrip',sf('(- 318.0 _sl)','(- 40.0 _sl)',f"(>= {TT} 6.6)"),42,29,64*1.25,168/512,432/1280,25/512,64/1280,'_lt')}
        {rect(sf('(- 300.0 _sl)','(- 22.0 _sl)',f"(>= {TT} 6.6)"),121,66,9,LC(col('8c8098'),col('343860'),'_n'))})
        (else
          {rect(-400,112,1200,104,LC(col('3898cc'),col('1c2c60'),'_n'))}
          {layer(496,48,69,10,'_lt')}
          (for _i (range 3)
            (bind _gx (- (+ 120.0 (* 74.0 {fl('_i')})) (* 11.0 (- {TT} 2.4))))
            {spr('T_PocketTrip','_gx',f"(+ (+ 34.0 (* 9.0 {fl(mod('_i',2))})) (* 5.0 {sin(f'(+ (* 1.7 {TT}) {fl("_i")})')}))",22,16,f"(/ (+ 319.0 (* 24.0 {fl(mod(tr(f'(+ (* 4.0 {TT}) {fl("_i")})'),2))})) 512.0)",452/1280,22/512,16/1280,'_lt')})))
      {layer(224,32,116,26,'_lt')}
      ; wild Beastkins leap beside the boat
      (if (not _har) (for _i (range 3)
        (bind _q (- (/ (- {TT} (+ 2.7 (* 0.9 {fl('_i')}))) 1.3) 0.0))
        (if (and (> _q 0.0) (< _q 1.0))
          (bind _lx (- {sel('_i',[330,268,30],'Float')} (* 40.0 _q))) (bind _ly (- 134.0 (* 172.0 (* _q (- 1.0 _q)))))
          {mini(sel('_i',[72,66,71]),2,'_lx','_ly',c='_lt',fr=0)}
          (for _w (range 6) {rect(f"(+ (+ _lx 6.0) (* 4.0 {fl('_w')}))",f"(- 150.0 (* 26.0 (* {sf('_q','(- 1.0 _q)','(< _q 0.5)')} (- 1.0 (* 0.12 {fl('_w')})))))",2,2,f"({M}MakeColor` 0.9 1.0 1.0 {c01(f'(- 1.0 (* 4.0 {sf("_q","(- 1.0 _q)","(< _q 0.5)")}))')})")}))))
      {layer(256,32,134,48,'_lt')}
      (bind _bx {sf(f"(- 74.0 (* 260.0 (* (- 1.0 {c01(f'(/ (- {TT} 6.6) 2.2)')}) (- 1.0 {c01(f'(/ (- {TT} 6.6) 2.2)')}))))",sf(f"(+ 10.0 (* 62.0 (* {TT} {TT})))",f"(+ 66.0 (* 12.0 {sin(f'(* 0.9 {TT})')}))",f"(< {TT} 2.4)"),f"(>= {TT} 6.6)")})
      (bind _by (+ -30.0 (* 2.6 {sin(f'(* 2.3 {TT})')})))
      ; the pier it leaves from, or ties up to
      (if _har {spr('T_PocketTrip',sf('(- 236.0 _sl)','(- -60.0 _sl)',f"(>= {TT} 6.6)"),126,150,42,0,432/1280,150/512,42/1280,'_lt')})
      {spr('T_PocketVoyage','_bx','_by',240,240,f"(/ {fl(pa('RideC',3))} 6.0)",1/3,1/6,1/3,'_hull')}
      {spr('T_PocketBattlers','(+ _bx 40.0)','(+ _by 84.0)',56,56*.9,f"(+ 0.0333333 (/ {fl(mod(pa('PSpecies',0),5))} 5.0))",f"(/ {fl(div(pa('PSpecies',0),5))} 52.0)",-1/30,.9/52,'_hull')}
      (`self.Rider` (+ _bx 75.0) (+ _by 70.0) 68.0)
      ; wake and spray
      (for _i (range 22)
        (bind _qs ({M}FMod` (+ (* 1.5 {TT}) (* 0.31 {fl('_i')})) 1.0)) (bind _bw (== {mod('_i',2)} 0))
        {rect(sf(f"(+ (+ _bx 196.0) (* 20.0 _qs))",f"(- (+ _bx 26.0) (* 64.0 _qs))",'_bw'),f"(+ (- 155.0 (* {sf('30.0','14.0','_bw')} (* _qs (- 1.0 _qs)))) (* 0.5 {fl(mod('(* 7 _i)',11))}))",3,2,f"({M}MakeColor` 0.92 1.0 1.0 (* 0.9 (- 1.0 _qs)))")})
      {layer(288,48,160,84,'_lt')}
      {rect(-400,206,1200,300,LC(col('206ca4'),col('141c48'),'_n'))})
      (else
        {layer(160,64,152,30,'_lt').replace(f'{160/1280}','(/ _ld 1280.0)')}
        {rect(-400,215,1200,300,LC(col('4cb078'),col('1c2c54'),'_n'))}
        (bind _fx (+ 72.0 (* 16.0 {sin(f'(* 0.8 {TT})')}))) (bind _fy (+ -48.0 (* 7.0 {sin(f'(* 1.5 {TT})')})))
        ; a flock keeps pace for a while
        (for _i (range 3) {mini(sel('_i',[16,135,100]),2,f"(+ (- (* 120.0 (- {TT} 2.4)) (+ 90.0 (* 34.0 {fl('_i')}))) 0.0)",f"(+ (+ 28.0 (* 12.0 {fl('_i')})) (* 5.0 {sin(f'(+ (* 3.0 {TT}) {fl("_i")})')}))",c='_lt',fr=MARCH(6))})
        {spr('T_PocketVoyage','_fx','_fy',240,240,f"(/ {fl(pa('RideC',4))} 6.0)",0,1/6,1/3,'_hull')}
        {spr('T_PocketBattlers','(+ _fx 58.0)','(+ _fy 82.0)',48,48*.75,f"(+ 0.0333333 (/ {fl(mod(pa('PSpecies',0),5))} 5.0))",f"(/ {fl(div(pa('PSpecies',0),5))} 52.0)",-1/30,.75/52,'_hull')}
        (`self.Rider` (+ _fx 78.0) (+ _fy 76.0) 48.0)
        ; the propeller is a flicker at the nose
        (bind _ph (+ 6.0 (* 40.0 ({M}Abs` {sin(f'(* 47.0 {TT})')}))))
        {rect('(+ _fx 206.0)','(- (+ _fy 139.0) (* 0.5 _ph))',3,'_ph',col('3a3844',.9))} {rect('(+ _fx 205.0)','(+ _fy 116.0)',5,46,col('e8f4ff',.22))}
        ; wind
        (for _i (range 9) {rect(f"(- 800.0 ({M}FMod` (+ (* 620.0 {TT}) (* 171.0 {fl('_i')})) 1200.0))",f"(+ 18.0 (* 19.0 {fl('_i')}))",34,1,col('ffffff',.35))})
        {layer(64,96,140,150,LC(W_,'_lt','0.8'),1.0)})))
  ; quick dips to black between shots
  (bind _cut {mx(mx(f"(- 1.0 (* 5.0 ({M}Abs` (- {TT} 2.4))))",f"(- 1.0 (* 5.0 ({M}Abs` (- {TT} 6.6))))"),mx(f"(- 1.0 (* 4.0 {TT}))",f"(* 3.4 (- {TT} 9.2))"))})
  {rect(-400,-300,1200,900,f"({M}MakeColor` 0.0 0.0 0.0 {c01('_cut')})")}
  {rect(-400,-300,1200,312,INK)} {rect(-400,204,1200,400,INK)}
(bind _fr {ss(P('TripFrom'),pa('MapN',P('MapFrom')),'_own')}) (bind _to {ss(P('TripTo'),pa('MapN',P('Cursor')),'_own')})
  (bind _cap {ss(cat('"Leaving "','_fr'),ss(cat('"Next stop: "','_to'),cat('"Welcome to "','_to'),f"(< {TT} 6.6)"),f"(< {TT} {sf(4.4,2.4,'_own')})")})
  (bind _cw (+ 20.0 (* 6.0 {fl(f'({ST}Len` _cap)')})))
  {box('(- 192.0 (* 0.5 _cw))',18,'_cw',20)} {txt('_cap','(+ (- 192.0 (* 0.5 _cw)) 10.0)',24,GO)}
  {txt(q('^X skip'),330,206,SOFT)})
; Maps come in four seasons; rooms, caves and ruins stay as they are
(fn `Ground`
  {ME}
  (switch `int` {P('Season')}
    {' '.join(f'(:`{k}` (`self.Sprite` (select `int` {P("Area")} {tx([n+q if n.startswith(("T_PocketMap","T_PocketCity","T_PocketHeights","T_PocketTown","T_PocketRoute")) else n for n in MAPS])}) 0.0 0.0 1024.0 768.0 0.0 0.0 1.0 1.0 {W_}))' for k,q in enumerate(SFX))}))
(fn `Canopy`
  {ME}
  (switch `int` {P('Season')}
    {' '.join(f'(:`{k}` (`self.Sprite` (select `int` {P("Area")} {tx([n+q for n in OVER])}) 0.0 0.0 1024.0 768.0 0.0 0.0 1.0 1.0 {W_}))' for k,q in enumerate(SFX))}))
; Warm light at dawn and dusk, deep blue at night
(fn `Dusk`
  (params (X :type Float) (Y :type Float) (W :type Float) (H :type Float))
  {ME}
  (if (> {P('Warm')} 0.01) {rect('X','Y','W','H',f"({M}MakeColor` 1.0 0.25 0.05 (* 0.24 {P('Warm')}))")})
  (if (> {P('Night')} 0.01) {rect('X','Y','W','H',f"({M}MakeColor` 0.006 0.012 0.11 (* 0.54 {P('Night')}))")}))
; Petals, fireflies, falling leaves or snow, drifting over a window of the world
(fn `Weather`
  (params (X :type Float) (Y :type Float) (W :type Float) (H :type Float))
  {ME}
  (bind _se {P('Season')})
  (if (or (!= _se 1) (> {P('Night')} 0.2))
    (for _i (range 38)
      (bind _ph {fl('_i')})
      (bind _wx ({M}Percent_FloatFloat` (+ (- (+ (* 97.0 _ph) (* {P('Clock')} {fl(sel('_se',[10,2,16,6]))})) X) (+ 8192.0 (* 7.0 {sin(f"(+ _ph (* 1.1 {P('Clock')}))")}))) W))
      (bind _wy ({M}Percent_FloatFloat` (+ (- (+ (* 61.0 _ph) (* {P('Clock')} (* {fl(sel('_se',[15,1,22,26]))} (+ 0.7 (* 0.15 {fl(mod('_i',5))}))))) Y) (+ 8192.0 (* 3.0 {sin(f"(+ (* 2.0 _ph) (* 0.9 {P('Clock')}))")}))) H))
      (switch `int` _se
        (:`0` {rect('(+ X _wx)','(+ Y _wy)',2,sf(1.0,2.0,f"(== {mod('_i',3)} 0)"),f"({M}SelectColor` {col('ffc4dc')} {col('ff94bc')} (== {mod('_i',2)} 0))")})
        (:`1` {rect('(+ X _wx)','(+ Y _wy)',1.5,1.5,f"({M}MakeColor` 0.85 1.0 0.25 (* {P('Night')} {mx(0.0,sin(f'(+ (* 1.7 _ph) (* 1.6 {P(chr(67)+chr(108)+chr(111)+chr(99)+chr(107))}))'))}))")})
        (:`2` {rect('(+ X _wx)','(+ Y _wy)',sf(3.0,2.0,f"(> {sin(f'(+ _ph (* 3.0 {P(chr(67)+chr(108)+chr(111)+chr(99)+chr(107))}))')} 0.0)"),2,f"({M}SelectColor` {col('e8702c')} {col('b83828')} (== {mod('_i',2)} 0))")})
        (:`3` {rect('(+ X _wx)','(+ Y _wy)',sf(2.0,1.0,f"(== {mod('_i',3)} 0)"),sf(2.0,1.0,f"(== {mod('_i',3)} 0)"),f"({M}SelectColor` {col('ffffff')} {col('9cbce4')} (< {mod('_i',4)} 3))")})))))
; The clock in the corner, and a banner when the season turns
(fn `DrawSaveBad`
  {ME}
  (if {P('SaveBad')} {box(60,62,264,20)} {txt(q('Not saved! Check your free disk space.'),74,68,CY)}))
(fn `DrawGoal`
  {ME}
  (if (and (> {P('GoalT')} 0.0) (> {P('Story')} 0))
    (bind _gx {sf(mx(8.0,f"(- (+ 8.0 (* 3.0 {P('TCell')})) (/ {v('Ox')} {v('S')}))"),8.0,P('TOn'))}) (bind _up (> _gx 8.0)) (bind _gy {sf(163.0,174.0,'_up')})
    {box('_gx','_gy','(- 376.0 _gx)',sf(47.0,36.0,'_up'))} {txt(q('GOAL'),'(+ _gx 9.0)','(+ _gy 7.0)',CY)}
    {txt(pa('BGoal',f"(- {P('Story')} 1)"),'(+ _gx 42.0)','(+ _gy 7.0)',WH,tr('(/ (- 324.0 _gx) 6.0)'))}))
(fn `DrawName`
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.8))}
  {box(8,4,368,58)} {box(8,64,368,126)} {box(8,192,368,20)}
  (bind _hero (< {P('NameT')} 0)) (bind _at ({M}Max` 0 {P('NameT')}))
  (if _hero (`self.Hunter` 22.0 16.0 {MARCH(6)}) (else {mini(pa('PSpecies','_at'),0,18,14,40,fr=MARCH(3))}))
  {txt(ss(ss('"Search by name or element"','"What is your name?"',f"(== {P('NameT')} -2)"),cat('"A nickname for "',name(pa('PSpecies','_at')),'"?"'),'_hero'),74,13,CY)}
  (bind _nl ({ST}Len` {P('Typed')}))
  (for _u (range 10) {rect("(+ 74.0 (* 14.0 "+fl('_u')+"))",46,11,1,f"({M}SelectColor` {GO} {SOFT} (== _u _nl))")})
  (for _u (range 10) (if (< _u _nl) {s('TextSize',2.0)} {txt(f"({ST}GetSubstring` {P('Typed')} _u 1)","(+ 74.0 (* 14.0 "+fl('_u')+"))",29)} {s('TextSize',1.0)}))
  (for _i (range 70)
    (bind _cx (+ 26.0 (* 34.0 {fl(mod('_i',10))}))) (bind _cy (+ 72.0 (* 16.0 {fl(div('_i',10))}))) (bind _on (== _i {P('Cursor')}))
    (if _on {rect('(- _cx 5.0)','(- _cy 3.0)',34,14,SEL)})
    (`self.Text` {ss(sel('({M}Clamp` (- _i 67) 0 2)'.replace('{M}',M),['','Erase','Done'],'String'),ss('"___"',f'({ST}GetSubstring` "{KEYS}" _i 1)','(== _i 62)'),'(>= _i 68)')} _cx _cy ({M}SelectColor` {GO} {WH} _on) 99 999))
  {txt(ss('"^E pick   ^X erase   ^T jump to Done"','"^E pick   ^X erase   ^T jump to Done   Empty: no nickname"','_hero'),18,198,SOFT)})
(fn `DrawPick`
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.72))}
  {box(8,4,368,22)} {txt(q('WHO LETS GO OF THE SLIPPER FOR YOU?'),20,11,CY)}
  (for _i (range 3)
    (bind _sp {sel('_i',[_id(n_) for n_ in PICKS])}) (bind _bx (+ 8.0 (* 124.0 {fl('_i')}))) (bind _on (== _i {P('Cursor')}))
    (`self.Panel` _bx 30.0 120.0 124.0)
    (if _on {rect('(+ _bx 5.0)',35,110,114,SEL)})
    (bind _hop {sf(f"(* 4.0 ({M}Abs` {sin('(* 5.0 '+P('Clock')+')')}))",0.0,'_on')})
    {spr('T_PocketBattlers','(+ _bx 20.0)','(- 36.0 _hop)',80,80,f"(/ {fl('(* 6 '+mod('_sp',5)+')')} 30.0)",f"(/ {fl(div('_sp',5))} 52.0)",1/30,1/52)}
    (`self.Text` {name('_sp')} (+ _bx 12.0) 122.0 ({M}SelectColor` {GO} {WH} _on) 99 999)
    {txt(sel(pa('Elem','_sp'),EL,'String'),'(+ _bx 12.0)',136,ecol(pa('Elem','_sp')))}
    {rtxt(q('Lv 5'),'(+ _bx 110.0)',136,SOFT)})
  {box(8,158,368,54)}
  (bind _me {sel(P('Cursor'),[_id(n_) for n_ in PICKS])})
  (if (== {P('Arm')} 0)
    {txt(sel(P('Cursor'),['A patient little crystal. It polishes itself when it thinks nobody is looking.','Sleeps all day, sings all night, and is afraid of absolutely nothing.','It hums like a shop sign and lights up when you laugh.'],'String'),20,166,WH,56)}
    {txt(sel(pa('Elem','_me'),VSN,'String'),20,189,CY)}
    {txt(q('^H look   ^E choose'),20,200,SOFT)}
    (else {txt(cat(name('_me'),'" lets go and looks up at you. Shall it come with you?"'),20,170,WH,56)} {txt(q('^E yes   ^X not yet'),20,196,GO)})))
(fn `DrawScene`
  {ME}
  (if (> {P('CardT')} 0.0)
    (bind _ch {pa('BChap',P('Story'))}) (bind _a {c01(f"(* 2.5 {P('CardT')})")})
    {rect(-400,-300,1200,900,col('08060a',.95))}
    {rect(92,84,200,1,CY)} {rect(92,140,200,1,GO)}
    {txt(pa('CNum','_ch'),"(- 192.0 (* 3.0 "+fl(f"({ST}Len` {pa('CNum','_ch')})")+"))",68,CY)}
    {s('TextSize',2.0)} {txt(pa('CTit','_ch'),"(- 192.0 (* 6.0 "+fl(f"({ST}Len` {pa('CTit','_ch')})")+"))",104)} {s('TextSize',1.0)}
    (else
      (bind _w {pa('SWho',P('SLn'))}) (bind _nm {ss(P('PlayerN'),pa('SNam',P('SLn')),'(== _w -2)')}) (bind _nw (+ 18.0 (* 6.0 {fl(f'({ST}Len` _nm)')}))) (bind _pc {pa('SPic',P('SLn'))})
      {rect(-400,-300,1200,900,col('08060a',.5))} {rect(-400,-300,1200,308,INK)}
      (if (>= _pc 0)
        {rect(-400,-300,1200,900,INK)}
        {spr('T_PocketPaint',0,0,384,216,f"(/ {fl(mod('_pc',3))} 3.0)",f"(/ {fl(div('_pc',3))} 3.0)",1/3,1/3)}
        ; The hunter steps into the picture wearing whatever they have on
        (if (== _pc 3) (`self.HunterBig` 152.0 84.0 1 1.0)) (if (== _pc 4) (`self.HunterBig` 124.0 82.0 1 1.0)) (if (== _pc 6) (`self.HunterBig` 126.0 72.0 0 1.0) (`self.Sprite` "{R}Sprites/T_PocketBattlers.T_PocketBattlers" 174.0 98.0 56.0 56.0 0.0 0.0 {1/30} {1/52} {W_})) (if (== _pc 7) (`self.HunterBig` 222.0 62.0 1 1.0)))
      (if (== _w -2) (if (< _pc 0) (`self.HunterBig` 14.0 8.0 0 2.0)) (`self.Panel` 24.0 146.0 _nw 20.0) {txt('_nm',33,152,GO)}
        (elif (>= _w 0) (if (< _pc 0) (`self.Sprite` "{R}Sprites/T_PocketFolk.T_PocketFolk" 210.0 8.0 160.0 160.0 (/ {fl(mod('_w',6))} 6.0) (/ {fl(div('_w',6))} 8.0) 0.1666667 0.125 {W_})) (`self.Panel` (- 360.0 _nw) 146.0 _nw 20.0) {txt('_nm','(- 369.0 _nw)',152,CY)}))
      {box(20,164,344,46)} {txt(P('Line'),30,173,WH,53,tr(f"(* 45.0 {P('QT')})"))}
      (if (> (* 45.0 {P('QT')}) {fl(f'({ST}Len` {P("Line")})')}) {spr('T_PocketTiles',346,f"(+ 195.0 (* 1.5 {sin('(* 6.0 '+P('Clock')+')')}))",10,10,160/256,0,16/256,.5)})
      {txt(q('^E next   ^X skip'),20,-6,SOFT) if False else ''})))
(fn `DrawStory`
  {ME}
  (bind _p {P('Page')}) (bind _cur {pa('BChap',f"({M}Max` 0 (- {P('Story')} 1))")})
  {box(8,4,368,208)} {txt(pa('CNum','_p'),20,14,CY)} {txt(cat('"Scenes "',st(P('Story')),f'" / {NS}"'),276,14,SOFT)}
  {s('TextSize',2.0)} {txt(pa('CTit','_p'),20,32,GO)} {s('TextSize',1.0)}
  {rect(20,54,344,1,EDGE)}
  {txt(ss(pa('CSum','_p'),'"This chapter is still being written. Follow your goal to see what happens."',f"(or (< _p _cur) (>= {P('Story')} {NS}))"),20,64,WH,56)}
  {txt(q('YOUR GOAL'),20,146,CY)} {txt(pa('BGoal',f"({M}Max` 0 (- {P('Story')} 1))"),20,160,GO,56)}
  {txt(q('^H turn pages     ^X back'),20,194,SOFT)})
; A small music visualizer. It hides while your own playlist plays in the browser, because the game cannot hear that
; The music, drawn in the chosen style inside any rectangle
(fn `VizIn`
  (params (X :type Float) (Y :type Float) (W :type Float) (H :type Float))
  {ME}
  (bind _u (/ W 12.0)) (bind _mid (+ Y (* 0.5 H))) (bind _cx (+ X (* 0.5 W))) (bind _px ({M}FMax` 1.0 (/ H 14.0)))
  (switch `int` {P('VizM')}
    (:`0` (for _i (range 12)
      (bind _bx (+ X (* _u {fl('_i')}))) (bind _bh (+ 1.0 (* (- H 2.0) {pa('VizB','_i')})))
      {rect('_bx','(- (+ Y H) _bh)','(* 0.75 _u)','_bh',f"({M}LinearColorLerp` {GO} {CY} (/ {fl('_i')} 11.0))")}
      {rect('_bx',f"(- (+ Y (- H 2.0)) (* (- H 2.0) {pa('VizC','_i')}))",'(* 0.75 _u)','(* 0.8 _px)',WH)}))
    (:`1` (for _i (range 72)
      (bind _b (+ 0.06 ({M}Lerp` {pa('VizB',div('_i',6))} {pa('VizB',f"({M}Min` 11 (+ 1 {div('_i',6)}))")} (* 0.16667 {fl(mod('_i',6))})))) (bind _w (* (* 0.48 (- H _px)) _b)) (bind _bx (+ X (* (/ W 72.0) {fl('_i')})))
      {rect('_bx',f"(+ (- _mid (* 0.5 _px)) (* _w {sin('(+ (* 0.42 '+fl('_i')+') (* 7.0 '+P('Clock')+'))')}))",'(+ 0.4 (/ W 72.0))','(* 1.3 _px)',CY)}
      {rect('_bx',f"(+ (- _mid (* 0.5 _px)) (* (* 0.6 _w) {sin('(- (* 0.3 '+fl('_i')+') (* 5.0 '+P('Clock')+'))')}))",'(+ 0.4 (/ W 72.0))','_px',col('ff5ad8',.8))}))
    (:`2` (for _i (range 12)
      (bind _h (+ 1.0 (* (* 0.48 H) {pa('VizB',f'({M}Abs_Int` (- (* 2 _i) 11))')}))) (bind _bx (+ X (* _u {fl('_i')})))
      {rect('_bx','(- _mid _h)','(* 0.75 _u)','_h',CY)} {rect('_bx','_mid','(* 0.75 _u)','_h',col('c79bff'))}))
    (:`3` (for _i (range 72)
      (bind _r {fl(mod('_i',6))}) (bind _ch (/ H 6.0)) (bind _on (> {pa('VizB',div('_i',6))} (* 0.155 (+ _r 0.3))))
      {rect(f"(+ X (* _u {fl(div('_i',6))}))",'(- (+ Y H) (* _ch (+ _r 1.0)))','(* 0.78 _u)','(* 0.7 _ch)',f"({M}SelectColor` ({M}SelectColor` {col('ff5a6a')} ({M}SelectColor` {GO} {col('6ee07a')} (>= _r 3.0)) (>= _r 5.0)) {ROW} _on)")}))
    (:`4` (for _i (range 48)
      (bind _n {div('_i',4)}) (bind _g {fl(mod('_i',4))}) (bind _z (* (* 1.6 _px) (- 1.0 (* 0.2 _g))))
      (bind _bv ({M}FMax` 0.0 (- {pa('VizC','_n')} (* (* 0.25 _g) {pa('VizB','_n')}))))
      {rect("(+ X (* _u (+ 0.2 "+fl('_n')+")))",'(- (+ Y (- H _z)) (* (- H _z) _bv))','(* 1.3 _z)','_z',f"({M}SelectColor` {WH} ({M}LinearColorLerp` {col('ff5ad8')} {CY} (* 0.09 {fl('_n')})) (== _g 0.0))")}))
    (:`5` (for _i (range 96)
      (bind _ray {div('_i',4)}) (bind _g {fl(mod('_i',4))}) (bind _an (- (* 0.2618 {fl('_ray')}) (* 0.5 {P('Clock')})))
      (bind _r (* H (+ 0.17 (* (* 0.11 _g) {pa('VizB',f"({M}Min` _ray (- 23 _ray))")}))))
      {rect(f"(- (+ _cx (* (* 1.5 _r) ({M}Cos` _an))) (* 0.5 _px))",f"(- (+ _mid (* _r {sin('_an')})) (* 0.5 _px))",'(* 1.1 _px)','(* 1.1 _px)',f"({M}LinearColorLerp` {GO} {col('ff5ad8')} (* 0.33 _g))")}))
    (:`6`
      {rect('X','Y','W','H',INK)} {rect('(+ X _px)','(+ Y _px)','(- W (* 2.0 _px))','(* 0.66 H)',ROW)}
      (for _r (range 2)
        (bind _rx (+ X (* W (+ 0.27 (* 0.46 {fl('_r')}))))) (bind _ry (+ Y (* 0.37 H))) (bind _rr (* 0.27 H))
        {rect('(- _rx _rr)','(- _ry (* 0.7 _rr))','(* 2.0 _rr)','(* 1.4 _rr)',WH)} {rect('(- _rx (* 0.7 _rr))','(- _ry _rr)','(* 1.4 _rr)','(* 2.0 _rr)',WH)} {rect('(- _rx (* 0.45 _rr))','(- _ry (* 0.45 _rr))','(* 0.9 _rr)','(* 0.9 _rr)',INK)}
        (for _i (range 5) (bind _an (+ (* 1.2566 {fl('_i')}) (* 2.4 {P('Clock')}))) {rect(f"(- (+ _rx (* (* 0.72 _rr) ({M}Cos` _an))) (* 0.5 _px))",f"(- (+ _ry (* (* 0.72 _rr) {sin('_an')})) (* 0.5 _px))",'_px','_px',col('ff6a3c'))}))
      (for _i (range 12) (bind _h (* (* 0.26 H) {pa('VizB','_i')})) {rect("(+ (+ X _px) (* (* 0.98 _u) "+fl('_i')+"))",'(- (- (+ Y H) (* 0.5 _px)) _h)','(* 0.7 _u)','_h',CY)}))
    (:`7`
      ; a block of buildings that bounce, with lit windows
      {rect('X','Y','W','H',col('1a1440'))} {rect('(+ X (* 0.84 W))','(+ Y (* 0.12 H))','(* 0.16 H)','(* 0.16 H)',col('fff0c0'))}
      (for _i (range 12)
        (bind _h (* (- H _px) (+ 0.14 (* 0.8 {pa('VizB','_i')})))) (bind _bx (+ X (* _u {fl('_i')})))
        {rect('_bx','(- (+ Y H) _h)','_u','_h',f"({M}SelectColor` {col('4a3a8a')} {col('6a4aa0')} (== {mod('_i',2)} 0))")}
        (for _w (range 5) (bind _wy (* (* 0.17 H) (+ {fl('_w')} 0.75)))
          (if (< _wy (- _h _px)) {rect('(+ _bx (* 0.2 _u))','(- (+ Y H) _wy)','(* 0.22 _u)','_px',GO)} {rect('(+ _bx (* 0.58 _u))','(- (+ Y H) _wy)','(* 0.22 _u)','_px',GO)}))))))
(fn `DrawViz`
  (params (X :type Float) (Y :type Float))
  {ME}
  (if (and (!= {P('VizM')} 8) (and (>= {P('Tune')} 0) (>= ({AR}Array_Length` {P('VizC')}) 12)))
    (`self.Panel` X Y 56.0 22.0)
    (`self.VizIn` (+ X 4.0) (+ Y 4.0) 48.0 14.0)))

(fn `DrawClock`
  (locals (Mi :type Integer) (Hh :type Integer))
  {ME}
  (set `local.Mi` {tr(P('TimeMin'))}) (set `local.Hh` {div('(`local.Mi`)',60)})
  (if (>= {P('Mode')} 1)
    (`self.Panel` 254.0 8.0 124.0 20.0)
    (if (> {P('Night')} 0.5) {rect(262,15,6,6,col('dce4ff'))} {rect(263,14,4,8,col('dce4ff'))} {rect(265,14,4,5,PAN)}
      (else {rect(262,15,7,5,col('ffd65a'))} {rect(263,14,5,7,col('ffd65a'))} {rect(265,12,1,11,col('ffd65a'))} {rect(260,17,11,1,col('ffd65a'))}))
    {txt(sel(P('Season'),['Spring','Summer','Autumn','Winter'],'String'),275,14,CY)}
    {txt(cat(st('(+ 1 '+mod('(+ (`local.Hh`) 11)',12)+')'),'":"',st(div(mod('(`local.Mi`)',60),10)),ss('"0 AM"','"0 PM"','(< (`local.Hh`) 12)')),320,14)})
  (if (> {P('SeasonT')} 0.0)
    (`self.Panel` 112.0 36.0 160.0 22.0)
    {txt(sel(P('Season'),['Spring is in bloom','Summer has arrived','Autumn leaves fall','Winter snow is here'],'String'),136,43,GO)}))
; Cars parked around Lanternport, and sailboats rocking in the harbor
(fn `Parked`
  (params (Front :type Boolean))
  {ME}
  (if {IN(1)}
    {' '.join(f"(if (== Front (< {P('PY')} {y})) {spr('T_PocketParked',x*16,y*16-33,48,48,k/4,0,.25,.5)})" for x,y,k in CARS_)}
    (if (not Front) {' '.join(spr('T_PocketParked',x,f"(+ {y}.0 (* 1.2 {sin(f'(+ {k*2}.0 (* 1.3 '+P('Clock')+'))')}))",60,60,k/4,.5,.25,.5) for k,(x,y) in enumerate(((158,652),(750,646),(334,684))))}))
  (bind _dk {si(sel(f"({M}Clamp` {P('Area')} 0 14)",[DOCK.get(a_,0) for a_ in range(15)]),0,f"(< {P('Area')} 15)")})
  (if (and (not Front) (and (> _dk 0) (and (> {pa('Rides',3)} 0) (not (and (== {P('Ride')} 3) {P('Afloat')})))))
    {vehicle(3,2,'(* 16.0 '+fl('(+ _dk 4)')+')',f"(+ {sf('676.0','708.0',f'(== '+P('Area')+' 1)')} (* 1.2 {sin('(* 1.3 '+P('Clock')+')')}))",48)}))
(fn `Boulders`
  (params (Front :type Boolean))
  {ME}
  (if (>= {P('Area')} 33)
    (bind _hl ({M}Clamp` (+ (* 4 (- {P('Area')} 33)) (+ (* 2 {div(P('PY'),24)}) {div(P('PX'),32)})) 0 39))
    (bind _done (> {si(pa('Trial',f'({M}Min` 9 _hl)'),pa('FlDone','_hl'),'(< _hl 10)')} 0))
    (if (and (not Front) (== {pa('FlK','_hl')} 1)) (`self.DrawJig` _hl _done))
    (bind _t {sf(P('MoveT'),1.0,P('Moving'))})
    (if (not Front)
      (if (not _done) {spr('T_PocketBoulder',f"(+ 240.0 (* 512.0 {fl(div(P('PX'),32))}))",f"(+ 169.0 (* 384.0 {fl(div(P('PY'),24))}))",32,40,0,24/64,.25,40/64)})
      (for _g (range 4) (bind _gk {pa('BoG','(+ (* 4 _hl) _g)')}) (if (>= _gk 0) {spr('T_PocketBoulder',f"(* 16.0 {fl(mod('_gk',64))})",f"(* 16.0 {fl(div('_gk',64))})",16,16,sf(76/128,52/128,'_done'),4/64,.125,.25)}
        (if (not _done) (bind _gx (* 16.0 {fl(mod('_gk',64))})) (bind _gy (* 16.0 {fl(div('_gk',64))})) (bind _gp (+ 0.76 (* 0.24 {sin('(* 4.0 '+P('Clock')+')')})))
          {rect('(- _gx 1.0)','(- _gy 1.0)',18,2,f"({M}MakeColor` 1.0 0.62 0.05 _gp)")} {rect('(- _gx 1.0)','(+ _gy 15.0)',18,2,f"({M}MakeColor` 1.0 0.62 0.05 _gp)")} {rect('(- _gx 1.0)','(- _gy 1.0)',2,18,f"({M}MakeColor` 1.0 0.62 0.05 _gp)")} {rect('(+ _gx 15.0)','(- _gy 1.0)',2,18,f"({M}MakeColor` 1.0 0.62 0.05 _gp)")}))))
    (if (not _done)
      (for _b (range ({AR}Array_Length` {P('Boul')})) (bind _bk {pa('Boul','_b')})
        (if (and (>= _bk 0) (== Front (> {div('_bk',64)} {P('PY')})))
          (bind _back {sf('(* 16.0 (- 1.0 _t))',0.0,f"(== _b {P('BoulI')})")})
          (bind _on (or (or (== _bk {pa('BoG','(* 4 _hl)')}) (== _bk {pa('BoG','(+ (* 4 _hl) 1)')})) (or (== _bk {pa('BoG','(+ (* 4 _hl) 2)')}) (== _bk {pa('BoG','(+ (* 4 _hl) 3)')}))))
          {spr('T_PocketBoulder',f"(- (- (* 16.0 {fl(mod('_bk',64))}) 4.0) (* _back {fl(nx(P('Dir')))}))",f"(- (- (* 16.0 {fl(div('_bk',64))}) 8.0) (* _back {fl(ny(P('Dir')))}))",24,24,sf(24/128,0.0,'_on'),0,24/128,24/64)})))))
; A 4 x 3 jigsaw painted on the floor.  Each piece is 44 wide with its knobs and sits on a 32 wide place
(fn `DrawJig`
  (params (Room :type Integer) (Whole :type Boolean))
  {ME}
  (bind _jx (+ 192.0 (* 512.0 {fl(div(P('PX'),32))}))) (bind _jy (+ 240.0 (* 384.0 {fl(div(P('PY'),24))})))
  (for _i (range 13)
    (bind _at {si(P('JigH'),'_i','(== _i 12)')})
    (if (and (>= _at 0) (or (== _i 12) (!= _i {P('JigH')})))
      (bind _n (+ (* 48 {pa('FlD','Room')}) {pa('Jig','_at')}))
      (bind _x (+ _jx (* 32.0 {fl(mod('_at',4))}))) (bind _y (- (+ _jy (* 32.0 {fl(div('_at',4))})) {sf(f"(+ 5.0 {sin('(* 6.0 '+P('Clock')+')')})",0.0,'(== _i 12)')}))
      (if (== _i 12) {rect('(+ _x 1.0)','(+ _y 7.0)',30,30,col('08060a',.45))})
      {spr('T_PocketJigsaw','(- _x 6.0)','(- _y 6.0)',44,44,f"(/ (* 44.0 {fl(mod('_n',23))}) 1024.0)",f"(/ (* 44.0 {fl(div('_n',23))}) 1024.0)",44/1024,44/1024)}))
  ; every piece glows: green in the right place, gold where it still has to move, blue in your hands
  (if (not Whole)
    (bind _pu (+ 0.78 (* 0.22 {sin('(* 4.0 '+P('Clock')+')')})))
    (for _h (range 12)
      (bind _ok (== {pa('Jig','_h')} (* 4 _h))) (bind _hv (== _h {P('JigH')}))
      (bind _hx (+ _jx (* 32.0 {fl(mod('_h',4))}))) (bind _hy (- (+ _jy (* 32.0 {fl(div('_h',4))})) {sf(f"(+ 5.0 {sin('(* 6.0 '+P('Clock')+')')})",0.0,'_hv')}))
      (bind _hc ({M}SelectColor` ({M}MakeColor` 0.25 0.9 1.0 1.0) ({M}SelectColor` ({M}MakeColor` 0.1 0.85 0.25 0.9) ({M}MakeColor` 1.0 0.62 0.05 _pu) _ok) _hv))
      {rect('(+ _hx 1.0)','(+ _hy 1.0)',30,30,f"({M}SelectColor` ({M}MakeColor` 0.25 0.9 1.0 0.28) ({M}SelectColor` ({M}MakeColor` 0.1 0.85 0.25 0.1) ({M}MakeColor` 1.0 0.62 0.05 (* 0.25 _pu)) _ok) _hv)")}
      {rect('(+ _hx 1.0)','(+ _hy 1.0)',30,2,'_hc')} {rect('(+ _hx 1.0)','(- (+ (+ _hy 1.0) 30.0) 2.0)',30,2,'_hc')} {rect('(+ _hx 1.0)','(+ _hy 1.0)',2,30,'_hc')} {rect('(- (+ (+ _hx 1.0) 30.0) 2.0)','(+ _hy 1.0)',2,30,'_hc')}))
  ; the place you are standing on
  (bind _tx (- {mod(P('PX'),32)} 12)) (bind _ty (- {mod(P('PY'),24)} 15))
  (if (and (not Whole) (and (and (>= _tx 0) (< _tx 8)) (and (>= _ty 0) (< _ty 6))))
    (bind _cx (+ _jx (* 32.0 {fl(div('_tx',2))}))) (bind _cy (+ _jy (* 32.0 {fl(div('_ty',2))})))
    {rect('_cx','_cy',32,2,GO)} {rect('_cx','(+ _cy 30.0)',32,2,GO)} {rect('_cx','_cy',2,32,GO)} {rect('(+ _cx 30.0)','_cy',2,32,GO)}))
(fn `DrawWorld`
  {ME}
  (bind _t {sf(P('MoveT'),1.0,P('Moving'))})
  (bind _px {lerp('FX','PX')})
  (bind _py {lerp('FY','PY')})
  (bind _cave (or (>= {P('Area')} 33) (and (>= {P('Area')} 15) (< {P('Area')} 19))))
  (bind _room (or (== {P('Area')} 3) (or (== {P('Area')} 4) (or (== {P('Area')} 19) (or (== {P('Area')} 20) (>= {P('Area')} 26))))))
  (bind _route (and (>= {P('Area')} 21) (< {P('Area')} 26)))
  (bind _tw {si(32,si(16,64,'_room'),'_cave')}) (bind _th {si(24,si(12,48,'_room'),'(or _cave _route)')})
  (bind _w (* 16.0 {fl('_tw')})) (bind _h (* 16.0 {fl('_th')}))
  (bind _rx (* _w {fl(div(P('PX'),'_tw'))})) (bind _ry (* _h {fl(div(P('PY'),'_th'))}))
  (bind _cx0 {sf(f"(+ 360.0 (* 200.0 {sin('(* 0.05 '+P('Clock')+')')}))",'(+ _px 8.0)',f"(== {P('Mode')} 0)")})
  (bind _cy0 {sf(400.0,'(+ _py 4.0)',f"(== {P('Mode')} 0)")})
  (bind _lx {sf("(+ _rx (* 0.5 (- _w (`self.VW`))))","({M}FClamp` (- _cx0 (* 0.5 (`self.VW`))) _rx (+ _rx (- _w (`self.VW`))))".replace('{M}',M),"(<= _w (`self.VW`))")})
  (bind _ly {sf("(+ _ry (* 0.5 (- _h (`self.VH`))))","({M}FClamp` (- _cy0 (* 0.5 (`self.VH`))) _ry (+ _ry (- _h (`self.VH`))))".replace('{M}',M),"(<= _h (`self.VH`))")})
  {s('Ox',f"(* -1.0 ({M}Conv_IntToDouble` ({M}FFloor` (* {v('S')} _lx))))")}
  {s('Oy',f"(* -1.0 ({M}Conv_IntToDouble` ({M}FFloor` (* {v('S')} _ly))))")}
  {s('Shade',0.0)}
  (`self.Ground`)
  (if (and (> {P('Night')} 0.01) (or _route (or (< {P('Area')} 3) (and (>= {P('Area')} 5) (< {P('Area')} 15)))))
    {rect('(- _lx 2.0)','(- _ly 2.0)',"(+ "+v('VW')+" 4.0)","(+ "+v('VH')+" 4.0)",f"({M}MakeColor` 0.0 0.0 0.0 (* 0.54 {P('Night')}))")}
    (if (and (not _route) (> {P('Night')} 0.02)) (`self.Sprite` (select `int` {P("Area")} {tx(['T_PocketGlow%d'%i for i in (0,1,2,0,0,*range(5,15))])}) 0.0 0.0 1024.0 768.0 0.0 0.0 1.0 1.0 ({M}MakeColor` 1.0 (- 1.0 (* 0.13 {P('Night')})) (- 1.0 (* 0.62 {P('Night')})) {P('Night')})))
    {s('Shade',f"(- 1.0 ({M}MultiplyMultiply_FloatFloat` (- 1.0 (* 0.54 {P('Night')})) 2.2))")} (`KismetMaterialLibrary.SetScalarParameterValue` "{R}Materials/MPC_PocketSky.MPC_PocketSky" "Shade" {v('Shade')}))
  (if (and {IN(0)} (< {P('Kinds')} {GATE})) {spr('T_PocketTiles',704,238,32,18,80/256,0,32/256,.5)})
  (if {IN(0)} (if (<= {pa('Dex',4)} 0) {spr('T_PocketTiles',698,122,44,12,112/256,0,24/256,.25)} {mini(4,0,696,82,48,fr=MARCH(1.5))}))
  (if (and {IN(3)} (< (+ (* 4 {div(P('PY'),12)}) {div(P('PX'),16)}) 3))
    (for _t7 (range 15) (if (> {pa('Trophies','_t7')} 0) {trophy('_t7','(+ (+ _rx 58.0) (* 17.0 '+fl(mod('_t7',8))+'))','(+ (+ _ry 9.0) (* 16.0 '+fl(div('_t7',8))+'))')})))
  (if {IN(1)} {spr('T_PocketMagic',784,134,48,44,0,0,48/256,44/64)} {spr('T_PocketDaycare',208,134,48,44,0,0,48/256,44/64)})
  (if (and {IN(26)} (and (and (>= {P('PX')} 16) (< {P('PX')} 32)) (and (>= {P('PY')} 12) (< {P('PY')} 24))))
    (if (> {ln_('NSpecies')} 0) {mini(pa('NSpecies',0),0,302,300,fr=MARCH(1.6))})
    (if (> {ln_('NSpecies')} 1) {mini(pa('NSpecies',1),0,434,300,fr=MARCH(1.9))})
    (if (> {P('EggS')} 0) {spr('T_PocketDaycare',376,f"(- 298.0 (* 1.5 ({M}Abs` {sin('(* 3.0 '+P('Clock')+')')})))",16,18,48/256,4/64,32/256,36/64)}))
  ; Dot's Bodega: an Alleykit helps behind the counter, and Penny keeps watch from her crate
  (if (and {IN(3)} (and (>= {P('PX')} 48) (and (>= {P('PY')} 12) (< {P('PY')} 24))))
    {mini(209,0,792,225,fr=MARCH(1.2))}
    {spr('T_PocketPenny',796,303,24,24,f"(* {1/3} {fl(sel(mod(tr('(* 1.4 '+P('Clock')+')'),6),[0,0,1,0,2,1]))})",0,1/3,1)})
  (for _g (range ({AR}Array_Length` {P('GSA')}))
    (if (== {pa('GSA','_g')} {P('Area')})
      (bind _gx {fl('(* 16 '+pa('GSX','_g')+')')}) (bind _gy {fl('(* 16 '+pa('GSY','_g')+')')})
      {rect('(+ _gx 6.0)','(+ _gy 5.0)',4,10,INK)} {rect('(+ _gx 7.0)','(+ _gy 5.0)',2,9,col('9c6440'))} {rect('(+ _gx 0.0)','(- _gy 4.0)',16,11,INK)} {rect('(+ _gx 1.0)','(- _gy 3.0)',14,9,col('e8c890'))} {rect('(+ _gx 1.0)','(+ _gy 4.0)',14,2,col('c08c58'))}
      {rect('(+ _gx 4.0)','(- _gy 1.0)',1,4,col('2e8a4c'))} {rect('(+ _gx 6.0)','(- _gy 2.0)',1,5,col('3cb464'))} {rect('(+ _gx 8.0)','(- _gy 1.0)',1,4,col('2e8a4c'))} {rect('(+ _gx 10.0)','(- _gy 2.0)',1,5,col('3cb464'))}))
  ; Item shops wear a striped awning and a sign
  (if (or (and (>= {P('Area')} 5) (< {P('Area')} 15)) (or (== {P('Area')} 0) (== {P('Area')} 2)))
    (bind _is {si(10,si(11,f"({M}Clamp` (- {P('Area')} 5) 0 9)",f"(== {P('Area')} 2)"),f"(== {P('Area')} 0)")}) (bind _ia (- {fl('(* 16 '+pa('ItX','_is')+')')} {sf(8.0,0.0,f"(== {P('Area')} 0)")})) (bind _ib {fl('(* 16 '+pa('ItY','_is')+')')})
    {rect('(- _ia 9.0)','(- _ib 21.0)',50,12,INK)} {rect('(- _ia 8.0)','(- _ib 20.0)',48,10,col('2c7868'))} {txt(q('ITEMS'),'(+ _ia 1.0)','(- _ib 18.0)',col('ffe08a'))}
    (for _q (range 6) {rect('(+ (- _ia 8.0) (* 8.0 '+fl('_q')+'))','(- _ib 9.0)',8,6,f"({M}SelectColor` {col('fff4e0')} {col('38a088')} (== {mod('_q',2)} 0))")}))
  ; Stairwells in the two lobbies
  (if (and {IN(3)} (and (>= {P('PY')} 24) (and (< {P('PY')} 36) (< {P('PX')} 32))))
    (for _w (range 2) (bind _lx2 (+ 46.0 (* 256.0 {fl('_w')}))) {rect('_lx2',406,20,42,INK)} {rect('(+ _lx2 2.0)',408,16,40,f"({M}SelectColor` {col('6a6090')} {col('6c8478')} (== _w 0))")} (for _u (range 5) {rect('(+ _lx2 2.0)',f"(+ 412.0 (* 8.0 {fl('_u')}))",16,2,INK)}) {rect('(+ _lx2 4.0)',400,12,8,INK)} {txt(q('UP'),'(+ _lx2 4.0)',401,GO)}))
  (`self.Parked` false) (`self.Boulders` false)
  (if (and {IN(3)} (and (>= {P('PX')} 32) (and (>= {P('PY')} 24) (< {P('PY')} 36))))
    (if (<= {pa('Trophies',si(10,11,'(< '+P('PX')+' 48)'))} 0) {spr('T_PocketStairGate',sf(608.0,864.0,'(< '+P('PX')+' 48)'),384,64,64,0,0,1,1)}))
  {npcs('>=')}
  (if (and (> {plen()} 0) (not {P('TripHide')}))
    (bind _ax {lerp('BX','AX')})
    (bind _ay {lerp('BY','AY')})
    (bind _fr {si(si(f"(+ 1 {P('Flip')})",0,f"(< {P('MoveT')} 0.55)"),0,P('Moving'))})
    ; Moving: step, pass, other step.  Standing: a slow shuffle on the spot
    (bind _mf {si('_fr',sel(mod(tr(f"(* 1.6 {P('Clock')})"),6),[0,0,0,1,0,2]),P('Moving'))})
    (bind _hop {sf(f"(* 1.0 (- 1.0 ({M}Abs` (- 1.0 (* 2.0 _t)))))",0.0,P('Moving'))})
    (bind _ride {si(4,P('Ride'),P('Afloat'))})
    (if (and (== _ride 0) (<= _ay _py))
      {spr('T_PocketTiles','(- _ax 4.0)','(+ _ay 8.0)',24,8,112/256,0,24/256,.25)}
      {mini(pa('PSpecies',0),P('ADir'),'(- _ax 8.0)','(- (- _ay 17.0) _hop)',fr='_mf')})
    {spr('T_PocketTiles','(- _px 4.0)','(+ _py 8.0)',24,8,112/256,0,24/256,.25)}
    (if (== _ride 0) (`self.Hunter` (- _px 8.0) (- _py 18.0) (+ (* 3 {P('Dir')}) _fr))
      (else
        (`self.Mounted` _px _py _ride {P('Dir')} {sf('(* 0.7 '+sin('(* 4.0 '+P('Clock')+')')+')',0.0,'(== _ride 4)')})))
    (if (and (== _ride 0) (> _ay _py))
      {spr('T_PocketTiles','(- _ax 4.0)','(+ _ay 8.0)',24,8,112/256,0,24/256,.25)}
      {mini(pa('PSpecies',0),P('ADir'),'(- _ax 8.0)','(- (- _ay 17.0) _hop)',fr='_mf')})
    (if (> _t 0.5) {front('PX','PY')} {front('AX','AY')}
      (else {front('FX','FY')} {front('BX','BY')})))
  {npcs('<')}
  (`self.Parked` true) (`self.Boulders` true)
  (if (or _route (or (< {P('Area')} 3) (and (>= {P('Area')} 5) (< {P('Area')} 15)))) (`self.Canopy`)
    {s('Shade',0.0)}
    (if (and (not _route) (> {P('Night')} 0.02)) (`self.Sprite` (select `int` {P("Area")} {tx(['T_PocketLamp%d'%i for i in (0,1,2,0,0,*range(5,15))])}) 0.0 0.0 1024.0 768.0 0.0 0.0 1.0 1.0 ({M}MakeColor` 1.0 (- 1.0 (* 0.13 {P('Night')})) (- 1.0 (* 0.62 {P('Night')})) {P('Night')})))
    (if (> {P('Night')} 0.01) (`self.DrawTexture` "/Engine/EngineResources/WhiteSquareTexture.WhiteSquareTexture" 0.0 0.0 8192.0 8192.0 0.0 0.0 1.0 1.0 ({M}MakeColor` (* 0.0017 {P('Night')}) (* 0.0034 {P('Night')}) (* 0.0284 ({M}MultiplyMultiply_FloatFloat` {P('Night')} 2.2)) 1.0) "BLEND_Additive"))
    (if (> {P('Warm')} 0.01) {rect('(- _lx 2.0)','(- _ly 2.0)',"(+ "+v('VW')+" 4.0)","(+ "+v('VH')+" 4.0)",f"({M}MakeColor` 1.0 0.25 0.05 (* 0.24 {P('Warm')}))")})
    (`self.Weather` _lx _ly {v('VW')} {v('VH')})
    (else {rect('(- _rx 500.0)','(- _ry 500.0)',500,1500,INK)} {rect('(+ _rx _w)','(- _ry 500.0)',500,1500,INK)} {rect('(- _rx 500.0)','(- _ry 500.0)',1600,500,INK)} {rect('(- _rx 500.0)','(+ _ry _h)',1600,500,INK)}))
  (if (and (== {P('Mode')} 18) (== {P('Slot')} 2)) (`self.TripTown` _px _py))
  ; A board stands outside every home that can be bought
  (for _e (range 10)
    (if (== {pa('EsA','_e')} {P('Area')})
      (bind _ex {fl('(* 16 '+pa('EsX','_e')+')')}) (bind _ey {fl('(* 16 '+pa('EsY','_e')+')')}) (bind _own2 (> {pa('Homes','(+ 3 _e)')} 0))
      {rect('(- _ex 3.0)','(+ _ey 4.0)',3,12,INK)} {rect('(+ _ex 23.0)','(+ _ey 4.0)',3,12,INK)} {rect('(- _ex 9.0)','(- _ey 6.0)',42,13,INK)} {rect('(- _ex 8.0)','(- _ey 5.0)',40,11,f"({M}SelectColor` {col('2c7868')} {col('b83c5c')} _own2)")}
      {txt(ss('"YOURS"','"SALE"','_own2'),f"(+ _ex {sf(-3.0,0.0,'_own2')})",'(- _ey 3.0)',col('fff4dc'))}))
  ; A coin floats over homes that are for sale
  {' '.join(f'(if (and {IN(a)} (<= {pa("Homes",i)} 0)) {gear(12,x*16-8,f"(+ {y*16-34}.0 (* 2.0 {sin("(* 3.0 "+P("Clock")+")")}))")})' for i,(a,x,y) in enumerate([(0,20,40),(1,46,10),(2,56,7)]))})
(fn `Hunter`
  (params (X :type Float) (Y :type Float) (Cell :type Integer))
  {ME}
  ; body, shoes, bottoms, top, hair, extras, then headwear
  {' '.join(small(*q) for q in rows()[0]+rows()[1][:2])}
  {' '.join(small(*q) for q in rows()[1][2:])})
; The same hunter holding on to a ride; cells 0-11 are already cut where the ride covers them, 12-23 are whole
(fn `HunterTop`
  (params (X :type Float) (Y :type Float) (Cell :type Integer))
  {ME}
  {' '.join(topper(*q) for q in rows()[0]+rows()[1][:2])}
  {' '.join(topper(*q) for q in rows()[1][2:])})
; The hunter on a ride, both facing D: 0 toward you, 1 left, 2 right, 3 away
; The same hunter from the hips down, Long units tall: a leg over the side of a bike
(fn `HunterLeg`
  (params (X :type Float) (Y :type Float) (Cell :type Integer) (Long :type Float))
  {ME}
  {' '.join(legs(*q) for q in rows()[0])})
(fn `Mounted`
  (params (X :type Float) (Y :type Float) (Kind :type Integer) (D :type Integer) (Bob :type Float))
  {ME}
  (bind _sea (and (== Kind 4) (or (== D 1) (== D 2))))
  (bind _rx (+ (- X 8.0) (* {sel('D',[0.0,1.0,-1.0,0.0],'Float')} {sf(7.0,sf(10.0,6.0,'(== Kind 4)'),'(== Kind 2)')}))) (bind _ry (- (- (+ Y {sf(4.0,0.0,'_sea')}) {sf(23.0,sf(22.0,20.0,'(!= D 0)'),'(== Kind 4)')}) Bob))
  (bind _hc (+ (* 4 {si(2,f'({M}Clamp` (- Kind 1) 0 1)','(== Kind 4)')}) D))
  (bind _two (and (< Kind 3) (or (== D 1) (== D 2)))) (bind _up {sf(sf(6.0,4.0,'(== Kind 1)'),sf(sf(8.0,7.0,'(== D 0)'),0.0,'(< Kind 3)'),'_two')})
  (if (and (!= Kind 3) (and (not _sea) (not _two))) (`self.HunterTop` _rx (- _ry _up) (+ 12 _hc)))
  {rolling('(- Kind 1)','D','(- X 16.0)','(- (- Y 30.0) Bob)')}
  (if _two (`self.HunterLeg` (+ _rx {sel('D',[0.0,-2.0,2.0,0.0],'Float')}) (+ (- _ry _up) 23.0) (+ 12 _hc) {sf(11.0,9.0,'(== Kind 1)')}))
  (if (and (!= Kind 3) (or _two (or _sea (or (== D 0) (== D 3))))) (`self.HunterTop` _rx (- _ry _up) _hc)))

(fn `HunterBig`
  (params (X :type Float) (Y :type Float) (Back :type Integer) (K :type Float))
  {ME}
  {' '.join(big(*q) for q in rows()[0]+rows()[1][:2])}
  {' '.join(big(*q) for q in rows()[1][2:])})
; The hunter holding the equipped weapon.  View: 0 back with a gun, 1 back with a blade, 2 front with a gun, 3 front with a blade
(fn `HunterArmed`
  (params (X :type Float) (Y :type Float) (View :type Integer))
  {ME}
  (if (== View 0) {arm(P('Weapon'),'(+ X 38.0)','(+ Y 27.0)')}
    (elif (== View 1) {arm(P('Weapon'),'(+ X 45.0)','(+ Y 21.0)')})
    (elif (== View 2) {arm(P('Weapon'),'(- X 5.0)','(+ Y 27.0)',flip=True)})
    (else {arm(P('Weapon'),'(- X 12.0)','(+ Y 21.0)',flip=True)}))
  {' '.join(held(*q) for q in rows()[0]+rows()[1][:2])}
  {' '.join(held(*q) for q in rows()[1][2:])})
; The hunter as drawn in battle.  View: 0 holding a gun, 1 holding a blade, 2 standing by
; The hunter in the battle pose with any weapon at all
(fn `HunterWith`
  (params (X :type Float) (Y :type Float) (View :type Integer) (Gun :type Integer))
  {ME}
  {arm('Gun','(+ X 38.0)','(+ Y 36.0)')}
  {' '.join(cast(*q) for q in rows()[0]+rows()[1][:2])}
  {' '.join(cast(*q) for q in rows()[1][2:])})
(fn `HunterCast`
  (params (X :type Float) (Y :type Float) (View :type Integer))
  {ME}
  (if (== View 0) {arm(P('Weapon'),'(+ X 38.0)','(+ Y 36.0)')} (elif (== View 1) {arm(P('Weapon'),'(+ X 45.0)','(+ Y 30.0)')}))
  {' '.join(cast(*q) for q in rows()[0]+rows()[1][:2])}
  {' '.join(cast(*q) for q in rows()[1][2:])})
; One card face, 56 x 74: a Beastkin, a Spark or a helper.  Id -1 is a card back
(fn `Card`
  (params (Id :type Integer) (X :type Float) (Y :type Float) (Lit :type Boolean))
  {ME}
  {rect('(- X 1.0)','(- Y 1.0)',58,76,f"({M}SelectColor` {GO} {INK} Lit)")}
  (if (< Id 0)
    {rect('X','Y',56,74,col('34285c'))} {rect('(+ X 4.0)','(+ Y 4.0)',48,66,col('5a46a0'))}
    (for _i (range 5) {rect('(+ X 14.0)',f"(+ (+ Y 18.0) (* 8.0 {fl('_i')}))",f"(+ 8.0 (* 5.0 {fl('_i')}))",6,col('e8b84a'))})
    (elif (< Id 300)
      {rect('X','Y',56,74,ecol(pa('CKe','Id')))} {rect('(+ X 3.0)','(+ Y 3.0)',50,68,col('f6eedc'))} {rect('(+ X 3.0)','(+ Y 44.0)',50,15,col('d8cbb0'))}
      {spr('T_PocketBattlers','(+ X 3.0)','(+ Y 9.0)',50,50,f"(/ {fl('(* 6 '+mod('Id',5)+')')} 30.0)",f"(/ {fl(div('Id',5))} 52.0)",1/30,1/52)}
      {txt(sel(pa('CKs','Id'),['BASIC','STAGE 1','STAGE 2','',''],'String'),'(+ X 6.0)','(+ Y 62.0)',INK)})
    (elif (< Id 400)
      {rect('X','Y',56,74,ecol(pa('CKe','Id')))} {rect('(+ X 3.0)','(+ Y 3.0)',50,68,col('2a2248'))}
      (for _i (range 9) {rect(f"(+ X (- 28.0 {sel('_i',['7.0','11.0','14.0','16.0','17.0','16.0','14.0','11.0','7.0'],'Float')}))",f"(+ (+ Y 14.0) (* 4.0 {fl('_i')}))",f"(* 2.0 {sel('_i',['7.0','11.0','14.0','16.0','17.0','16.0','14.0','11.0','7.0'],'Float')})",4,ecol(pa('CKe','Id')))})
      {rect('(+ X 26.0)','(+ Y 18.0)',8,8,WH)} {rect('(+ X 20.0)','(+ Y 26.0)',14,5,WH)} {rect('(+ X 22.0)','(+ Y 31.0)',8,10,WH)}
      {txt(q('SPARK'),'(+ X 13.0)','(+ Y 60.0)',WH)})
    (else
      {rect('X','Y',56,74,col('b8b2d8'))} {rect('(+ X 3.0)','(+ Y 3.0)',50,68,col('f6eedc'))} {gear(sel('(- Id 400)',[5,20,9,13,17,1]),'(+ X 12.0)','(+ Y 14.0)')}
      {txt(q('HELPER'),'(+ X 10.0)','(+ Y 60.0)',INK)})))
; Spark dots: N filled, the first Own of them in the Beastkin's element
(fn `Dots`
  (params (Num :type Integer) (Own :type Integer) (El :type Integer) (X :type Float) (Y :type Float))
  {ME}
  (for _i (range ({M}Min` Num 8)) {rect(f"(+ X (* 7.0 {fl('_i')}))",'Y',6,6,INK)} {rect(f"(+ X (+ 1.0 (* 7.0 {fl('_i')})))",'(+ Y 1.0)',4,4,f"({M}SelectColor` {ecol('El')} {col('d8d8d8')} (< _i Own))")}))
; The long version of a card, with its attacks
(fn `CardInfo`
  (params (Id :type Integer) (Y :type Float))
  {ME}
  {box(194,'Y',186,132)}
  (if (>= Id 0)
    (`self.Card` Id 202.0 (+ Y 8.0) false)
    (if (< Id 256)
      {txt(pa('CKn','Id'),266,'(+ Y 9.0)',GO)} {txt(cat('"HP "',st(pa('CHp','Id'))),266,'(+ Y 21.0)',WH)} {txt(sel(pa('CKe','Id'),EL,'String'),266,'(+ Y 32.0)',ecol(pa('CKe','Id')))}
      (if (>= {pa('CPre','Id')} 0) {txt(q('Evolves from'),266,'(+ Y 45.0)',SOFT)} {txt(name(f"({M}Max` 0 {pa('CPre','Id')})"),266,'(+ Y 55.0)',WH)})
      {txt(q('Retreat'),266,'(+ Y 71.0)',SOFT)} (`self.Dots` {pa('CRe','Id')} 0 0 314.0 (+ Y 72.0))
      (for _a (range 2)
        (bind _y (+ Y (+ 86.0 (* 15.0 {fl('_a')})))) (bind _k (+ (* 2 Id) _a))
        (`self.Dots` {pa('CCo','_k')} {pa('CNe','_k')} {pa('CKe','Id')} 202.0 (+ _y 1.0))
        {txt(move('Id','(+ _a 1)'),234,'_y',WH)} {rtxt(st(pa('CDm','_k')),374,'_y',GO)})
      {txt(pa('CFx',pa('CKe','Id')),202,'(+ Y 117.0)',CY)}
      (else {txt(pa('CKn','Id'),202,'(+ Y 88.0)',GO)} {txt(pa('CKt','Id'),202,'(+ Y 100.0)',WH,28)}))))
; A Beastkin waiting on the bench
(fn `Bench`
  (params (Slt :type Integer) (X :type Float) (Y :type Float) (Lit :type Boolean))
  {ME}
  {rect('X','Y',30,40,f"({M}SelectColor` {GO} {INK} Lit)")} {rect('(+ X 1.0)','(+ Y 1.0)',28,38,f"({M}SelectColor` {ecol(pa('CKe',f'({M}Max` 0 {pa("KMon","Slt")})'))} {col('1b3d28')} (>= {pa('KMon','Slt')} 0))")}
  (if (>= {pa('KMon','Slt')} 0)
    {rect('(+ X 2.0)','(+ Y 2.0)',26,36,col('f6eedc'))} {mini(pa('KMon','Slt'),0,'(- X 1.0)','(- Y 3.0)')}
    {txt(st(pa('KHp','Slt')),'(+ X 4.0)','(+ Y 29.0)',INK)} (if (> {pa('KEn','Slt')} 0) {rect('(+ X 22.0)','(+ Y 29.0)',6,8,INK)} {txt(st(pa('KEn','Slt')),'(+ X 22.0)','(+ Y 29.0)',GO)})))
(fn `DrawCards`
  {ME}
  {rect(-400,-300,1200,900,col('14301f'))} {rect(-400,78,1200,1,col('3c7a52'))} (for _i (range 9) {rect(f"(- (* 60.0 {fl('_i')}) 60.0)",0,1,152,col('1b3d28'))})
  (bind _ph {P('CPh')}) (bind _cur {P('Cursor')}) (bind _nh {ln_('CHand')})
  (if (== _ph 0)
    {folk(pa('NR',f"(- {pa('CNp',P('CWho'))} 1)"),6,0)} {box(92,8,284,66)} {txt(cat('"STOOP CLASH with "',pa('CName',P('CWho'))),100,15,GO)}
    {txt(q('Attach one Spark each turn, evolve, attack.'),100,30,WH)} {txt(q('Knock out four Beastkins to win.'),100,42,WH)} {txt(q('Pick the element your deck is built around.'),100,57,CY)}
    (for _i (range 10)
      (bind _x (+ 22.0 (* 68.0 {fl(mod('_i',5))}))) (bind _y (+ 92.0 (* 28.0 {fl(div('_i',5))})))
      {rect('_x','_y',64,25,f"({M}SelectColor` {GO} {INK} (== _i _cur))")} {rect('(+ _x 1.0)','(+ _y 1.0)',62,23,col('2a2248'))} {rect('(+ _x 1.0)','(+ _y 1.0)',5,23,ecol('_i'))}
      {txt(sel('_i',EL,'String'),'(+ _x 10.0)','(+ _y 4.0)',WH)} {txt(cat(st(pa('KCnt','_i')),'" kinds"'),'(+ _x 10.0)','(+ _y 14.0)',SOFT)})
    {box(6,156,372,56)} {txt(q('Your deck uses Beastkins you have caught, and borrows'),16,164,WH)} {txt(q('plain cards to fill the gaps.'),16,175,WH)} {txt(q('^E deal the cards      ^X leave'),16,194,CY)}
    (else
      ; rival side
      (bind _sh (* 3.0 ({M}Sin` (* 60.0 {P('CT')}))))
      (bind _at (and (== {P('KHit')} 4) (< {P('CT')} 0.4))) (bind _ao (and (== {P('KHit')} 0) (< {P('CT')} 0.4)))
      (bind _ck (== _ph 6)) (bind _tg (or (== _ph 4) (== _ph 9)))
      (for _i (range 3) (`self.Bench` (+ 5 _i) (+ 286.0 (* 32.0 {fl('_i')})) 3.0 (and _ck (== _cur (+ 5 _i)))))
      {txt(cat(pa('CName',P('CWho')),'""'),6,5,GO)} {txt(cat('"Hand "',st(ln_('OHand')),'"  Deck "',st(ln_('ODeck'))),6,16,SOFT)}
      (if (>= {pa('KMon',4)} 0)
        (`self.Card` {pa('KMon',4)} (+ 222.0 {sf('_sh',0.0,'_at')}) 2.0 (and _ck (== _cur 4)))
        {txt(pa('CKn',f"({M}Max` 0 {pa('KMon',4)})"),118,5,WH)} {meterv(118,'18.0',96,f"(/ {fl(pa('KHp',4))} {fl(pa('CHp',f'({M}Max` 0 {pa("KMon",4)})'))})")} {txt(cat(st(pa('KHp',4)),'" HP"'),118,28,WH)}
        (`self.Dots` {pa('KEn',4)} {pa('KEo',4)} {pa('CKe',f"({M}Max` 0 {pa('KMon',4)})")} 118.0 40.0) (if (> {pa('KSt',4)} 0) {txt(sel(pa('KSt',4),['','ASLEEP','FROZEN'],'String'),118,50,CY)}))
      ; your side
      (for _i (range 3) (`self.Bench` (+ 1 _i) (+ 6.0 (* 32.0 {fl('_i')})) 104.0 (and (or _ck _tg) (== _cur (+ 1 _i)))))
      {txt(cat('"Deck "',st(ln_('CDeck'))),6,92,SOFT)}
      (if (>= {pa('KMon',0)} 0)
        (`self.Card` {pa('KMon',0)} (+ 104.0 {sf('_sh',0.0,'_ao')}) 78.0 (and (or _ck _tg) (== _cur 0)))
        {txt(pa('CKn',f"({M}Max` 0 {pa('KMon',0)})"),168,86,WH)} {meterv(168,'99.0',96,f"(/ {fl(pa('KHp',0))} {fl(pa('CHp',f'({M}Max` 0 {pa("KMon",0)})'))})")} {txt(cat(st(pa('KHp',0)),'" HP"'),168,109,WH)}
        (`self.Dots` {pa('KEn',0)} {pa('KEo',0)} {pa('CKe',f"({M}Max` 0 {pa('KMon',0)})")} 168.0 121.0) (if (> {pa('KSt',0)} 0) {txt(sel(pa('KSt',0),['','ASLEEP','FROZEN'],'String'),168,131,CY)}))
      ; prizes: four to win
      {txt(q('PRIZES'),286,84,SOFT)} (for _i (range 4)
        {rect(f"(+ 286.0 (* 13.0 {fl('_i')}))",95,10,13,INK)} {rect(f"(+ 287.0 (* 13.0 {fl('_i')}))",96,8,11,f"({M}SelectColor` {col('6ee07a')} {ROW} (< _i {P('CSc')}))")}
        {rect(f"(+ 6.0 (* 13.0 {fl('_i')}))",28,10,13,INK)} {rect(f"(+ 7.0 (* 13.0 {fl('_i')}))",29,8,11,f"({M}SelectColor` {col('ff5a6a')} {ROW} (< _i {P('OSc')}))")})
      {txt(ss(ss('"Spark used"','"Spark ready"',f"(== {P('KAtt')} 1)"),'"Their turn"',f"(== {P('KTurn')} 0)"),286,114,f"({M}SelectColor` {CY} {SOFT} (and (== {P('KTurn')} 0) (== {P('KAtt')} 0)))")} (if (> {P('KBst')} 0) {txt(q('Boost +20'),286,125,GO)})
      (if (or (== _ph 1) (== _ph 3))
        (bind _o {si('(- _cur 6)',0,'(> _cur 6)')})
        {box(4,4,188,148)} {txt(ss('"PICK YOUR FIRST BEASTKIN"',cat('"YOUR HAND "',st('(+ 1 _cur)'),'"/"',st('_nh')),'(== _ph 1)'),12,11,GO)}
        (for _i (range 7)
          (bind _n (+ _o _i)) (bind _y (+ 24.0 (* 18.0 {fl('_i')})))
          (if (< _n _nh)
            (bind _c {pa('CHand',f"({M}Clamp` _n 0 ({M}Max` 0 (- _nh 1)))")})
            (if (== _n _cur) {rect(8,'_y',180,17,SEL)} {ptr(11,'(+ _y 5.0)')})
            {rect(20,'(+ _y 4.0)',8,8,INK)} {rect(21,'(+ _y 5.0)',6,6,f"({M}SelectColor` {ecol(pa('CKe','_c'))} {WH} (< _c 400))")}
            {txt(pa('CKn','_c'),33,'(+ _y 5.0)',WH)} {rtxt(sel(pa('CKs','_c'),['Basic','Stage 1','Stage 2','Spark','Helper'],'String'),184,'(+ _y 5.0)',SOFT)}))
        (if (> _nh 0) (`self.CardInfo` {pa('CHand',f"({M}Clamp` _cur 0 ({M}Max` 0 (- _nh 1)))")} 4.0)))
      (if _ck (`self.CardInfo` {pa('KMon','_cur')} {sf(4.0,82.0,'(< _cur 4)')}))
      ; the lower panel
      (if (not _ck)
      {box(4,154,376,58)}
      (if (== _ph 2)
        {txt(cat('"What will "',pa('CKn',f"({M}Max` 0 {pa('KMon',0)})"),'" do?"'),14,162,SOFT)}
        (for _i (range 6) (bind _x (+ 24.0 (* 124.0 {fl(mod('_i',3))}))) (bind _y (+ 178.0 (* 17.0 {fl(div('_i',3))})))
          {txt(sel('_i',['Hand','Attack','Check','Retreat','End turn','Leave'],'String'),'_x','_y',f"({M}SelectColor` {GO} {WH} (== _i _cur))")} (if (== _i _cur) {ptr('(- _x 11.0)','_y')}))
        (elif (== _ph 5)
          (for _a (range 2)
            (bind _y (+ 161.0 (* 24.0 {fl('_a')}))) (bind _id ({M}Max` 0 {pa('KMon',0)})) (bind _k (+ (* 2 _id) _a)) (bind _can {kcan(0,'_a')})
            (if (== _a _cur) {rect(8,'(- _y 3.0)',368,23,SEL)} {ptr(11,'_y')})
            (`self.Dots` {pa('CCo','_k')} {pa('CNe','_k')} {pa('CKe','_id')} 24.0 (+ _y 1.0)) {txt(move('_id','(+ _a 1)'),60,'_y',f"({M}SelectColor` {WH} {DIM} _can)")} {rtxt(st(pa('CDm','_k')),366,'_y',GO)}
            {txt(ss('"No extra effect"',pa('CFx',pa('CKe','_id')),'(== _a 0)'),60,'(+ _y 10.0)',SOFT)}))
        (elif (== _ph 7) (if (> {ln_('KQ')} 0) {txt(pa('KQ',0),16,166,WH,58)}) {txt(q('^E'),362,198,SOFT)})
        (elif (== _ph 11) {txt(q('Leave the table? This game will not count.'),16,166,WH)} {txt(q('^E leave      ^X keep playing'),16,190,CY)})
        (elif (== _ph 9) {txt(q('Choose who comes in from the bench.'),16,166,WH)} {txt(q('^E send in'),16,190,CY)})
        (elif (== _ph 4) {txt(ss(cat('"Use "',pa('CKn',f"({M}Max` 0 {pa('CHand',f'({M}Clamp` {P("KSel")} 0 ({M}Max` 0 (- _nh 1)))')})"),'" on which Beastkin?"'),'"Who comes in from the bench?"',f"(>= {P('KSel')} 0)"),16,166,WH,58)} {txt(q('^E choose      ^X back'),16,190,CY)})
        (elif (== _ph 3) (bind _hc ({M}Max` 0 {pa('CHand','({M}Clamp` _cur 0 ({M}Max` 0 (- _nh 1)))'.replace('{M}',M))})) {txt(ss(sel(pa('CKs','_hc'),['Put it on your bench. Three can wait there.','Play it on the Beastkin it evolves from.','Play it on the Beastkin it evolves from.','',''],'String'),pa('CKt','_hc'),'(< _hc 300)'),16,166,WH,58)} {txt(q('^E play      ^X back'),16,190,CY)})
        (elif (== _ph 1) {txt(q('A basic Beastkin fights first. The rest wait in your hand.'),16,166,WH,58)} {txt(q('^E choose'),16,190,CY)})
        (else {txt(cat(pa('CName',P('CWho')),'" is thinking..."'),16,166,SOFT)}))))))
(fn `DrawStyle`
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.72))}
  {box(6,4,160,208)} {box(172,4,206,208)}
  {txt(q('YOUR LOOK'),18,12,CY)} {txt(q('PICK YOUR STYLE'),184,12,CY)}
  (`self.HunterBig` 4.0 18.0 0 2.0)
  (for _i (range 3)
    (`self.Hunter` (+ 22.0 (* 48.0 {fl('_i')})) 174.0 (+ {sel('_i',[0,6,9])} {MARCH(6)})))
  (for _r (range 11)
    (bind _y (+ 26.0 (* 15.0 {fl('_r')})))
    (bind _here (== _r {P('Cursor')}))
    (if _here {rect(177,'(- _y 3.0)',196,13,SEL)})
    (`self.Text` {sel('_r',['Character', 'Skin tone', 'Hairstyle', 'Hair color', 'Headwear', 'Top', 'Bottoms', 'Shoes', 'Extras', 'Surprise me', 'Done'],'String')} 184.0 _y ({M}SelectColor` {GO} {SOFT} _here) 99 999)
    (if (< _r 9)
      (`self.Text` {ss('"None, with a dress"',pa('StyleN',f"(+ {pa('StyleO','_r')} {look('_r')})"),f"(and (== _r 6) (>= {look(5)} 20))")} 268.0 _y {WH} 99 999)
      (if _here {txt(q('<'),258,'_y',GO)} {txt(q('>'),365,'_y',GO)})))
  {txt(q('^H change   ^E next'),184,196,SOFT)})
(fn `DrawRegion`
  {ME}
  (if (> {P('WarpT')} 0.0) {rect(-400,-300,1200,900,f"({M}MakeColor` 0.03 0.02 0.07 {P('WarpT')})")})
  (if (> {P('RegionT')} 0.0)
    (bind _slide (* -40.0 {mx(0.0,'(- 1.0 (* 3.0 '+P('RegionT')+'))')}))
    (`self.Panel` 10.0 (+ 8.0 _slide) {mx(132.0,'(+ 18.0 (* 6.0 '+fl('('+ST+'Len` '+pa('RegN','('+M+'Max` 0 '+P('Region')+')')+')')+'))')} 20.0)
    (`self.Text` {pa('RegN',f"({M}Max` 0 {P('Region')})")} 19.0 (+ 14.0 _slide) {WH} 99 999)))
(fn `DrawSplash`
  {ME}
  {rect(-400,-300,1200,900,col('0c041c'))}
  (bind _t {P('SplT')})
  (bind _fade {c01('(/ (- 420.0 _t) 36.0)')})
  (for _i (range 60)
    {rect(f"(- {fl(mod('(* _i 137)',560))} 88.0)",f"(- ({M}Percent_FloatFloat` (+ {fl(mod('(* _i 71)',240))} (* _t (* 0.35 {fl('(+ 1 '+mod('_i',3)+')')}))) 240.0) 12.0)",'(* 0.7 '+fl('(+ 1 '+mod('_i',3)+')')+')','(* 0.7 '+fl('(+ 1 '+mod('_i',3)+')')+')',col('9678dc'))})
  ; the void tears open, a cannon climbs out, and it all shuts again behind it
  (bind _o {c01('(/ (- _t 8.0) 40.0)')})
  (bind _g (* (* _o _o) (- 3.0 (* 2.0 _o))))
  (bind _r1 (* {step('70.0')} {c01('(- 1.0 (/ (- _t 70.0) 18.0))')}))
  (bind _r2 (* {step('98.0')} {c01('(- 1.0 (/ (- _t 98.0) 18.0))')}))
  (bind _kick {mx('_r1','_r2')})
  ; the hunter strides in from the left; drawn half again as large as in battle
  {rect(-60,208,520,2,col('4a2c78'))} {rect(-60,210,520,90,col('1c0c34'))}
  {s('S','(* 1.5 (`self.S`))')}
  (`self.HunterWith` (- (- (* 110.0 _g) 120.0) (* 6.0 _kick)) (+ 44.0 (* {sf(2.0,0.0,'(< _o 1.0)')} ({M}Abs` {sin('(* 0.3 _t)')}))) 0 21)
  {s('S','(/ (`self.S`) 1.5)')}
  ; each shot throws out a word that grows as it flies home
  {word('deth','70.0','95.0')}
  {word('media','98.0','152.0')}
  (if (> _kick 0.55) {art('flash','104.0','139.0','(* 0.42 _kick)')})
  (for _i (range 10)
    (if (and (> _kick 0.0) (> _t 70.0))
      {rect(f"(+ 100.0 (* (- 1.0 _kick) (+ 14.0 (* 7.0 {fl('_i')}))))",f"(- 142.0 (* (- 1.0 _kick) (+ 4.0 {fl(mod('(* _i 37)',52))})))",'(* 4.0 _kick)','(* 4.0 _kick)',"("+M+"SelectColor` "+col('ffd65a')+" "+col('ff5ab4')+" (== "+mod('_i',2)+" 0))")}))
  ; two sleepers rise out of the letters as shadows, then turn solid
  (if (>= _t 172.0) {sleeper('dragon',202,60)} {sleeper('monk',283,28)}
    (bind _zl {mn('_fade',c01('(/ (- _t 252.0) 20.0)'))})
    (for _i (range 6)
      (bind _za {mod(tr("(+ _t (* 30.0 "+fl(mod('_i',3))+"))"),90)})
      {txt(q('z'),f"(+ {sf('287.0','156.0','(>= _i 3)')} (/ {fl('_za')} 8.0))",f"(- {sf('20.0','32.0','(>= _i 3)')} (/ {fl('_za')} 5.0))",col('96ffaa',f"(* _zl (- 1.0 (/ {fl('_za')} 90.0)))"))})))
(fn `DrawTitle`
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.42))}
  {s('TextSize',4.0)}
  {txt(q('BODEGA'),37,43,INK)} {txt(q('BODEGA'),36,40,GO)} {txt(q('BEASTS'),205,43,INK)} {txt(q('BEASTS'),204,40,CY)}
  {s('TextSize',1.0)}
  {rect(64,75,255,13,col('08060a',.6))}
  {txt(q('created by DethDatGamer AKA Jarron Person'),69,78,WH)}
  {rect(323,75,49,13,col('08060a',.6))} {txt(q('v1.14.0'),327,78,CY)}
  {s('TextSize',1.0)}
  (bind _show (* 5 {mod(tr('(/ '+P('Clock')+' 2.5)'),40)}))
  (for _i (range 5) {mini('(+ _show _i)',0,f"(+ 82.0 (* 47.0 {fl('_i')}))",'88.0',fr=MARCH(4))})
  (if (> {P('SlotStep')} 0)
    {box(62,92,260,118)}
    {txt(ss('"CONTINUE WHICH GAME?"',ss('"REMOVE WHICH GAME?"','"NEW GAME: PICK A SLOT"',f"(== {P('SlotStep')} 3)"),f"(== {P('SlotStep')} 1)"),74,99,CY)}
    (for _i (range 3)
      (bind _sy (+ 110.0 (* 28.0 {fl('_i')}))) (bind _on (== _i {P('Cursor')})) (bind _us (> {pa('SlotU','_i')} 0))
      {rect(68,'_sy',248,26,ROW)} (if _on {rect(68,'_sy',248,26,SEL)}) (if (and _us (== _i {P('SaveN')})) {rect(68,'_sy',3,26,GO)})
      (if _us {mini(pa('SlotP','_i'),0,74,'(- _sy 3.0)')})
      {txt(cat(st('(+ _i 1)'),'"  "',ss(ss(cat('"Remove "',pa('SlotT','_i'),'" for good?"'),'"Press ^E to erase this game"',f"(== {P('SlotStep')} 3)"),pa('SlotT','_i'),f"(and _on {P('Confirming')})")),110,'(+ _sy 5.0)',f"({M}SelectColor` {GO} {WH} _on)")}
      (if (and (and _on {P('Confirming')}) (== {P('SlotStep')} 3))
        {txt(q('Keep it'),140,'(+ _sy 15.0)',f"({M}SelectColor` {GO} {WH} (== {P('Arm')} 0))")} {txt(q('Remove'),216,'(+ _sy 15.0)',f"({M}SelectColor` ({M}MakeColor` 1.0 0.16 0.2 1.0) {WH} (== {P('Arm')} 1))")}
        {ptr(sf(128.0,204.0,f"(== {P('Arm')} 0)"),'(+ _sy 15.0)')}
        (else {txt(pa('SlotX','_i'),128,'(+ _sy 15.0)',SOFT)})))
    {txt(ss('"^E choose   ^X back"',P('Msg'),f"(== {P('Msg')} \"\")"),74,196,SOFT)}
  (else
  (`self.Panel` 122.0 122.0 140.0 {sf(70.0,40.0,P('HasSave'))})
  
  (for _j (range {si(4,2,P('HasSave'))})
    (`self.Text` {sel(si('_j','(+ 1 (* 2 _j))',P('HasSave')),['Continue','New game','Remove saves','Quit'],'String')} 148.0 (+ 130.0 (* 15.0 {fl('_j')})) ({M}SelectColor` {GO} {WH} (== _j {P('Cursor')})) 18 999))
  {ptr(133,f"(+ 130.0 (* 15.0 {fl(P('Cursor'))}))")}
  {txt(q('^M move   ^S run   ^E select   ^X back   ^T menu'),36,198,SOFT)})))
(fn `DrawParty`
  {ME}
  {box(4,4,376,208)}
  {txt(ss('"SWAP WITH WHOM?"',ss('"CHOOSE WHO STEPS IN"','"YOUR TEAM   ^E choices   ^R field note"',f"(== {P('Mode')} 2)"),f"(and (== {P('Mode')} 4) (>= {P('Picked')} 0))"),16,12,CY)}
  {txt(cat(st(plen()),'" / 10"'),330,12,GO)}
  (for _i (range 10)
    (bind _x (+ 10.0 (* 184.0 {fl(div('_i',5))})))
    (bind _y (+ 24.0 (* 36.0 {fl(mod('_i',5))})))
    {rect('_x','_y',180,34,ROW)}
    (if (== _i {P('Cursor')}) {rect('_x','_y',180,34,SEL)})
    (if (and (== {P('Mode')} 4) (== _i {P('Picked')})) {rect('_x','_y',3,34,GO)})
    (if (< _i {plen()})
      (bind _hpm {mhp(pa('PSpecies','_i'),pa('PLevel','_i'))})
      (bind _hf (/ {fl(pa('PHP','_i'))} {fl('_hpm')}))
      {mini(pa('PSpecies','_i'),0,'(+ _x 3.0)','(+ _y 1.0)')}
      {txt(nn('_i'),'(+ _x 38.0)','(+ _y 4.0)')}
      {rtxt(cat('"Lv "',st(pa('PLevel','_i'))),'(+ _x 172.0)','(+ _y 4.0)',SOFT)}
      {bar('(+ _x 39.0)','(+ _y 15.0)',84,'_hf')}
      {rtxt(cat(st(pa('PHP','_i')),'"/"',st('_hpm')),'(+ _x 172.0)','(+ _y 14.0)')}
      {txt(sel(pa('Elem',pa('PSpecies','_i')),EL,'String'),'(+ _x 38.0)','(+ _y 23.0)',ecol(pa('Elem',pa('PSpecies','_i'))))}
      {rect('(+ _x 92.0)','(+ _y 27.0)',80,2,INK)} {rect('(+ _x 92.0)','(+ _y 27.0)',f"(* 80.0 {GRO(pa('PXP','_i'),pa('PLevel','_i'))})",2,CY)})))
; Lamps, echo pads and code locks
(fn `DrawTrial`
  {ME}
  {rect(-400,-300,1200,900,col('140c24',.86))}
  (bind _k {P('PKind')}) (bind _n {P('PN')}) (bind _dj (< {P('PZId')} 10))
  {box(10,8,200,200)}
  (if (== _k 1)
    (bind _sz (/ 176.0 {fl('_n')}))
    (for _i (range ({AR}Array_Length` {P('PZ')}))
      (bind _x (+ 22.0 (* _sz {fl(mod('_i','_n'))}))) (bind _y (+ 20.0 (* _sz {fl(div('_i','_n'))}))) (bind _on (> {pa('PZ','_i')} 0))
      (if (== _i {P('PB')}) {rect('_x','_y','(- _sz 4.0)','(- _sz 4.0)',GO)})
      {rect('(+ _x 2.0)','(+ _y 2.0)','(- _sz 8.0)','(- _sz 8.0)',INK)}
      {rect('(+ _x 4.0)','(+ _y 4.0)','(- _sz 12.0)','(- _sz 12.0)',f"({M}SelectColor` {col('ffc83c')} {col('3a3050')} _on)")}
      {rect('(+ _x (* 0.32 _sz))','(+ _y (* 0.32 _sz))','(* 0.28 _sz)','(* 0.28 _sz)',f"({M}SelectColor` {col('fff8d8')} {col('524870')} _on)")}))
  (if (== _k 2)
    (bind _step ({M}FFloor` (/ (- {FT} 0.8) 0.6))) (bind _in ({M}FMod` {mx(0.0,f'(- {FT} 0.8)')} 0.6))
    (bind _show (and (and (>= _step 0) (< _step _n)) (< _in 0.42)))
    (bind _lit {si(pa('PZ',f'({M}Clamp` _step 0 (- _n 1))'),si(P('PPad'),-1,f"(< (- {P('Clock')} {P('PFl')}) 0.22)"),'_show')})
    (for _i (range 4)
      (bind _x (+ 82.0 (* 54.0 {sel('_i',[0,-1,1,0],'Float')}))) (bind _y (+ 80.0 (* 54.0 {sel('_i',[1,0,0,-1],'Float')}))) (bind _on (== _i _lit))
      {rect('_x','_y',50,50,INK)}
      {rect('(+ _x 3.0)','(+ _y 3.0)',44,44,f"({M}SelectColor` (select `int` _i :`0` {col('ffd65a')} :`1` {col('5ae0ff')} :`2` {col('ff6ac0')} :`3` {col('7cf08c')} :!type \"LinearColor Structure\") (select `int` _i :`0` {col('5c4a1c')} :`1` {col('1c4c5c')} :`2` {col('5c2046')} :`3` {col('24562c')} :!type \"LinearColor Structure\") _on)")}
      {txt(sel('_i',['Down','Left','Right','Up'],'String'),'(+ _x 13.0)','(+ _y 21.0)',WH)})
    (for _i (range _n) {rect("(+ 22.0 (* 11.0 "+fl('_i')+"))",194,8,6,f"({M}SelectColor` {GO} {ROW} (< _i {P('PB')}))")}))
  (if (== _k 3)
    (for _i (range 4)
      (bind _x (+ 26.0 (* 44.0 {fl('_i')}))) (bind _d {pa('PG','_i')})
      (if (== _i {P('PB')}) {rect('(- _x 2.0)',18,40,44,GO)}) {rect('_x',20,36,40,INK)} {rect('(+ _x 2.0)',22,32,36,ecol(sel('_d',[0,5,9,8,4,6])))}
      {s('TextSize',2.0)} {txt(st('(+ _d 1)'),'(+ _x 12.0)',34,INK)} {s('TextSize',1.0)})
    (for _g (range {div(f"({AR}Array_Length` {P('PH')})",6)})
      (bind _y (+ 74.0 (* 21.0 {fl('_g')})))
      (for _i (range 4) (bind _d {pa('PH','(+ (* 6 _g) _i)')}) {rect("(+ 26.0 (* 20.0 "+fl('_i')+"))",'_y',17,17,ecol(sel('_d',[0,5,9,8,4,6])))} {txt(st('(+ _d 1)'),"(+ 32.0 (* 20.0 "+fl('_i')+"))",'(+ _y 5.0)',INK)})
      {txt(cat(st(pa('PH','(+ (* 6 _g) 4)')),'" right"'),112,'(+ _y 5.0)',GO)} {txt(cat(st(pa('PH','(+ (* 6 _g) 5)')),'" near"'),162,'(+ _y 5.0)',CY)}))
  (if {P('PDone')} {rect(14,12,192,192,f"({M}MakeColor` 1.0 0.95 0.7 {mx(0.0,'(- 0.8 '+FT+')')})")})
  {box(220,8,156,200)}
  {txt(ss(cat(sel(f"({M}Min` 9 {P('PZId')})",DOJN,'String'),'" DOJO"'),ss('"GOLDSPIRE LOCK"','"BUREAU LOCK"',f"(< {P('PZId')} 12)"),'_dj'),232,18,CY)}
  {txt(sel('_k',['','LAMPS','ECHO','CODE'],'String'),232,32,GO)}
  {txt(sel('_k',['','Turn every lamp on. Each switch flips its own lamp and the ones beside it.','Watch the pads light up, then play the same pattern back.','Find four secret numbers from 1 to 6. Right: correct spot. Near: correct number, wrong spot.'],'String'),232,50,WH,22)}
  {txt(cat(sel('_k',['','Switches ','Misses ','Tries '],'String'),st(P('Moves'))),232,128,GO)}
  {txt(sel('_k',['','^M: move','^M: play it','^M: set code'],'String'),232,146,SOFT)} {txt(sel('_k',['','^E: flip','^E: hear it again','^E: try it'],'String'),232,158,SOFT)} {txt(q('^X: leave'),232,170,SOFT)}
  (if {P('PDone')} {txt(q('Passed!'),232,188,GO)}))
; The garage list
(fn `DrawRides`
  {ME}
  {box(8,4,368,208)} {txt(q('YOUR RIDES'),20,12,CY)} {rtxt(cat('"Deth $ "',st(P('Coins'))),366,12,GO)}
  (bind _c {P('Cursor')}) (bind _k ({M}Max` 0 (- _c 1)))
  (for _i (range 6)
    (bind _y (+ 28.0 (* 26.0 {fl('_i')}))) (bind _r ({M}Max` 0 (- _i 1))) (bind _own (or (== _i 0) (> {pa('Rides','_r')} 0)))
    {rect(18,'_y',206,24,ROW)} (if (== _i _c) {rect(18,'_y',206,24,SEL)}) (if (== _i {P('Ride')}) {rect(18,'_y',3,24,GO)})
    (if (> _i 0) {vehicle('_r',2,24,'(- _y 3.0)',28)} (else {s('S','(* 0.75 (`self.S`))')} (`self.Hunter` (/ 26.0 0.75) (/ (- _y 1.0) 0.75) 0) {s('S','(/ (`self.S`) 0.75)')}))
    {txt(ss('"On foot"',pa('RideN','_r'),'(== _i 0)'),60,'(+ _y 8.0)',f"({M}SelectColor` {WH} {DIM} _own)")}
    {txt(ss(ss('"In use"','"Yours"',f"(== _i {P('Ride')})"),cat('"$ "',st(pa('RideP','_r'))),'_own'),156,'(+ _y 8.0)',f"({M}SelectColor` {CY} {SOFT} _own)")})
  {rect(234,28,132,122,ROW)}
  (if (> _c 0) (if (or (== _k 2) (== _k 4)) {vehicle('_k',1,252,34,96)} (else {s('S','(* 2.0 (`self.S`))')} (`self.Mounted` 142.0 47.0 (+ _k 1) 1 0.0) {s('S','(/ (`self.S`) 2.0)')})) {txt(sel('_k',['Twice walking speed','Faster than a bike','No wild battles','Sail on water','Fly anywhere free'],'String'),242,134,CY)}
    (else (`self.HunterBig` 260.0 42.0 0 1.0) {txt(q('Your own two feet'),242,134,CY)}))
  (if (> _c 0) (for _q (range 6)
    (if (== _q {pa('RideC','_k')}) {rect("(+ 242.0 (* 20.0 "+fl('_q')+"))",154,16,16,GO)})
    {rect("(+ 244.0 (* 20.0 "+fl('_q')+"))",156,12,12,f"({M}SelectColor` (select `int` _k :`0` {col('f04848')} :`1` {col('28b0a0')} :`2` {col('9a50e0')} :`3` {col('d86038')} :`4` {col('3c90d8')} :!type \"LinearColor Structure\") (select `int` _q :`0` {W_} :`1` {col('e83c4c')} :`2` {col('3878e8')} :`3` {col('38b060')} :`4` {col('ff62b0')} :`5` {col('3c3a4c')} :!type \"LinearColor Structure\") (== _q 0))")}))
  {txt(ss(P('Msg'),'"^E ride   ^H color   ^X back"',f'(!= {P("Msg")} "")'),20,192,GO,57)})
; On-screen buttons, placed by the same numbers the thumbs are read with
(fn `DrawTouch`
  {ME}
  {s('Ox',0.0)} {s('Oy',0.0)}
  (bind _c {P('TCell')}) (bind _mul (/ _c 18.0))
  (bind _cx (+ 5.0 (* 1.5 _c))) (bind _cy (- {v('VH')} (+ {P('TUp')} (* 1.5 _c))))
  (for _i (range 4)
    (bind _x (+ (- _cx (* 0.5 _c)) (* _c {sel('_i',[0,-1,1,0],'Float')}))) (bind _y (+ (- _cy (* 0.5 _c)) (* _c {sel('_i',[1,0,0,-1],'Float')}))) (bind _on (== _i {P('TDir')}))
    {rect('_x','_y','_c','_c',col('08060a',.26))} {rect('(+ _x 1.0)','(+ _y 1.0)','(- _c 2.0)','(- _c 2.0)',f"({M}SelectColor` {col('ff5cb8',.5)} {col('f4f0ff',.14)} _on)")}
    (for _q (range 4)
      (bind _wd (* _mul (+ 2.0 (* 2.0 {fl('_q')}))))
      (bind _k2 (* _mul {fl('_q')}))
      (if (== _i 0) {rect('(- (+ _x (* 0.5 _c)) (* 0.5 _wd))','(- (+ _y (* 11.0 _mul)) _k2)','_wd','_mul',col('ffffff',.78))})
      (if (== _i 3) {rect('(- (+ _x (* 0.5 _c)) (* 0.5 _wd))','(+ (+ _y (* 6.0 _mul)) _k2)','_wd','_mul',col('ffffff',.78))})
      (if (== _i 1) {rect('(+ (+ _x (* 6.0 _mul)) _k2)','(- (+ _y (* 0.5 _c)) (* 0.5 _wd))','_mul','_wd',col('ffffff',.78))})
      (if (== _i 2) {rect('(- (+ _x (* 11.0 _mul)) _k2)','(- (+ _y (* 0.5 _c)) (* 0.5 _wd))','_mul','_wd',col('ffffff',.78))})))
  (`self.PadButton` (- (- {v('VW')} (+ 4.0 (* 0.5 {P('TBig')}))) (* 0.5 {P('TBig')})) (- (- {v('VH')} (+ {P('TMid')} (+ 2.5 (* 0.5 {P('TBig')})))) (* 0.5 {P('TBig')})) {P('TBig')} "E" 6.0 (> {pa('Btn',4)} 0))
  (`self.PadButton` (- (- {v('VW')} (+ 4.0 (* 0.5 {P('TBig')}))) (* 0.5 {P('TBig')})) (- (- {v('VH')} (- {P('TMid')} (+ 2.5 (* 0.5 {P('TBig')})))) (* 0.5 {P('TBig')})) {P('TBig')} "X" 6.0 (> {pa('Btn',5)} 0))
  (`self.PadButton` (- (- {v('VW')} (+ 4.0 (* 0.5 {P('TBig')}))) (* 0.5 36.0)) (- 22.0 (* 0.5 36.0)) 36.0 "TAB" 18.0 (> {pa('Btn',6)} 0))
  (if (or (== {P('Mode')} 1) (== {P('Mode')} 20)) (`self.PadButton` (- (- {v('VW')} {sf(f"(+ 27.0 {P('TBig')})",f"(+ 4.0 (* 0.5 {P('TBig')}))",P('Phone'))}) 19.0) (- (- {v('VH')} (+ {P('TMid')} {sf(f"(+ 2.5 (* 0.5 {P('TBig')}))",f"(+ 27.5 {P('TBig')})",P('Phone'))})) 19.0) 38.0 "RUN" 18.0 {P('RunLock')}))
  (if (or (or (== {P('Mode')} 1) (== {P('Mode')} 9)) (and (== {P('Mode')} 4) (== {P('Sub')} 3))) (`self.PadButton` (- 24.0 (* 0.5 36.0)) (- 22.0 (* 0.5 36.0)) 36.0 "R" 6.0 (> {pa('Btn',8)} 0)))
  (if (and {P('Phone')} (and (== {P('Mode')} 2) (and (>= {P('Phase')} 1) (<= {P('Phase')} 2)))) (`self.PadButton` (- (* 0.5 {v('VW')}) 18.0) 4.0 36.0 "R" 6.0 (> {pa('Btn',8)} 0))))
(fn `PadButton`
  (params (X :type Float) (Y :type Float) (D :type Float) (Label :type String) (Wide :type Float) (Down :type Boolean))
  {rect('(+ X 2.0)','Y','(- D 4.0)','D',col('08060a',.26))} {rect('X','(+ Y 2.0)',2,'(- D 4.0)',col('08060a',.26))} {rect('(- (+ X D) 2.0)','(+ Y 2.0)',2,'(- D 4.0)',col('08060a',.26))}
  {rect('(+ X 2.0)','(+ Y 2.0)','(- D 4.0)','(- D 4.0)',f"({M}SelectColor` {col('ff5cb8',.5)} {col('f4f0ff',.14)} Down)")}
  (`self.Text` Label (+ X (* 0.5 (- D Wide))) (+ Y (- (* 0.5 D) 4.0)) {W_} 99 999))
(fn `DrawFriend`
  (locals (Sp :type Integer) (Lv :type Integer) (Hp :type Integer) (Xp :type Integer) (Nm :type String))
  {ME}
  (bind _i {P('FrI')})
  (switch `int` {P('NotePg')} (:`1` (`self.DrawCard` {P('Note')})) (:`2` (`self.DrawCard2` {P('Note')})) (:Default
  (if (< _i {si(plen(),rlen(),'(== '+P('FrS')+' 0)')})
  (if (== {P('FrS')} 0)
    (set `local.Sp` {pa('PSpecies','_i')}) (set `local.Lv` {pa('PLevel','_i')}) (set `local.Hp` {pa('PHP','_i')}) (set `local.Xp` {pa('PXP','_i')}) (set `local.Nm` {nn('_i')})
    (else (set `local.Sp` {pa('SSpecies','_i')}) (set `local.Lv` {pa('SLevel','_i')}) (set `local.Hp` {pa('SHP','_i')}) (set `local.Xp` {pa('SXP','_i')}) (set `local.Nm` {nn('_i','S')})))
  (bind _sp (`local.Sp`)) (bind _lv (`local.Lv`)) (bind _el {pa('Elem','_sp')}) (bind _hm {mhp('_sp','_lv')})
  {rect(-400,-300,1200,900,col('08060a',.55))}
  {box(8,4,368,208)}
  {rect(18,12,92,92,ROW)}
  {spr('T_PocketBattlers',24,18,80,80,f"(/ {fl('(* 6 '+mod('_sp',5)+')')} 30.0)",f"(/ {fl(div('_sp',5))} 52.0)",1/30,1/52)}
  {txt(cat('"No. "',st('(+ _sp 1)')),18,108,SOFT)} {txt(ss('"In your team"','"In the meadow"','(== '+P('FrS')+' 0)'),18,119,SOFT)}
  {s('TextSize',2.0)} {txt('(`local.Nm`)',120,13,GO)} {s('TextSize',1.0)}
  {txt(name('_sp'),120,34)} {txt(sel('_el',EL,'String'),210,34,ecol('_el'))} {rtxt(cat('"Level "',st('_lv')),366,34)}
  {txt(q('Health'),120,48,SOFT)} {bar(166,50,130,f"(/ {fl('(`local.Hp`)')} {fl('_hm')})")} {rtxt(cat(st('(`local.Hp`)'),'" / "',st('_hm')),366,48)}
  {txt(q('Growth'),120,60,SOFT)} {bar(166,62,130,GRO('(`local.Xp`)','_lv'),CY)} {rtxt(ss('"MAX"',cat(st('(`local.Xp`)'),'" / "',st(need('_lv'))),'(>= _lv 100)'),366,60)}
  {txt(q('Attack'),120,72,SOFT)} {bar(166,74,190,f"({M}FClamp` (/ {fl(pa('Atk','_sp'))} 190.0) 0.05 1.0)",col('ff8a5a'))}
  {txt(q('Speed'),120,84,SOFT)} {bar(166,86,190,f"({M}FClamp` (/ {fl(pa('Spd','_sp'))} 14.0) 0.05 1.0)",CY)}
  {txt(sel('_el',VSN,'String'),120,97,WH,40)}
  {txt(ss(cat('"Grows into "',name(pa('Evo','_sp')),'" at level "',st(pa('EvoLv','_sp'))),'"This is its last form."',f"(> {pa('Evo','_sp')} 0)"),120,119,CY)}
  {rect(18,131,348,1,EDGE)}
  (for _km (range 9)
    (bind _mv {mi('_sp','_km')}) (bind _ok (< _km {nk('_lv')})) (bind _mx (+ 18.0 (* 178.0 {fl(div('_km',5))}))) (bind _my (+ 136.0 (* 11.5 {fl(mod('_km',5))})))
    {txt(pa('MoveN','_mv'),'_mx','_my',f"({M}SelectColor` {WH} {SOFT} _ok)")}
    {rtxt(ss(MVT('_mv'),cat('"level "',st(sel('_km',SKL))),'_ok'),'(+ _mx 168.0)','_my',f"({M}SelectColor` {GO} {SOFT} _ok)")})
  {txt(q('Power, hit chance'),18,199,SOFT)} {txt(q('^E field notes   ^H next   ^X back'),150,199,SOFT)})
  )))
(fn `DrawItems`
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.55))}
  {box(4,4,180,160)} {box(188,4,192,160)} {box(4,168,376,44)}
  {txt(q('ITEMS'),16,12,CY)} {rtxt(cat('"Deth $ "',st(P('Coins'))),176,12,GO)}
  (bind _c ({M}Clamp` {P('Cursor')} 0 4)) (bind _w ({M}Clamp` {P('FrI')} 0 (- {plen()} 1)))
  (for _i (range 5)
    (bind _y (+ 34.0 (* 24.0 {fl('_i')}))) (bind _have {sel('_i',[pa('Bag',0),pa('Bag',1),pa('Bag',2),P('Treats'),P('Calm')])})
    {rect(10,'(- _y 6.0)',168,20,f"({M}SelectColor` {SEL} {ROW} (== _i _c))")} (if (== _i _c) {rect(10,'(- _y 6.0)',2,20,GO)})
    {txt(sel('_i',['Corner Wrap','Block Plate','Wake-up Tea','Beast treats','Ginger brew'],'String'),20,'_y',f"({M}SelectColor` {WH} {DIM} (> _have 0))")}
    {rtxt(ss(cat('"x"',st('_have')),cat(st('_have'),'" steps"'),'(< _i 4)'),172,'_y',f"({M}SelectColor` {GO} {DIM} (> _have 0))")})
  {txt(sel('_c',['Corner Wrap','Block Plate','Wake-up Tea','Beast treats','Ginger brew'],'String'),200,12,GO)}
  {txt(sel('_c',['Fills half of one friend\'s health. Works in battle too.','Fills all of one friend\'s health. Works in battle too.','Wakes a friend who is out cold, with half health.','Each spark you fire uses one and catches better.','Wild Beastkins leave you alone until the steps run out.'],'String'),200,26,WH,28)}
  (if (< _c 3)
    {txt(q('SHARE IT WITH'),200,66,CY)} {rect(194,80,180,60,ROW)}
    {ptr(362,105)} {' '.join(rect(f"{206-a_}",f"{105+b_}",2,h_,GO) for a_,b_,h_ in ((2,0,8),(4,1,6),(6,2,4)))}
    {mini(pa('PSpecies','_w'),0,212,88,40,fr=MARCH(3))}
    (bind _top {mhp(pa('PSpecies','_w'),pa('PLevel','_w'))}) (bind _hp {pa('PHP','_w')})
    {txt(nn('_w'),258,88,WH)} {txt(cat('"Level "',st(pa('PLevel','_w'))),258,99,SOFT)}
    {bar(258,112,94,f"(/ {fl('_hp')} {fl('_top')})",f"({M}SelectColor` {col('6ee07a')} {col('ff6a5a')} (> (* 3 _hp) _top))")}
    {txt(ss('"Out cold"',cat(st('_hp'),'" / "',st('_top')),'(<= _hp 0)'),258,124,SOFT)}
    {txt(q('^E share   ^M pick a friend'),200,148,GO)}
    (else {txt(q('WHERE TO GET IT'),200,80,CY)} {txt(ss('"Dot\'s Bodega and every Item Shop. Wren and Goldspire bosses drop them too."','"Dot\'s Bodega and every Item Shop. One bottle lasts 150 steps."','(== _c 3)'),200,93,WH,28)}))
  {txt(ss('"Food for the road. The same bag opens under Items in a battle.   ^X back"',P('Msg'),f'(== {P("Msg")} "")'),16,178,WH,57)})
(fn `DrawMagic`
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.55))}
  {box(4,4,172,208)} {box(180,4,200,208)}
  {txt(q('MAGIC'),16,12,CY)} {rtxt(cat(st('(+ 1 '+P('Cursor')+')'),'"/17"'),168,12,SOFT)}
  (bind _c ({M}Clamp` {P('Cursor')} 0 16)) (bind _f ({M}Clamp` (- _c 5) 0 6))
  (for _r (range 11)
    (bind _i (+ _f _r)) (bind _y (+ 28.0 (* 12.0 {fl('_r')})))
    (bind _got (> {si(pa('Spells',f'({M}Min` 5 _i)'),si(P('Charm'),pa('Relic',f'({M}Max` 0 (- _i 7))'),'(== _i 6)'),'(< _i 6)')} 0))
    (if (== _i _c) {rect(10,'(- _y 2.0)',160,12,SEL)} {rect(10,'(- _y 2.0)',2,12,GO)})
    {txt(sel('_i',MGN,'String'),18,'_y',f"({M}SelectColor` {WH} {DIM} _got)")} {rtxt(ss('"Spell"',ss('"Charm"','"Keepsake"','(== _i 6)'),'(< _i 6)'),168,'_y',f"({M}SelectColor` {CY} {DIM} _got)")})
  {txt(q('MAGIC POINTS'),16,168,CY)} {rtxt(cat(st(P('HMP')),'" / "',st(P('MMax'))),168,168,GO)} {bar(16,181,150,f"(/ {fl(P('HMP'))} {fl(f'({M}Max` 1 '+P('MMax')+')')})",col('7a8cff'))} {txt(q('^X back'),16,196,SOFT)}
  (bind _own (> {si(pa('Spells',f'({M}Min` 5 _c)'),si(P('Charm'),pa('Relic',f'({M}Max` 0 (- _c 7))'),'(== _c 6)'),'(< _c 6)')} 0))
  {rect(248,14,64,64,ROW)}
  (bind _tc ({M}SelectColor` {W_} {col('2c2a30')} _own)) (bind _k ({M}Max` 0 (- _c 7)))
  (if (> _c 6) {spr('T_PocketRelics',248,14,64,64,f"(/ {fl(mod('_k',5))} 5.0)",f"(/ {fl(div('_k',5))} 2.0)",.2,.5,'_tc')}
    (elif (== _c 0) {' '.join(rect(248+x_*4,14+y_*4,w_*4,4,"({M}SelectColor` {col('ffe070')} {col('2c2a30')} _own)".replace('{M}',M).replace("{col('ffe070')}",col('ffe070')).replace("{col('2c2a30')}",col('2c2a30'))) for y_,x_,w_ in ((2,7,4),(3,6,4),(4,6,4),(5,5,4),(6,5,7),(7,4,7),(8,7,4),(9,7,3),(10,6,3),(11,6,2),(12,5,2),(13,5,1)))})
    (elif (== _c 5) {' '.join(rect(248+x_*4,14+y_*4,w_*4,h_*4,"({M}SelectColor` {A} {B} _own)".replace('{M}',M).replace('{A}',col('7af0a0')).replace('{B}',col('2c2a30'))) for x_,y_,w_,h_ in ((6,3,4,10),(3,6,10,4)))})
    (else {spr('T_PocketMagic',248,14,64,64,f"(/ (+ 48.0 (* 32.0 {fl(sel('_c',[0,1,2,4,3,0,0]))})) 256.0)",0,32/256,.5,'_tc')}))
  {txt(sel('_c',MGN,'String'),192,86,GO)} {txt(ss('"Yours"','"Not yours yet"','_own'),192,98,f"({M}SelectColor` {col('6ee07a')} {SOFT} _own)")}
  {txt(sel('_c',MGD,'String'),192,114,WH,30)}
  (if (< _c 6) {txt(cat(ss('"Heals   "',cat('"Power "',st(pa('SpPow','_c')),'"   "'),'(== _c 5)'),cat('"Uses "',st(pa('SpCost','_c')),'" magic"')),192,154,CY)} (elif (> _c 6) {txt(q('Works by itself'),192,154,CY)}))
  {txt(q('HOW TO GET IT'),192,172,CY)} {txt(ss(ss('"You start with this one."','"Moonlit Remedies in Lanternport sells it."','(or (== _c 0) (== _c 5))'),'"Already in your pocket."','(not _own)'),192,184,SOFT,30)})
(fn `DrawTroph`
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.55))}
  {box(8,4,196,208)} {box(208,4,168,208)}
  {txt(q('TROPHIES'),20,12,CY)} {rtxt(cat(st(P('Won7')),'" of 15 won"'),194,12,GO)}
  (bind _c ({M}Clamp` {P('Cursor')} 0 14)) (bind _got (> {pa('Trophies','_c')} 0))
  (for _i (range 15)
    (bind _x (+ 16.0 (* 36.0 {fl(mod('_i',5))}))) (bind _y (+ 28.0 (* 44.0 {fl(div('_i',5))})))
    {rect('_x','_y',34,42,f"({M}SelectColor` {SEL} {ROW} (== _i _c))")} (if (== _i _c) {rect('_x','(+ _y 40.0)',34,2,GO)})
    {spr('T_PocketTrophies15','(+ _x 3.0)','(+ _y 6.0)',28,28,f"(/ {fl('_i')} 15.0)",0,1/15,1,f"({M}SelectColor` {W_} {col('2c2a30')} (> {pa('Trophies','_i')} 0))")})
  {txt(q('Every trophy adds 3 magic.'),20,166,WH)} {txt(q('3 open more homes, rides.'),20,177,SOFT)} {txt(q('5 wake Holo grow.'),20,188,SOFT)} {txt(q('10 dojos open the pagoda.'),20,199,SOFT)}
  ; the chosen one turns in the light
  {rect(218,12,148,62,ROW)}
  (bind _w (* 56.0 {sf(f"(+ 0.12 (* 0.88 ({M}Abs` ({M}Cos` (* 1.6 {P('Clock')})))))",1.0,'_got')}))
  {spr('T_PocketTrophies15','(- 292.0 (* 0.5 _w))',15,'_w',56,f"(/ {fl('_c')} 15.0)",0,1/15,1,f"({M}SelectColor` {W_} {col('1c1a20')} _got)")}
  (bind _hid (and (== _c 14) (<= {pa('Trophies',12)} 0)))
  {txt(ss('"? ? ?"',sel('_c',TRN,'String'),'_hid'),218,80,GO)} {txt(ss('"Won"','"Not won yet"','_got'),218,91,f"({M}SelectColor` {col('6ee07a')} {SOFT} _got)")}
  {txt(q('HOW TO WIN IT'),218,105,CY)} {txt(ss('"Somebody hums behind the barred door of a cave. Only a champion may knock."',sel('_c',TRW,'String'),'_hid'),218,116,WH,25)}
  {txt(q('WHAT IT GIVES'),218,163,CY)} {txt(sel('_c',TRG,'String'),218,174,WH,25)})
(fn `DrawMenu`
  {ME}
  (switch `int` {P('Sub')}
    (:`0`
      {box(10,6,132,160)}
      {txt(P('PlayerN'),24,13,CY)}
      (`self.HunterArmed` 46.0 16.0 {si(2,3,f"(> {pa('WGun',P('Weapon'))} 0)")})
      {txt(cat('"Team  "',st(plen()),'" / 10"'),24,110,GO)}
      {txt(cat('"Kinds "',st(P('Kinds')),'" / 257"'),24,124)}
      {txt(cat('"Lead  "',nn(0)),24,138,SOFT)}
      {txt(cat('"Deth $ "',st(P('Coins'))),24,152,GO)}
      {box(10,170,220,40)} {txt(q('TROPHIES'),20,178,CY)} {txt(cat(st(P('Won7')),'" / 15"'),20,192,GO)}
      (for _i (range 15) {trophy('_i','(+ 88.0 (* 17.0 '+fl(mod('_i',8))+'))','(+ 173.0 (* 17.0 '+fl(div('_i',8))+'))',f"({M}SelectColor` {W_} {col('2c2a30')} (> {pa('Trophies','_i')} 0))")})
      {box(236,6,138,204)}
      (for _i (range {si(9,11,P('Phone'))}) (`self.Text` {sel(si(10,'_i',f"(and {P('Phone')} (== _i 8))"),['Holo cast','Volume','Save','Title screen','UI colors','Music','Touch','Buttons','Key binds','Upscaler','Close'],'String')} 262.0 (+ 20.0 (* 17.0 {fl('_i')})) ({M}SelectColor` {GO} {WH} (== _i {P('Cursor')})) 99 999))
      {ptr(247,f"(+ 20.0 (* 17.0 {fl(P('Cursor'))}))")} {txt(sel(P('TouchM'),['auto','on','off'],'String'),318,122,CY)} (if (not {P('Phone')}) {txt(sel(P('UpM'),['auto','pixel','off','AMD FSR','NVIDIA'],'String'),318,173,CY)})
      {txt(sel(P('PadSet'),['auto','keyboard','Xbox','PS','Switch'],'String'),318,139,CY)}
      {bar(312,38,48,P('Volume'),CY)})
    (:`1` (if (== {P('NoteO')} 1) (`self.DrawFriend`) (else (`self.DrawParty`)
      (if (> {P('TeamO')} 0)
        (bind _tx (+ 60.0 (* 184.0 {fl(div(P('Cursor'),5))}))) (bind _ty ({M}FMin` 127.0 (+ 46.0 (* 36.0 {fl(mod(P('Cursor'),5))}))))
        {box('_tx','_ty',126,79)}
        {txt(name(pa('PSpecies',P('Cursor'))),'(+ _tx 12.0)','(+ _ty 9.0)',CY)}
        (for _o (range 5) (`self.Text` {ss('"Sure? Press ^E"',sel('_o',['Swap places','Field note','Nickname','Release','Back'],'String'),'(and (== _o 3) (== '+P('Arm')+' 7))')} (+ _tx 24.0) (+ (+ _ty 22.0) (* 11.0 {fl('_o')})) ({M}SelectColor` {GO} {WH} (== (+ _o 1) {P('TeamO')})) 99 999))
        {ptr('(+ _tx 11.0)',f"(+ (+ _ty 22.0) (* 11.0 {fl('(- '+P('TeamO')+' 1)')}))")}))))
    (:`2`
      (if (== {P('NoteO')} 1) (if (== {P('NotePg')} 1) (`self.DrawCard2` {P('Note')}) (else (`self.DrawCard` {P('Note')}))) (else
      {box(8,4,368,208)} {txt(q('FIELD NOTES'),20,12,CY)}
      {txt(cat(st(P('Kinds')),'" / 257"'),160,12,GO)}
      {txt(cat('"Page "',st(f"(+ 1 {div(P('Note'),40)})"),'" of 7"'),304,12,SOFT)}
      (bind _n {P('Note')})
      (bind _first (* 40 {div('_n',40)}))
      (bind _nx (+ 19.0 (* 35.0 {fl(mod('_n',10))}))) (bind _ny (+ 25.0 (* 35.0 {fl(div(mod('_n',40),10))})))
      {rect('_nx','_ny',34,34,GO)} {rect('(+ _nx 1.0)','(+ _ny 1.0)',32,32,SEL)}
      (for _i (range 40)
        (bind _sp (+ _first _i))
        (if (< _sp {ALL})
        (`self.Sprite` "{R}Sprites/T_PocketMinis.T_PocketMinis" (+ 20.0 (* 35.0 {fl(mod('_i',10))})) (+ 26.0 (* 35.0 {fl(div('_i',10))})) 32.0 32.0 (/ {fl(mod('_sp',4))} 4.0) (/ {fl(div('_sp',4))} 65.0) 0.0208333 0.0153846 ({M}SelectColor` {W_} {col('4a4078',1.0)} (> {pa('Dex','_sp')} 0)))))
      (bind _known (> {pa('Dex','_n')} 0))
      {txt(cat('"No. "',st('(+ _n 1)'),'"  "',ss(name('_n'),'"? ? ?"','_known')),20,172)}
      {txt(ss(sel(pa('Elem','_n'),EL,'String'),'""','_known'),170,173,ecol(pa('Elem','_n')))}
      {txt(ss(cat('"Caught "',st(pa('Dex','_n'))),'""','_known'),290,173)}
      {txt(cat('"Home: "',pa('WhereT','_n'),ss(cat('"  ("',st(pa('NeedT','_n')),ss('" trophy)"','" trophies)"',f"(== {pa('NeedT','_n')} 1)")),'""',f"(> {pa('NeedT','_n')} 0)")),20,185,SOFT)}
      {txt(ss(P('Msg'),'"^E info   ^T search   ^X back"',f'(!= {P("Msg")} "")'),20,197,GO)})))
    (:`3` (if (== {P('NoteO')} 1) (`self.DrawFriend`) (else (`self.DrawMeadow`))))
    (:`4` (`self.DrawGear`))
    (:`5` (`self.DrawHolo`))
    (:`6` (`self.DrawColors`))
    (:`7` (`self.DrawStory`))
    (:`8` (`self.DrawMusic`))
    (:`9` (`self.DrawRides`))
    (:`10` (`self.DrawHolo`))
    (:`11` (`self.DrawTroph`))
    (:`12` (`self.DrawItems`))
    (:`13` (`self.DrawMagic`))
    (:`14` (`self.DrawKeys`))))
; Choose your own keyboard keys
(fn `DrawKeys`
  {ME}
  {box(8,4,368,208)} {txt(q('KEY BINDS'),20,12,CY)}
  (bind _cu {P('Cursor')}) (bind _kw {P('KWait')})
  (for _i (range 11)
    (bind _ky (+ {sf(32.0,28.0,'(>= _i 9)')} (* 14.0 {fl('_i')})))
    (bind _kc ({M}SelectColor` {GO} {WH} (== _i _cu)))
    (`self.Text` {sel('_i',KJOB+['Usual keys','Close'],'String')} 34.0 _ky _kc 99 999)
    (if (< _i 9)
      (bind _kn {ss('"?"',pa('KNm',pa('KB',"({M}Min` _i 8)".replace('{M}',M))),'(== _kw (+ _i 1))')})
      {rect(122,'(- _ky 2.0)',50,12,f"({M}SelectColor` {CY} {ROW} (== _kw (+ _i 1)))")}
      (`self.Text` _kn (- 148.0 (* 3.0 {fl(f'({ST}Len` _kn)')})) _ky ({M}SelectColor` {INK} _kc (== _kw (+ _i 1))) 99 999)))
  {ptr(21,f"(+ {sf(32.0,28.0,'(>= _cu 9)')} (* 14.0 {fl('_cu')}))")}
  {rect(186,28,178,122,ROW)}
  (if (> _kw 0)
    {txt(q('PRESS A KEY'),196,36,CY)} {txt(cat('"It will be used for: "',sel('(- _kw 1)',KJOB,'String'),'"."'),196,52,WH,26)} {txt(q('Esc keeps the old key.'),196,86,SOFT,26)}
    (else
      {txt(sel('_cu',['Walk up, or move up in a menu.','Walk down, or move down in a menu.','Walk left, or change a setting.','Walk right, or change a setting.','Talk, choose, throw and say yes.','Go back, say no, or slide a stone.','Opens the menu, and leaves a puzzle.','Get on your ride, open a field note, sort a store and more.','Hold it to run.','Put every key back the way it was.','Back to the menu.'],'String'),196,36,WH,26)}
      {txt(q('Arrows, Enter and Bksp also work, unless you give them another job.'),196,92,SOFT,26)}))
  {txt(ss(ss('"^E change   ^X back"','""','(<= _kw 0)'),P('Msg'),f"(== {P('Msg')} \"\")"),20,198,SOFT,58)})
(fn `DrawMusic`
  {ME}
  {box(8,4,178,208)} {txt(q('MUSIC PLAYER'),20,12,CY)}
  (bind _mt ({M}Clamp` (- {sel(P('Cursor'),MAT)} 7) 0 19)) {rtxt(cat(st(f"(+ 1 {P('Cursor')})"),'"/31"'),178,12,SOFT)}
  (for _i (range 15)
    (bind _y (+ 28.0 (* 12.0 {fl('_i')}))) (bind _ln (+ _mt _i)) (bind _r {sel('_ln',[r_ for r_,_ in MLINES])})
    (if (== _r {P('Cursor')}) {rect(14,'(- _y 2.0)',166,12,SEL)})
    (if (and (>= _r 0) (or (== _r {jrow(P('Jam'))}) (== _r (+ 18 {P('BJam')})))) {rect(19,'(+ _y 1.0)',5,5,CY)})
    {txt(sel('_ln',[n_ for _,n_ in MLINES],'String'),sf(18.0,30.0,'(< _r 0)'),'_y',f"({M}SelectColor` {CY} ({M}SelectColor` {GO} {WH} (== _r {P('Cursor')})) (< _r 0))")})
  {box(194,4,182,208)} {txt(q('NOW PLAYING'),206,12,CY)}
  {txt(sel(f"({M}Clamp` (+ {P('Tune')} 1) 0 24)",['Your playlist']+SONGS,'String'),206,27,GO)}
  {rect(204,40,162,70,INK)} {rect(205,41,160,68,EDGE)} {rect(207,43,156,64,PAN)}
  (if (== {P('VizM')} 8) {txt(q('Visualizer off'),243,71,SOFT)}
    (elif (and (>= {P('Tune')} 0) (>= ({AR}Array_Length` {P('VizC')}) 12)) (`self.VizIn` 211.0 46.0 148.0 58.0)) (else {txt(q('Game music paused'),234,71,SOFT)}))
  {txt(cat('"^H Visualizer: "',sel(P('VizM'),VIZN,'String')),206,114,GO)}
  {txt(q('YOUR PLAYLIST LINK'),206,130,CY)}
  (if (== {P('Link')} "") {txt(q('None yet. Pick Paste a link to add one.'),206,143,SOFT,26)}
    (else (for _i (range 3) {txt(f"({ST}GetSubstring` {P('Link')} (* 26 _i) 26)",206,"(+ 142.0 (* 11.0 "+fl('_i')+"))",SOFT)})))
  {txt(P('Msg'),206,178,GO,26)})
; Growing: light gathers, the outline flickers between old and new, then the new form steps out
(fn `DrawFuse`
  (locals (Old :type Integer) (New :type Integer) (Mix :type Integer) (T :type Float) (A :type Float) (K :type Float))
  {ME}
  (set `local.Old` {pa('GOld',0)}) (set `local.New` {pa('GNew',0)}) (set `local.Mix` {pa('GMix',0)}) (set `local.T` {P('GT')})
  {rect(-400,-300,1200,900,col('08060a'))}
  (bind _e1 {ecol(pa('Elem','(`local.Old`)'))}) (bind _e2 {ecol(pa('Elem',si('(`local.Mix`)','(`local.New`)','(>= (`local.Mix`) 0)')))})
  (if (< (`local.T`) 5.2)
    ; the two walk in from the sides, step on the heart stones, rise and turn to you
    {CUTB(0)}
    (set `local.A` {LT(0,2.2)}) (set `local.K` {LT(2.8,4.4)})
    (bind _up (+ (* 16.0 (`local.K`)) (* (* 3.0 (`local.K`)) {sin('(* 3.0 (`local.T`))')})))
    (for _i (range 4)
      (bind _w (- 76.0 (* 16.0 {fl('_i')})))
      {rect('(- 110.0 (* 0.5 _w))',-150,'_w',290,LC(col('000000',0),'_e1','(* 0.22 (`local.K`))'))}
      {rect('(- 274.0 (* 0.5 _w))',-150,'_w',290,LC(col('000000',0),'_e2','(* 0.22 (`local.K`))'))})
    (for _i (range 18)
      (bind _q ({M}FMod` (+ (* 0.55 (`local.T`)) (* 0.173 {fl('_i')})) 1.0))
      {rect(f"(+ (+ {sf(76.0,240.0,'(== '+mod('_i',2)+' 0)')} (* 7.4 {fl(div('_i',2))})) (* 3.0 {sin('(* 9.0 _q)')}))",'(- 138.0 (* 118.0 _q))',3,3,f"({M}LinearColorLerp` {col('000000',0)} ({M}SelectColor` _e1 _e2 (== {mod('_i',2)} 0)) (* (`local.K`) (- 1.0 _q)))")})
    ; one shared beat runs between them
    (bind _b {LT(3.4,5.0)})
    (for _i (range 21)
      (bind _s (/ {fl('_i')} 20.0))
      (if (and (> _b 0.0) (<= ({M}Abs` (- _s 0.5)) (* 0.5 _b)))
        {rect('(+ 146.0 (* 90.0 _s))',f"(+ 84.0 (* (* 13.0 {sin('(* 3.1416 _s)')}) {sin('(- (* 15.0 _s) (* 9.0 (`local.T`)))')}))",4,4,LC('_e1','_e2','_s'))}))
    (bind _wf (select `int` {mod(tr('(* 7.0 (`local.T`))'),4)} :`0` 0 :`1` 1 :`2` 0 :`3` 2 :!type "Integer"))
    (if (< (`local.T`) 2.8)
      {BT('(`local.Old`)',1,si('_wf',0,'(< (`local.A`) 1.0)'),'(+ -90.0 (* 160.0 (`local.A`)))',66,80)}
      (if (>= (`local.Mix`) 0) {BT('(`local.Mix`)',0,si('_wf',0,'(< (`local.A`) 1.0)'),'(- 394.0 (* 160.0 (`local.A`)))',66,80)}
        (else (`self.HunterBig` (- 394.0 (* 160.0 (`local.A`))) 62.0 0 1.0)))
      (else
        {FR('(`local.Old`)',70,'(- 66.0 _up)',80,GLW('(+ 1.0 (* 0.6 (`local.K`)))'))}
        (if (>= (`local.Mix`) 0) {FR('(`local.Mix`)',234,'(- 66.0 _up)',80,GLW('(+ 1.0 (* 0.6 (`local.K`)))'))}
          (else (`self.HunterBig` 234.0 (- 62.0 _up) 0 1.0)))))
    (else
      ; they spin together in the light, faster and closer, until there is only one
      (set `local.K` {LT(5.2,8.0)})
      (bind _z {sf('(- 1.0 (* 0.66 (`local.K`)))',f"(+ 0.34 (* 0.10 {sin('(* 0.8 (- (`local.T`) 8.0))')}))",'(< (`local.T`) 8.0)')})
      {spr('T_PocketCut',192-192*2.2,84-84*2.2,384*2.2,216*2.2,'(- 0.75 (* 0.25 _z))',"(- 0.175 (* 0.175 _z))",'(* 0.5 _z)','(* 0.45 _z)')}
      (if (< (`local.T`) 8.0)
        (bind _an (+ 3.1416 (+ (* 3.0 (`local.K`)) (* 20.0 (* (`local.K`) (`local.K`))))))
        (bind _r (* 84.0 (- 1.0 (* (`local.K`) (`local.K`)))))
        (bind _lt (+ 1.6 (* 13.0 (* (`local.K`) (* (`local.K`) (`local.K`))))))
        (bind _cx (* _r ({M}Cos` _an))) (bind _cy (* (* 0.36 _r) {sin('_an')}))
        (for _i (range 14)
          (bind _ta (- _an (* 0.11 {fl('_i')})))
          {rect(f"(+ 190.0 (* _r ({M}Cos` _ta)))",f"(+ 88.0 (* (* 0.36 _r) {sin('_ta')}))",5,5,LC('_e1',col('ffffff'),'(* 0.06 '+fl('_i')+')'))}
          {rect(f"(- 190.0 (* _r ({M}Cos` _ta)))",f"(- 88.0 (* (* 0.36 _r) {sin('_ta')}))",5,5,LC('_e2',col('ffffff'),'(* 0.06 '+fl('_i')+')'))})
        {FR('(`local.Old`)','(+ 152.0 _cx)','(+ 44.0 _cy)',80,GLW('_lt'))}
        (if (>= (`local.Mix`) 0) {FR('(`local.Mix`)','(- 152.0 _cx)','(- 44.0 _cy)',80,GLW('_lt'))}
          (else (`self.HunterBig` (- 152.0 _cx) (- 40.0 _cy) 0 1.0)))
        (else
          (bind _ec {ecol(pa('Elem','(`local.New`)'))})
          (bind _o (- (`local.T`) 8.0))
          (for _i (range 36)
            (bind _ra (+ (* 0.1745 {fl('_i')}) (* 0.5 _o))) (bind _rr (+ 30.0 ({M}FMod` (+ (* 120.0 _o) (* 47.0 {fl('_i')})) 190.0)))
            {rect(f"(+ 190.0 (* _rr ({M}Cos` _ra)))",f"(+ 84.0 (* (* 0.7 _rr) {sin('_ra')}))",4,4,f"({M}SelectColor` _ec {col('ffffff')} (!= {mod('_i',3)} 0))")})
          (bind _pop (+ 120.0 (* (* 46.0 {mx(0.0,'(- 1.0 (* 2.0 _o))')}) {sin('(* 9.0 _o)')})))
          {FR('(`local.New`)','(- 192.0 (* 0.5 _pop))',f"(- (- 144.0 _pop) (* 3.0 (+ 1.0 {sin('(* 2.4 _o)')})))",'_pop',GLW(f"(+ 1.0 (* 14.0 {mx(0.0,'(- 1.0 (* 1.5 _o))')}))"))}))))
  {rect(-400,-300,1200,900,f"({M}MakeColor` 1.0 1.0 1.0 {c01(f'(- 1.0 (* 2.6 ({M}Abs` (- (`local.T`) 8.0))))')})")}
  {rect(-400,-300,1200,900,f"({M}MakeColor` 1.0 1.0 1.0 {c01(f'(- 0.8 (* 4.0 ({M}Abs` (- (`local.T`) 5.2))))')})")}
  {box(30,152,324,56)}
  (bind _two {ss(name(f'({M}Max` 0 (`local.Mix`))'),'"You"','(>= (`local.Mix`) 0)')})
  (if (< (`local.T`) 8.0)
    {txt(ss(cat(ss(cat(name('(`local.Old`)'),'" and "','_two'),cat('"You and "',name('(`local.Old`)')),'(>= (`local.Mix`) 0)'),'" step onto the heart stones."'),ss('"Their hearts find the same beat..."','"Closer... brighter... two become one!"','(< (`local.T`) 5.2)'),'(< (`local.T`) 2.8)'),42,162,WH,50)}
    {txt(q('^E skip'),42,191,SOFT)}
    (else
      {txt(cat(name('(`local.Old`)'),'" became "',name('(`local.New`)'),'"!"'),42,162,GO,50)}
      (if (>= {pa('Spec','(`local.New`)')} 0) {txt(cat('"Special move: "',pa('MoveN',f"({M}Max` 0 {pa('Spec','(`local.New`)')})"),'"!"'),42,176,CY)})
      {txt(q('^E continue'),42,191,SOFT)})))
(fn `DrawHatch`
  (locals (New :type Integer) (T :type Float) (Sh :type Float))
  {ME}
  (set `local.New` {pa('GNew',0)}) (set `local.T` {P('GT')})
  {rect(-400,-300,1200,900,col('08060a'))}
  ; the egg rocks in bursts, and harder each time
  (set `local.Sh` (* {sin('(* 26.0 (`local.T`))')} {mx(0.0,sin('(* 3.4 (`local.T`))'))}))
  (if (< (`local.T`) 2.6)
    {CUTB(2)}
    {EGG(0,'(+ 172.0 (* 1.6 (`local.Sh`)))',93,40)}
    {spr('T_PocketCut',128,124,128,40,0,432/480,128/768,40/480)}
    (`self.HunterBig` 246.0 62.0 0 1.0)
    (elif (< (`local.T`) 4.8)
      {spr('T_PocketCut',-192,-124,768,432,0,216/480,.5,216/480)}
      {EGG(si(0,1,'(< (`local.T`) 3.7)'),'(+ 152.0 (* 3.5 (`local.Sh`)))',60,80)}
      {spr('T_PocketCut',64,124,256,80,0,432/480,128/768,40/480)}
      (for _i (range 8)
        (bind _q (* 2.2 (- (`local.T`) 3.7)))
        (if (and (> _q 0.0) (< _q 1.0)) {rect(f"(+ 190.0 (* (+ 30.0 (* 44.0 _q)) ({M}Cos` (* 0.785 {fl('_i')}))))",f"(+ 104.0 (* (+ 30.0 (* 34.0 _q)) {sin('(* 0.785 '+fl('_i')+')')}))",4,4,col('fff4c0'))}))
    )
    (elif (< (`local.T`) 6.6)
      {CUTS()}
      (bind _k {LT(4.8,6.6)})
      (for _i (range 30)
        (bind _ra (+ (* 0.2094 {fl('_i')}) (* 0.7 (`local.T`)))) (bind _rr (- 190.0 ({M}FMod` (+ (* 90.0 (`local.T`)) (* 41.0 {fl('_i')})) 150.0)))
        {rect(f"(+ 190.0 (* _rr ({M}Cos` _ra)))",f"(+ 86.0 (* (* 0.7 _rr) {sin('_ra')}))",3,3,col('ffffff'))})
      (bind _sz (+ 96.0 (* 10.0 _k)))
      (`self.Sprite` "{R}Sprites/T_PocketDaycare.T_PocketDaycare" (+ (- 192.0 (* 0.5 _sz)) (* (+ 2.0 (* 5.0 _k)) {sin('(* 34.0 (`local.T`))')})) (- 146.0 (* 1.125 _sz)) _sz (* 1.125 _sz) {112/256} {4/64} {32/256} {36/64} {GLW('(+ 1.0 (* 6.0 (* _k (* _k _k))))')}))
    (else
      {CUTS()}
      (bind _o (- (`local.T`) 6.6))
      (for _i (range 36)
        (bind _ra (+ (* 0.1745 {fl('_i')}) (* 0.4 _o))) (bind _rr (+ 34.0 ({M}FMod` (+ (* 110.0 _o) (* 47.0 {fl('_i')})) 190.0)))
        {rect(f"(+ 190.0 (* _rr ({M}Cos` _ra)))",f"(+ 86.0 (* (* 0.7 _rr) {sin('_ra')}))",4,4,f"(select `int` {mod('_i',3)} :`0` {col('ffffff')} :`1` {col('ff8ab8')} :`2` {col('5cc8b8')} :!type \"LinearColor Structure\")")})
      ; the baby pops up, and the two halves of the shell fall away
      {FR('(`local.New`)',132,f"(- 24.0 (* (* 20.0 {mx(0.0,'(- 1.0 (* 0.45 _o))')}) ({M}Abs` {sin('(* 5.0 _o)')})))",120)}
      (if (< _o 1.6)
        {spr('T_PocketDaycare','(+ 144.0 (* 70.0 _o))','(+ (- 32.0 (* 150.0 _o)) (* 170.0 (* _o _o)))',96,54,112/256,4/64,32/256,18/64)}
        {spr('T_PocketDaycare','(- 144.0 (* 14.0 _o))','(+ 92.0 (* 60.0 (* _o _o)))',96,54,112/256,22/64,32/256,18/64)})))
  {rect(-400,-300,1200,900,f"({M}MakeColor` 1.0 1.0 1.0 {c01(f'(- 1.0 (* 2.6 ({M}Abs` (- (`local.T`) 6.6))))')})")}
  {box(30,152,324,56)}
  (if (< (`local.T`) 6.6)
    {txt(ss('"Your egg is warm. Something is moving inside..."',ss('"Tap... tap... CRACK!"','"Here it comes!"','(< (`local.T`) 4.8)'),'(< (`local.T`) 2.6)'),42,162,WH,50)}
    {txt(q('^E skip'),42,191,SOFT)}
    (else
      {txt(cat(name('(`local.New`)'),'" hatched from the egg!"'),42,162,GO,50)}
      (if (== {pa('GMix',0)} -10) {txt(q('Your team is full, so it waits in the meadow.'),42,176,CY)})
      {txt(q('^E continue'),42,191,SOFT)})))
(fn `DrawGrow`
  (locals (Sp :type Integer) (Old :type Integer) (New :type Integer) (Mix :type Integer) (T :type Float) (K :type Float))
  {ME}
  (if (> ({AR}Array_Length` {P('GOld')}) 0)
    (set `local.Old` {pa('GOld',0)}) (set `local.New` {pa('GNew',0)}) (set `local.Mix` {pa('GMix',0)}) (set `local.T` {P('GT')})
    {rect(-400,-300,1200,900,col('08060a',.93))}
    (set `local.K` {c01('(/ (`local.T`) 3.0)')})
    (for _i (range 40)
      (bind _an (+ (* 0.785 {fl('_i')}) (* 1.7 (`local.T`)))) (bind _rr (* (+ 24.0 (* 3.2 {fl('_i')})) {sf('1.0','(- 1.25 (`local.K`))','(>= (`local.T`) 3.0)')}))
      {rect(f"(+ 190.0 (* _rr ({M}Cos` _an)))",f"(+ 84.0 (* (* 0.7 _rr) {sin('_an')}))",4,4,ecol(pa('Elem','(`local.New`)'))) })
    (set `local.Sp` {si('(`local.New`)','(`local.Old`)',f"(or (>= (`local.T`) 3.0) (and (> (`local.T`) 1.2) (> {sin('(* (* 6.0 (`local.T`)) (`local.T`))')} 0.0)))")})
    ; A partner, or the hunter's own light, slides in and joins
    (if (and (< (`local.T`) 1.2) (and (!= (`local.Mix`) -1) (> (`local.Mix`) -9)))
      (bind _dx (* 86.0 (- 1.0 (/ (`local.T`) 1.2))))
      (if (>= (`local.Mix`) 0) {spr('T_PocketFront','(+ 152.0 _dx)',44,80,80,f"(/ {fl(mod('(`local.Mix`)',16))} 16.0)",f"(/ {fl(div('(`local.Mix`)',16))} 17.0)",1/16,1/17)}
        (else (`self.HunterBig` (+ 152.0 _dx) 44.0 0 1.0))))
    (bind _lit {sf(f"(+ 1.0 (* 14.0 {mx(0.0,'(- 1.0 (* 1.4 (- (`local.T`) 3.0)))')}))",'(+ 1.0 (* 14.0 (* (`local.K`) (`local.K`))))','(>= (`local.T`) 3.0)')})
    (if (and (<= (`local.Mix`) -9) (< (`local.T`) 3.0))
      {spr('T_PocketDaycare',f"(+ 156.0 (* (* 1.3 (`local.T`)) {sin('(* 22.0 (`local.T`))')}))",40,72,81,f"(/ (+ 48.0 (* 32.0 {fl(f'({M}Clamp` '+tr('(`local.T`)')+' 0 2)')})) 256.0)",4/64,32/256,36/64)}
      (else {spr('T_PocketFront',sf(132.0,'(- 152.0 (* 0.0 (`local.K`)))','(>= (`local.T`) 3.0)'),sf(24.0,44.0,'(>= (`local.T`) 3.0)'),sf(120.0,80.0,'(>= (`local.T`) 3.0)'),sf(120.0,80.0,'(>= (`local.T`) 3.0)'),f"(/ {fl(mod('(`local.Sp`)',16))} 16.0)",f"(/ {fl(div('(`local.Sp`)',16))} 17.0)",1/16,1/17,f"({M}MakeColor` _lit _lit _lit 1.0)")}))
    {box(30,152,324,56)}
    (if (< (`local.T`) 3.0) {txt(ss('"Your egg is moving! Something wants to come out..."',cat('"What is this? "',name('(`local.Old`)'),ss('" and "','" is growing!"','(>= (`local.Mix`) 0)'),ss(cat(name(f"({M}Max` 0 (`local.Mix`))"),'" are becoming one!"'),'""','(>= (`local.Mix`) 0)')),'(<= (`local.Mix`) -9)'),42,166,WH,50)}
      (else {txt(ss(cat(name('(`local.New`)'),'" hatched from the egg!"'),cat(name('(`local.Old`)'),'" became "',name('(`local.New`)'),'"!"'),'(<= (`local.Mix`) -9)'),42,162,GO,50)}
        (if (== (`local.Mix`) -10) {txt(q('Your team is full, so it waits in the meadow.'),42,176,CY)})
        (if (>= {pa('Spec','(`local.New`)')} 0) {txt(cat('"Special move: "',pa('MoveN',f"({M}Max` 0 {pa('Spec','(`local.New`)')})"),'"!"'),42,176,CY)})
        {txt(q('^E continue'),42,191,SOFT)}))))
(fn `DrawColors`
  {ME}
  {box(40,14,304,150)} {box(40,168,304,40)}
  {txt(q('UI COLORS'),54,24,CY)} {txt(sel(P('Paint_'),['Neon Block', 'Midnight', 'Cherry Gold', 'Harbor', 'Garden', 'Bubblegum'],'String'),200,24,SOFT)}
  (bind _pt {P('Part')})
  (for _i (range 5)
    (bind _y (+ 44.0 (* 18.0 {fl('_i')})))
    (if (== _i {P('Cursor')}) {rect(48,'(- _y 5.0)',288,17,SEL)})
    {txt(sel('_i',['Part','Red','Green','Blue','Ready-made'],'String'),66,'_y')}
    (if (and (>= _i 1) (<= _i 3))
      (bind _val {pa('Theme','(+ (* 3 _pt) (- _i 1))')})
      {rect(147,'(+ _y 1.0)',130,6,INK)} {rect(148,'(+ _y 2.0)',f"(* 128.0 (/ {fl('_val')} 255.0))",4,f"({M}SelectColor` {col('ff5a5a')} ({M}SelectColor` {col('5af07a')} {col('6a9aff')} (== _i 2)) (== _i 1))")}
      {txt(st('_val'),290,'_y',GO)}))
  {ptr(53,f"(+ 44.0 (* 18.0 {fl(P('Cursor'))}))")}
  {txt(cat('"< "',sel('_pt',['Panels','Highlight','Accent','Text'],'String'),'" >"'),148,44,GO)}
  {txt(cat('"< "',st(f"(+ 1 {P('Paint_')})"),'" of 6 >"'),148,116,GO)}
  (for _i (range 4)
    (bind _x (+ 56.0 (* 70.0 {fl('_i')})))
    (if (== _i _pt) {rect('(- _x 2.0)',136,66,20,WH)})
    {rect('_x',138,62,16,INK)} {rect('(+ _x 1.0)',139,60,14,f"({M}SelectColor` {PAN} ({M}SelectColor` {GO} ({M}SelectColor` {CY} {WH} (== _i 2)) (== _i 1)) (== _i 0))")})
  {txt(q('^V choose   ^H change   ^S bigger steps'),52,177)} {txt(q('^X save and go back'),52,191,SOFT)})
; Turn the saved numbers into the colours every panel uses
(fn `Tints`
  {ME}
  (if (>= ({AR}Array_Length` {P('Theme')}) 12)
    {s('CPan',f"({M}MakeColor` {TH(0)} {TH(1)} {TH(2)} 1.0)")} {s('CHi',f"({M}MakeColor` {TH(3)} {TH(4)} {TH(5)} 1.0)")} {s('CAcc',f"({M}MakeColor` {TH(6)} {TH(7)} {TH(8)} 1.0)")} {s('CText',f"({M}MakeColor` {TH(9)} {TH(10)} {TH(11)} 1.0)")}
    {s('CInk',LC(PAN,col('000000'),.55))} {s('CSoft',LC(WH,PAN,.30))} {s('CDim',LC(WH,PAN,.72))}
    {s('CRow',LC(PAN,GO,.05))} {s('CSel',LC(PAN,GO,.24))} {s('CAlt',LC(PAN,CY,.14))} {s('CEdge',LC(PAN,GO,.62))}))
(fn `DrawMeadow`
  (locals (Nm :type String) (Here :type Integer) (Sp :type Integer) (Lv :type Integer) (Hp :type Integer) (Got :type Boolean))
  {ME}
  {box(4,2,84,170)} {box(90,2,290,170)} {box(4,174,376,40)}
  {txt(cat('"TEAM "',st(plen())),13,8,CY)}
  {txt(cat('"MEADOW  "',st(rlen()),'" resting"'),100,8,CY)}
  {rtxt(cat('"< Page "',st(f"(+ 1 {P('Page')})"),'" of "',st(f"(+ 1 {div(rlen(),40)})"),'" >"'),374,8,SOFT)}
  (for _i (range 10)
    (bind _x (+ 9.0 (* 37.0 {fl(div('_i',5))}))) (bind _y (+ 19.0 (* 30.0 {fl(mod('_i',5))})))
    {rect('_x','_y',36,29,ROW)}
    (if (== _i (+ (* 5 {P('GC')}) {P('GR')})) {rect('_x','_y',36,29,SEL)})
    (if (and (== {P('PickSide')} 0) (== _i {P('Picked')})) {rect('_x','(+ _y 27.0)',36,2,GO)})
    (if (< _i {plen()}) {mini(pa('PSpecies','_i'),0,'(+ _x 2.0)','(- _y 2.0)')}))
  (bind _first (* 40 {P('Page')}))
  (for _j (range 40)
    (bind _rx (+ 97.0 (* 35.0 {fl(mod('_j',8))}))) (bind _ry (+ 19.0 (* 30.0 {fl(div('_j',8))})))
    {rect('_rx','_ry',34,29,ALT)}
    (if (== _j (+ (* 8 {P('GR')}) (- {P('GC')} 2)))
      (if (>= {P('GC')} 2) {rect('_rx','_ry',34,29,SEL)}))
    (if (and (== {P('PickSide')} 1) (== (+ _first _j) {P('Picked')})) {rect('_rx','(+ _ry 27.0)',34,2,GO)})
    (if (< (+ _first _j) {rlen()}) {mini(pa('SSpecies','(+ _first _j)'),0,'(+ _rx 1.0)','(- _ry 2.0)')}))
  ; Details of the creature under the cursor
  (if (< {P('GC')} 2)
    (set `local.Here` (+ (* 5 {P('GC')}) {P('GR')}))
    (if (< (`local.Here`) {plen()}) (set `local.Got` true) (set `local.Sp` {pa('PSpecies','(`local.Here`)')}) (set `local.Lv` {pa('PLevel','(`local.Here`)')}) (set `local.Hp` {pa('PHP','(`local.Here`)')}) (set `local.Nm` {nn('(`local.Here`)')}))
    (else
      (set `local.Here` (+ (+ _first (* 8 {P('GR')})) (- {P('GC')} 2)))
      (if (< (`local.Here`) {rlen()}) (set `local.Got` true) (set `local.Sp` {pa('SSpecies','(`local.Here`)')}) (set `local.Lv` {pa('SLevel','(`local.Here`)')}) (set `local.Hp` {pa('SHP','(`local.Here`)')}) (set `local.Nm` {nn('(`local.Here`)','S')}))))
  (if (!= {P('Msg')} "") {txt(P('Msg'),14,181,GO)} (elif (`local.Got`)
    (bind _hm {mhp('(`local.Sp`)','(`local.Lv`)')})
    (bind _hr (/ {fl('(`local.Hp`)')} {fl('_hm')}))
    {txt('(`local.Nm`)',14,181)} {txt(cat('"Lv "',st('(`local.Lv`)')),100,181,SOFT)}
    {txt(sel(pa('Elem','(`local.Sp`)'),EL,'String'),146,181,ecol(pa('Elem','(`local.Sp`)')))}
    {bar(206,183,90,'_hr')}
    {txt(cat(st('(`local.Hp`)'),'"/"',st('_hm')),306,181)}
    ) (else {txt(q('Free space'),14,181,SOFT)}))
  (bind _can (and (< {P('Picked')} 0) (and (> {ln_('Und')} 0) (== {ln_('Und')} {rlen()}))))
  (for _b (range 7)
    (bind _bx (+ 9.0 (* 52.3 {fl('_b')}))) (bind _on (== _b {P('MBtn')}))
    {rect('_bx',193,50,16,INK)} {rect('(+ _bx 1.0)',194,48,14,f"({M}SelectColor` {GO} {ROW} _on)")} {rect('(+ _bx 1.0)',194,48,1,f"({M}SelectColor` {WH} {EDGE} _on)")}
    (`self.Text` {ss(sel('_b',['^E Put','Info',' Sure?','^R Sort','Undo','Page >','^X Back'],'String'),sel('_b',['^E Pick','Info','Release','^R Sort','Undo','Page >','^X Back'],'String'),f"(or (and (== _b 0) (>= {P('Picked')} 0)) (and (== _b 2) (== {P('Arm')} 7)))")} (+ _bx {sel('_b',['5.0','13.0','4.0','5.0','13.0','7.0','5.0'],'Float')}) 197.0 ({M}SelectColor` {INK} ({M}SelectColor` {WH} {SOFT} (or (!= _b 4) _can)) _on) 99 999)))
(fn `DrawGear`
  {ME}
  {box(4,4,376,208)} {txt(q('GEAR AND MAGIC'),16,12,CY)} {txt(cat('"Deth $ "',st(P('Coins'))),296,12,GO)}
  (bind _pg (* 12 {div(P('Cursor'),12)}))
  {txt(cat('"Page "',st(f"(+ 1 {div(P('Cursor'),12)})"),'" / 5"'),200,12,SOFT)}
  (for _i (range 12)
    (bind _n (+ _pg _i)) (if (< _n 58)
    (bind _x (+ 10.0 (* 122.0 {fl(div('_i',6))}))) (bind _y (+ 26.0 (* 23.0 {fl(mod('_i',6))})))
    (bind _own (> {pa('OwnW','_n')} 0))
    {rect('_x','_y',120,21,ROW)} (if (== _n {P('Cursor')}) {rect('_x','_y',120,21,SEL)}) (if (== _n {P('Weapon')}) {rect('_x','_y',3,21,GO)})
    {txt(ss(pa('WName','_n'),'"- - -"','_own'),'(+ _x 9.0)','(+ _y 7.0)',f"({M}SelectColor` {WH} {SOFT} _own)")}))
  {box(256,24,118,142)} (bind _c {P('Cursor')})
  (if (> {pa('OwnW','_c')} 0)
    {arm('_c',264,28,96)}
    {txt(cat('"Power "',st(pa('WPow','_c')),'"  Hits "',st(pa('WAcc','_c')),'"%"'),262,96)}
    {txt(sel(pa('WEl','_c'),EL+['No element'],'String'),262,107,CY)} {txt(cat('"Catch +"',st(f"(* 2 {pa('WPow','_c')})"),'"%"'),262,118,CY)})
  {txt(cat('"Magic "',st(P('HMP')),'" / "',st(P('MMax'))),262,131,GO)}
  {txt(cat('"Health "',st(HMAX())),262,142,GO)}
  {txt(q('Rest to refill'),262,153,SOFT)}
  (for _j (range 6)
    (bind _k (> {pa('Spells','_j')} 0))
    {txt(ss(cat(pa('SpName','_j'),'" "',st(pa('SpCost','_j'))),'"- - -"','_k'),f"(+ 14.0 (* 122.0 {fl(div('_j',2))}))",f"(+ 170.0 (* 12.0 {fl(mod('_j',2))}))",f"({M}SelectColor` {CY} {SOFT} _k)")})
  {txt(ss(q('^E equip   ^X back.  Spells show their magic cost.'),P('Msg'),f'(== {P("Msg")} "")'),14,197,GO)})
(fn `DrawHolo`
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.55))}
  {box(4,4,130,160)} {txt(q('HOLO CAST'),16,12,CY)} {gear(13,98,4)}
  (bind _calls (== {P('Sub')} 10))
  (if _calls
    (for _i (range 9)
      (bind _k (or (< _i 6) (> {pa('Trophies',f'({M}Clamp` (- _i 6) 0 2)')} 0)))
      (`self.Text` {ss(sel('_i',['Marrow','Dot','Tempo','Wharf','Miss Opal','Ms. Keys','Kojo','Amara','Bram'],'String'),'"? ? ?"','_k')} 30.0 (+ 27.0 (* 11.2 {fl('_i')})) ({M}SelectColor` {GO} {WH} (== _i {P('Cursor')})) 99 999))
    (else (for _i (range 14)
      (`self.Text` {sel('_i',['Team','Gear','Items','Magic','Meadow swap','Rides','Style','Story','Field notes','World map','Calls','Trophies','Combo grow','Holo grow'],'String')} 30.0 (+ 24.0 (* 9.8 {fl('_i')})) ({M}SelectColor` {GO} {WH} (== _i {P('Cursor')})) 99 999))))
  {ptr(15,f"(+ {sf('27.0','24.0','_calls')} (* {sf('11.2','9.8','_calls')} {fl(P('Cursor'))}))")}
  ; A flickering figure of light rises from the wristband
  (if (>= {P('Call')} 0)
    (bind _g {mn(1.0,'(* 2.5 '+P('FxT')+')')})
    (bind _who {sel(P('Call'),[1,4,5,6,7,8,12,13,14,0])})
    (if (== {P('Call')} 9)
      {rect(166,8,184,128,col('050a18',.86))}
      ; Trophies turn in the light; the ones still to win are faint outlines
      (for _i (range 15)
        (bind _got (> {pa('Trophies','_i')} 0))
        (bind _tx (+ 176.0 (* 34.0 {fl(mod('_i',5))}))) (bind _ty (+ 20.0 (* 38.0 {fl(div('_i',5))})))
        (bind _sp {sf(f"(+ 0.15 (* 0.85 ({M}Abs` ({M}Cos` (+ (* 1.6 {P('Clock')}) (* 0.5 {fl('_i')}))))))",1.0,'_got')})
        (`self.Sprite` "{R}Sprites/T_PocketTrophies15.T_PocketTrophies15" (+ _tx (* 14.0 (- 1.0 (* _g _sp)))) _ty (* (* 28.0 _g) _sp) 28.0 (/ {fl('_i')} 15.0) 0.0 {1/15} 1.0 ({M}SelectColor` ({M}MakeColor` 0.9 1.7 1.9 (+ 0.85 (* 0.1 {sin('(* 19.0 '+P('Clock')+')')}))) ({M}MakeColor` 0.05 0.16 0.22 0.55) _got))))
    (for _r (range 6) {rect(f"(- 258.0 (* _g (+ 30.0 (* 5.0 {fl('_r')}))))",f"(- 150.0 (* 2.0 {fl('_r')}))",f"(* (* 2.0 _g) (+ 30.0 (* 5.0 {fl('_r')})))",2,col('7ae8ff',.25))})
    (if (< {P('Call')} 9) (`self.Sprite` "{R}Sprites/T_PocketFolk.T_PocketFolk" 178.0 (- 146.0 (* 140.0 _g)) 160.0 (* 160.0 _g) (/ {fl(mod('_who',6))} 6.0) (/ {fl(div('_who',6))} 8.0) 0.1666667 0.125 ({M}MakeColor` 0.7 1.9 2.2 (+ 0.86 (* 0.1 {sin('(* 19.0 '+P('Clock')+')')})))))
    (for _l (range 40) {rect(190,f"(+ 6.0 (* 4.0 {fl('_l')}))",136,1,col('0c1030',.35))})
    {rect(190,f"(+ 6.0 (* 150.0 ({M}Fraction` (* 0.4 {P('Clock')}))))",136,2,col('c8ffff',.35))}
    (else 
      ; An app floats over the wristband before you open it
      (if (and (not _calls) (< {P('Cursor')} 10))
        (bind _bob (* 3.0 {sin('(* 2.2 '+P('Clock')+')')}))
        {rect(184,'(+ 30.0 _bob)',148,92,col('0a1838',.9))} {rect(184,'(+ 30.0 _bob)',148,1,CY)} {rect(184,'(+ 121.0 _bob)',148,1,CY)}
        (for _r (range 6) {rect(f"(- 258.0 (+ 30.0 (* 5.0 {fl('_r')})))",f"(- 150.0 (* 2.0 {fl('_r')}))",f"(* 2.0 (+ 30.0 (* 5.0 {fl('_r')})))",2,col('7ae8ff',.2))})
        {txt(sel(P('Cursor'),['TEAM','GEAR','ITEMS','MAGIC','MEADOW SWAP','RIDES','STYLE','STORY','FIELD NOTES','WORLD MAP'],'String'),196,'(+ 40.0 _bob)',CY)}
        {txt(sel(P('Cursor'),HAPP,'String'),196,'(+ 58.0 _bob)',WH,22)}
        (else {txt(q('Pick one and press ^E to cast'),158,84,SOFT)}))))
  {box(4,166,376,46)} {txt(ss(q('Your wristband hums, ready to cast.   ^X back'),P('Msg'),f'(== {P("Msg")} "")'),16,175,WH,57)})
(fn `DrawNest`
  {ME}
  {box(4,4,188,152)} {box(196,4,184,152)} {box(4,158,376,54)}
  {txt(q('COZY NEST DAYCARE'),16,12,CY)} {txt(q('YOUR TEAM'),208,12,CY)}
  (bind _c {P('Cursor')}) (bind _nn {ln_('NSpecies')})
  {rect(10,f"(+ 25.0 (* 42.0 {fl(f'({M}Min` _c 2)')}))",176,41,f"({M}SelectColor` {SEL} {col('000000',0.0)} (< _c 3))")}
  (for _i (range 2)
    (bind _y (+ 26.0 (* 42.0 {fl('_i')})))
    {spr('T_PocketDaycare',14,'(+ _y 13.0)',52,24,156/256,12/64,52/256,24/64)}
    (if (< _i _nn)
      {mini(pa('NSpecies','_i'),0,24,'(- _y 1.0)',32,fr=MARCH(2))}
      {txt(nn('_i','N'),74,'(+ _y 8.0)',ecol(pa('Elem',pa('NSpecies','_i'))))} {txt(cat('"Level "',st(pa('NLevel','_i'))),74,'(+ _y 21.0)')}
      (else {txt(q('Empty nest'),74,'(+ _y 14.0)',SOFT)})))
  (if (> {P('EggS')} 0) {spr('T_PocketDaycare',28,109,34,38,'(/ (+ 48.0 (* 32.0 0.0)) 256.0)',4/64,32/256,36/64)} {txt(q('An egg!'),74,118,GO)} {txt(q('^E take it'),74,131)}
    (elif (> {P('EggC')} 0) {spr('T_PocketDaycare',28,109,34,38,'(/ (+ 48.0 (* 32.0 0.0)) 256.0)',4/64,32/256,36/64)} {txt(q('In your bag'),74,118,CY)} {txt(cat('"Steps left: "',st(P('EggH'))),74,131)})
    (else {txt(q('No egg yet'),74,124,SOFT)}))
  (for _i (range {ln_('PSpecies')})
    (bind _y (+ 29.0 (* 12.4 {fl('_i')})))
    (if (== (- _c 3) _i) {rect(200,'(- _y 3.0)',176,13,SEL)})
    {txt(nn('_i'),210,'_y',f"({M}SelectColor` {GO} {WH} (== (- _c 3) _i))")} {rtxt(cat('"Lv "',st(pa('PLevel','_i'))),370,'_y',SOFT)})
  {txt(ss(ss('"Leave two friends here. The same family, or anyone with a Mimeo, can leave you an egg."',ss('"There is an egg in the nest! Pick it on the left."',ss(cat('"They get along! Steps until a "',name(f"({M}Max` 0 (- {P('EggP')} 1))"),'" egg: "',st(f"(- {EGGN(P('EggP'))} {P('EggW')})")),'"They play nicely, but no egg will come. Try the same family, or pair one with a Mimeo."',f"(> {P('EggP')} 0)"),f"(> {P('EggS')} 0)"),'(< _nn 2)'),P('Msg'),f'(== {P("Msg")} "")'),16,167,WH,58)}
  {txt(q('^E choose   ^X leave'),16,196,SOFT)})
(fn `DrawShop`
  {ME}
  {box(4,4,214,150)} {box(222,4,158,150)} {box(4,158,376,54)}
  {txt(sel(P('Shop'),['DOCK MARKET: BLADES, BOWS','VOLT BOLT: GUNS','KEY REALTY: HOMES','DETH MOTORS: RIDES',"DOT'S BODEGA",'MOONLIT REMEDIES','ITEM SHOP'],'String'),16,12,CY)} {txt(cat('"Deth $ "',st(P('Coins'))),234,12,GO)}
  (bind _pos {P('Cursor')}) (bind _cur {pa('ShOrd','_pos')}) (bind _c (+ _cur {sel(P('Shop'),[si(si(25,19,'(>= _cur 23)'),1,'(>= _cur 5)'),si(si(si(31,26,'(>= _cur 22)'),8,'(>= _cur 16)'),6,'(>= _cur 4)'),0,0,0,0,0])}))
  (bind _top {si(f'({M}Clamp` (- _pos 2) 0 '+si(23,22,f"(== {P('Shop')} 0)")+')',si(f'({M}Clamp` (- _pos 2) 0 '+si(8,si(3,si(11,1,f"(== {P('Shop')} 5)"),f"(== {P('Shop')} 4)"),f"(== {P('Shop')} 2)")+')',0,f"(or (== {P('Shop')} 2) (>= {P('Shop')} 4))"),f"(< {P('Shop')} 2)")})
  (for _i (range 5)
    (bind _pr (+ _top _i)) (bind _row {pa('ShOrd','_pr')}) (bind _n (+ _row {sel(P('Shop'),[si(si(25,19,'(>= _row 23)'),1,'(>= _row 5)'),si(si(si(31,26,'(>= _row 22)'),8,'(>= _row 16)'),6,'(>= _row 4)'),0,0,0,0,0])})) (bind _y (+ 30.0 (* 24.0 {fl('_i')})))
    (if (== _pr _pos) {rect(10,'(- _y 6.0)',202,20,SEL)})
    (if (== {P('Shop')} 4) {txt(sel('_n',['House plate','Chopped cheese','Beast treats','Ginger brew','Cat snack']+ITEMS,'String'),18,'_y')} {rtxt(ss('"Free"',st(meal('_n',pa('PLevel',0))),'(== _n 0)'),206,'_y',GO)}
      (elif (< {P('Shop')} 2)
      {txt(pa('WName','_n'),18,'_y')} {rtxt(ss('"Owned"',st(pa('WPrice','_n')),f"(> {pa('OwnW','_n')} 0)"),206,'_y',GO)})
      (elif (== {P('Shop')} 5) (bind _mgo (or (or (and (== _n 0) (> {P('Charm')} 0)) (and (> _n 5) (> {pa('Relic',f'({M}Max` 0 (- _n 6))')} 0))) (and (and (> _n 0) (< _n 5)) (> {pa('Spells',sel(f'({M}Min` _n 5)',MSP))} 0))))
        {txt(sel('_n',MAGIC,'String'),18,'_y')} {rtxt(ss('"Yours"',st(sel('_n',MCP)),'_mgo'),206,'_y',GO)})
      (elif (== {P('Shop')} 6) {txt(sel('_n',ISH,'String'),18,'_y')} {rtxt(st(sel('_n',ISP)),206,'_y',GO)})
      (elif (== {P('Shop')} 3) {txt(pa('RideN','_n'),18,'_y')} {rtxt(ss('"Yours"',st(pa('RideP','_n')),f"(> {pa('Rides','_n')} 0)"),206,'_y',GO)})
      (else {txt(pa('HName','_n'),18,'_y')} {rtxt(ss('"Yours"',st(pa('HPrice','_n')),f"(> {pa('Homes','_n')} 0)"),206,'_y',GO)})))
  (if (< {P('Shop')} 2) {rtxt(cat(st('(+ 1 _pos)'),ss('"/28"','"/27"',f"(== {P('Shop')} 0)")),208,12,SOFT)})
  (if (== {P('Shop')} 4)
    (if (== _cur 4) {spr('T_PocketPenny',265,28,72,72,f"(* {1/3} {fl(si(1,0,'(> '+sin('(* 5.0 '+P('Clock')+')')+' 0.0)'))})",0,1/3,1)}
      (else {mini(pa('PSpecies',0),0,265,24,72,fr=MARCH(3))}))
    {txt(sel('_cur',['Heals your whole team and your magic.','Your lead monster grows one level.','Next 5 sparks catch better.','No wild monsters for 150 steps.','For Penny. She earned it.','In battle: half health.','In battle: full health.','In battle: wakes a friend.'],'String'),234,106,CY,22)}
    {txt(ss(cat('"You have "',st(pa('Bag',f'({M}Max` 0 (- _cur 5))'))),cat('"Treats "',st(P('Treats')),'"  Calm "',st(P('Calm'))),'(> _cur 4)'),234,138,SOFT)}
  (elif (< {P('Shop')} 2)
    {arm('_c',229,30,144)}
    {txt(cat('"Power "',st(pa('WPow','_c')),'"   Hits "',st(pa('WAcc','_c')),'"%"'),234,126)} {txt(cat(sel(pa('WEl','_c'),EL+['No element'],'String'),'"  "',cat('"Catch +"',st(f"(* 2 {pa('WPow','_c')})"),'"%"')),234,138,CY)})
    (elif (== {P('Shop')} 5)
      (if (> _c 5) {spr('T_PocketRelics',269,28,64,64,f"(/ {fl(mod(f'({M}Max` 0 (- _c 6))',5))} 5.0)",f"(/ {fl(div(f'({M}Max` 0 (- _c 6))',5))} 2.0)",.2,.5)} (else {spr('T_PocketMagic',269,28,64,64,f"(/ (+ 48.0 (* 32.0 {fl('_c')})) 256.0)",0,32/256,.5)}))
      {txt(sel('_c',['Adds Combine to Spark in every battle','Stone magic','Shard magic','Thorn magic','Moon magic','Fills up your magic right away','10 more magic, for good','Your spells hit harder','You get hurt less in battle','Catch wild beasts more often','More Deth Dollars from every win','Beasts learn faster','Wild beasts jump out half as often','A win heals your team a little','Walk and run faster','Each win gives back more magic'],'String'),234,100,CY,22)}
      {txt(ss(cat('"Power "',st(pa('SpPow',sel('_c',MSP))),'"  MP "',st(pa('SpCost',sel('_c',MSP)))),cat('"MP "',st(P('HMP')),'"/"',st(P('MMax'))),'(and (> _c 0) (< _c 5))') if 0 else ss(q('Works by itself'),ss(cat('"Power "',st(pa('SpPow',sel('_c',MSP))),'"  MP "',st(pa('SpCost',sel('_c',MSP)))),cat('"MP "',st(P('HMP')),'"/"',st(P('MMax'))),'(and (> _c 0) (< _c 5))'),'(> _c 5)'),234,138,SOFT)}
      {rtxt(cat(st('(+ 1 _pos)'),'"/16"'),208,12,SOFT)})
    (elif (== {P('Shop')} 6) {mini(pa('PSpecies',0),0,265,24,72,fr=MARCH(3))}
      {txt(sel('_cur',['In battle: half health.','In battle: full health.','In battle: wakes a friend.','Next 5 sparks catch better.','No wild monsters for 150 steps.','Fills up your magic right away.'],'String'),234,106,CY,22)}
      {txt(sel('_cur',[cat('"You have "',st(pa('Bag',k))) for k in range(3)]+[cat('"You have "',st(P('Treats'))),cat('"Steps left "',st(P('Calm'))),cat('"MP "',st(P('HMP')),'"/"',st(P('MMax')))],'Str'),234,138,SOFT)})
    (elif (== {P('Shop')} 3) {vehicle('_c',1,253,26,96)} {txt(sel('_c',['Twice walking speed','Faster than a bike','No wild battles','Sail on water','Fly anywhere free'],'String'),234,132,CY)})
    (else
      (`self.Sprite` (select `bool` (< _c 3) :`true` "{R}Sprites/T_PocketInside.T_PocketInside" :`false` "{R}Sprites/T_PocketRooms6.T_PocketRooms6" :!type "Texture2D Object Reference") 237.0 30.0 128.0 96.0 (* 0.25 {fl(mod('_c',4))}) (* 0.25 {fl(div('_c',4))}) 0.25 0.25 {W_})
      {rtxt(cat(st('(+ 1 _pos)'),'"/13"'),208,12,SOFT)}
      {txt(q('Bed, trophy shelf'),234,132,CY)}))
  {txt(P('Msg'),16,167,WH,57)} {txt(ss('"^E buy   ^X leave"','"^E buy or equip   ^X leave"',f"(>= {P('Shop')} 4)"),16,195,SOFT)} {rtxt(cat('"^R Sort: "',sel(P('ShSort'),['shelf order','lowest price','highest price','name'],'String')),368,195,CY)})
(fn `DrawVoyage`
  {ME}
  (bind _bt (== {P('VoK')} 1))
  (bind _lx ({M}FClamp` (- {P('VoX')} (* 0.5 {v('VW')})) 0.0 {mx(0.0,f"(- 1536.0 {v('VW')})")})) (bind _ly ({M}FClamp` (- {P('VoY')} (* 0.5 {v('VH')})) 0.0 {mx(0.0,f"(- 864.0 {v('VH')})")}))
  {s('Ox',f"(* -1.0 ({M}Conv_IntToDouble` ({M}FFloor` (* {v('S')} _lx))))")} {s('Oy',f"(* -1.0 ({M}Conv_IntToDouble` ({M}FFloor` (* {v('S')} _ly))))")}
  {spr('T_PocketChart',0,0,1536,864,0,0,1,1)}
  ; glints drift over the open water
  (for _i (range 26)
    (bind _gx (+ _lx ({M}FMod` (+ (* 97.0 {fl('_i')}) (* 5.0 {P('Clock')})) {v('VW')}))) (bind _gy (+ _ly ({M}FMod` (* 61.0 {fl('_i')}) {v('VH')})))
    (bind _gc ({M}Clamp` (+ (* 96 {div(tr('_gy'),16)}) {div(tr('_gx'),16)}) 0 5183))
    (if (== {pa('LandT','_gc')} 0) {rect('_gx','_gy',f"(+ 4.0 (* 3.0 {sin('(+ '+P('Clock')+' '+fl('_i')+')')}))",1,col('e8fbff',.55))}))
  ; flags on the harbors, or over the towns when you fly
  (for _i (range 13)
    (bind _fx {sf(fl(pa('PortX','_i')),f"(* 4.0 {fl(pa('MapX','_i'))})",'_bt')}) (bind _fy {sf(fl(pa('PortY','_i')),f"(* 4.0 {fl(pa('MapY','_i'))})",'_bt')})
    (bind _op (or (< _i 4) (> {pa('Trophies',f'({M}Clamp` (- _i 4) 0 9)')} 0)))
    (if (>= _fx 0.0)
      {rect('(- _fx 1.0)','(- _fy 26.0)',3,26,INK)} {rect('_fx','(- _fy 25.0)',1,24,col('fff4dc'))}
      {rect('(+ _fx 2.0)','(- _fy 26.0)',16,11,INK)} {rect('(+ _fx 2.0)','(- _fy 25.0)',f"(+ 13.0 {sin('(* 5.0 '+P('Clock')+')')})",9,f"({M}SelectColor` {col('ff5cb8')} {col('7a7488')} _op)")}
      (bind _tw (* 6.0 {fl(f"({ST}Len` {pa('MapN','_i')})")}))
      {rect('(- _fx (+ 3.0 (* 0.5 _tw)))','(+ _fy 4.0)','(+ _tw 5.0)',11,col('08060a',.72))} {txt(pa('MapN','_i'),'(- _fx (* 0.5 _tw))','(+ _fy 6.0)',f"({M}SelectColor` {WH} {SOFT} _op)")}))
  (bind _sp (+ ({M}Abs` {P('VoU')}) ({M}Abs` {P('VoV')})))
  (if _bt
    (for _w (range 7)
      (bind _wk (+ {fl('_w')} ({M}Fraction` (* 3.0 {P('Clock')}))))
      (if (> _sp 12.0) {rect(f"(- (- {P('VoX')} (* (* 0.07 _wk) {P('VoU')})) (+ 4.0 _wk))",f"(- (+ {P('VoY')} 9.0) (* (* 0.07 _wk) {P('VoV')}))",'(+ 8.0 (* 2.0 _wk))',2,f"({M}MakeColor` 0.9 1.0 1.0 (* 0.09 (- 7.0 _wk)))")}))
    (else {spr('T_PocketTiles',f"(- {P('VoX')} 14.0)",f"(+ {P('VoY')} 30.0)",36,12,112/256,0,24/256,.25)}))
  (bind _bob {sin('(* '+sf(3.0,2.0,'_bt')+' '+P('Clock')+')')})
  (if _bt (`self.Mounted` (- {P('VoX')} 8.0) (+ {P('VoY')} 2.0) 4 {P('VoD')} _bob)
    (else {vehicle(4,P('VoD'),f"(- {P('VoX')} 24.0)",f"(- (- {P('VoY')} 34.0) _bob)")}))
  (`self.Dusk` (- _lx 2.0) (- _ly 2.0) (+ {v('VW')} 4.0) (+ {v('VH')} 4.0))
  {s('Ox',f"({M}Conv_IntToDouble` ({M}FFloor` (* 0.5 (- (* {v('VW')} {v('S')}) (* 384.0 {v('S')})))))")} {s('Oy',f"({M}Conv_IntToDouble` ({M}FFloor` (* 0.5 (- (* {v('VH')} {v('S')}) (* 216.0 {v('S')})))))")}
  ; where you are in the world
  {rect(279,5,100,58,INK)} {spr('T_PocketWorld',281,7,96,54,0,0,1,1)} {rect(f"(+ 279.0 (* 0.0625 {P('VoX')}))",f"(+ 5.0 (* 0.0625 {P('VoY')}))",4,4,f"({M}SelectColor` {WH} {GO} (> {sin('(* 8.0 '+P('Clock')+')')} 0.0))")}
  {box(6,4,120,20)} {txt(ss('"OPEN SEA"','"OPEN SKY"','_bt'),16,10,CY)}
  {box(6,178,372,34)}
  {txt(ss(ss(cat(ss('"^E dock at "','"^E land at "','_bt'),pa('MapN',f"({M}Max` 0 {P('VoN')})")),ss('"Steer to a harbor flag"','"Steer over any town"','_bt'),f"(>= {P('VoN')} 0)"),P('Msg'),f'(or (== {P("Msg")} "") (> {P("VoT")} 3.0))'),16,185,GO,58)}
  {txt(q('^M steer   ^S faster   ^X turn back'),16,198,SOFT)})
(fn `DrawMap`
  {ME}
  {rect(-400,-300,1200,900,col('4298c4'))}
  {spr('T_PocketWorld',0,0,384,216,0,0,1,1)}
  (for _i (range 10) (for _j (range 9)
    (bind _a2 {si(0,'(+ _i 2)','(== _i 0)')}) (bind _u (* 0.111 {fl('_j')}))
    {rect(f"({M}Lerp` {fl(pa('MapX','_a2'))} {fl(pa('MapX','(+ _i 3)'))} _u)",f"({M}Lerp` {fl(pa('MapY','_a2'))} {fl(pa('MapY','(+ _i 3)'))} _u)",2,2,f"({M}SelectColor` {col('fff0c0')} {col('5a4632')} (or (== _i 0) (> {pa('Trophies',f'({M}Max` 0 (- _i 1))')} 0)))")}))
  (for _i (range 13)
    (bind _mx {fl(pa('MapX','_i'))}) (bind _my {fl(pa('MapY','_i'))})
    (if (== _i {P('Cursor')}) {rect('(- _mx 6.0)','(- _my 6.0)',12,12,f"({M}SelectColor` {W_} {GO} (> {sin('(* 8.0 '+P('Clock')+')')} 0.0))")})
    {rect('(- _mx 5.0)','(- _my 5.0)',10,10,INK)}
    {rect('(- _mx 3.0)','(- _my 3.0)',6,6,f"({M}SelectColor` {GO} {col('ff6a5a')} (> {pa('Trophies',f'({M}Clamp` (- _i 3) 0 9)')} (+ 0 {si(9,0,'(< _i 3)')})))")}
    {rect('(+ _mx 5.0)','(- _my 11.0)',11,9,INK)} {rect('(+ _mx 6.0)','(- _my 7.0)',9,4,col('e8c890'))} {rect('(+ _mx 9.0)','(- _my 6.0)',3,3,col('2c7868'))}
    (for _h (range 3) {rect('(+ (+ _mx 6.0) (* 3.0 '+fl('_h')+'))','(- _my 10.0)',3,3,f"({M}SelectColor` {col('fff4e0')} {col('38a088')} (== _h 1))")}))
  (bind _c {P('Cursor')}) (bind _a {P('MapFrom')})
  (bind _k {sf(f"({M}FClamp` (/ {FT} 1.7) 0.0 1.0)",0.0,P('Fly'))})
  (bind _x0 {fl(pa('MapX','_a'))}) (bind _y0 {fl(pa('MapY','_a'))}) (bind _x1 {fl(pa('MapX','_c'))}) (bind _y1 {fl(pa('MapY','_c'))})
  {vehicle(sel(pa('MapK','_c'),[2,3,4]),si(2,1,'(>= _x1 _x0)'),'(- (+ _x0 (* _k (- _x1 _x0))) 24.0)','(- (- (+ _y0 (* _k (- _y1 _y0))) 40.0) (* 24.0 '+sin('(* 3.14 _k)')+'))')}
  {box(6,4,150,20)} {txt(q('WORLD MAP'),16,10,CY)} {txt(cat('"Deth $ "',st(P('Coins'))),82,10,GO)}
  {box(226,4,152,20)} {txt(q('^R steer it yourself'),236,10,CY)}
  {box(6,182,372,30)}
  {txt(pa('MapN','_c'),16,188,GO)}
  {txt(ss(cat(sel(pa('MapK','_c'),['By road','By sea','By air'],'String'),'": "',ss('"free"',cat(st(P('Fare')),'" Deth Dollars"'),f"(== {P('Fare')} 0)")),P('Msg'),f'(== {P("Msg")} "")'),110,188)}
  {txt(q('^H choose   ^E travel   ^X back'),16,199,SOFT)}
  {rtxt(sel('_c',MAPSHOP,'String'),368,199,col('8ce0c8'))})
(fn `DrawPuzzle`
  (locals (Gap :type Integer))
  {ME}
  {rect(-400,-300,1200,900,col('140c24',.82))}
  {rect(10,8,200,200,INK)} {rect(12,10,196,196,col('c8a860'))} {rect(14,12,192,192,col('241c30'))}
  (bind _n {P('PN')}) (bind _sz (/ 192.0 {fl('_n')})) (bind _id {P('PZId')})
  (set `local.Gap` 0) (for _z (range ({AR}Array_Length` {P('PZ')})) (if (== {pa('PZ','_z')} (- (* _n _n) 1)) (set `local.Gap` _z)))
  (bind _pu (+ 0.76 (* 0.24 {sin('(* 4.5 '+P('Clock')+')')})))
  (for _i (range ({AR}Array_Length` {P('PZ')}))
    (bind _t {pa('PZ','_i')})
    (if (or {P('PDone')} (!= _t (- (* _n _n) 1)))
      (bind _x (+ 14.0 (* _sz {fl(mod('_i','_n'))}))) (bind _y (+ 12.0 (* _sz {fl(div('_i','_n'))})))
      {spr('T_PocketMurals','_x','_y','_sz','_sz',f"(* 0.2 (+ {fl(mod('_id',5))} (/ {fl(mod('_t','_n'))} {fl('_n')})))",f"(* 0.25 (+ {fl(div('_id',5))} (/ {fl(div('_t','_n'))} {fl('_n')})))",'(/ 0.2 '+fl('_n')+')','(/ 0.25 '+fl('_n')+')')}
      (if (not {P('PDone')})
        {rect('_x','(- (+ _y _sz) 1.0)','_sz',1,INK)} {rect('(- (+ _x _sz) 1.0)','_y',1,'_sz',INK)}
        (if (== _t _i) {rect('(- (+ _x _sz) 10.0)','(+ _y 3.0)',7,7,INK)} {rect('(- (+ _x _sz) 9.0)','(+ _y 4.0)',5,5,col('3ae868'))})
        (if {P('Hint')} {rect('(+ _x 2.0)','(+ _y 2.0)',15,11,INK)} {txt(st('(+ _t 1)'),'(+ _x 4.0)','(+ _y 4.0)',GO)}))))
  (bind _dc (- {mod('(`local.Gap`)','_n')} {mod(P('PSel'),'_n')})) (bind _dr (- {div('(`local.Gap`)','_n')} {div(P('PSel'),'_n')})) (bind _can (== (+ (* _dc _dc) (* _dr _dr)) 1))
  (if (not {P('PDone')})
    (bind _gx (+ 14.0 (* _sz {fl(mod(P('PSel'),'_n'))}))) (bind _gy (+ 12.0 (* _sz {fl(div(P('PSel'),'_n'))}))) (bind _gc ({M}SelectColor` ({M}MakeColor` 0.1 0.75 1.0 _pu) ({M}MakeColor` 1.0 0.16 0.2 _pu) _can))
    {rect('_gx','_gy','_sz',3,'_gc')} {rect('_gx','(- (+ _gy _sz) 3.0)','_sz',3,'_gc')} {rect('_gx','(+ _gy 3.0)',3,'(- _sz 6.0)','_gc')} {rect('(- (+ _gx _sz) 3.0)','(+ _gy 3.0)',3,'(- _sz 6.0)','_gc')})
  (if {P('PDone')} {rect(14,12,192,192,f"({M}MakeColor` 1.0 0.95 0.7 {mx(0.0,'(- 0.8 '+FT+')')})")})
  {box(220,8,156,200)}
  {txt(q('ANCIENT STONES'),232,18,CY)} {txt(cat('"Ruin "',st('(+ _id 1)'),'" of 20"'),232,32,GO)}
  {txt(q('Slide the stones to rebuild the picture. Something is asleep behind it.'),232,52,WH,22)}
  {txt(cat('"Moves "',st(P('Moves'))),232,112,GO)}
  {txt(q('^M: pick a stone'),232,136,SOFT)} {txt(q('^X move it'),232,148,GO)} {txt(q('^E numbers  ^T leave'),232,160,SOFT)}
  (if {P('PDone')} {txt(q('It is awake!'),232,186,GO)} (else {rect(232,175,7,7,'({M}MakeColor` 0.1 0.75 1.0 _pu)'.format(M=M))} {txt(q('blue: it can move'),243,175,WH)} {rect(232,186,7,7,'({M}MakeColor` 1.0 0.16 0.2 _pu)'.format(M=M))} {txt(q('red: not by the gap'),243,186,WH)} {rect(232,197,7,7,col('3ae868'))} {txt(q('green: in place'),243,197,WH)})))

(fn `DrawFade`
  {ME}
  (bind _k {P('FadeT')})
  {rect(-400,-300,1200,900,f"({M}MakeColor` 1.0 1.0 1.0 {mx(0.0,'(* 0.6 '+sin('(* 26.0 _k)')+')')})")}
  (bind _h (* 420.0 {mx(0.0,'(- _k 0.5)')}))
  {rect(-400,-300,1200,'(+ 200.0 _h)',INK)} {rect(-400,'(- 316.0 _h)',1200,400,INK)})
(fn `DrawEnd`
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.6))}
  {box(42,20,300,176)}
  {s('TextSize',2.0)} {txt(q('SUMMIT REACHED!'),102,34,GO)} {s('TextSize',1.0)}
  (for _i (range 5) {mini('_i',0,f"(+ 82.0 (* 47.0 {fl('_i')}))",'62.0',fr=MARCH(4))})
  {txt(q('Monolo, guardian of the valley, walks with you now. Can you fill in all 257 field notes?'),62,112,WH,44)}
  {txt(q('Thank you for playing!'),126,152,CY)}
  {txt(q('Press ^E to keep exploring'),117,174,SOFT)})
; An arrow in flight; Way is 1 to the right, -1 to the left
(fn `Arrow`
  (params (X :type Float) (Y :type Float) (Way :type Float))
  {ME}
  (`self.Rect` (- X 10.0) (- Y 1.0) 20.0 3.0 {INK}) (`self.Rect` (- X 10.0) Y 20.0 1.0 {col('e0a868')})
  (`self.Rect` (+ (- X 3.0) (* 10.0 Way)) (- Y 2.0) 6.0 5.0 {INK}) (`self.Rect` (+ (- X 2.0) (* 10.0 Way)) (- Y 1.0) 4.0 3.0 {W_})
  (`self.Rect` (- (- X 2.0) (* 10.0 Way)) (- Y 2.0) 5.0 5.0 {CY}))
; The light a weapon catches with: R is how wide it spreads, A how solid it is, T drives the motion
(fn `CatchFx`
  (params (Sty :type Integer) (El :type Integer) (Cx :type Float) (Cy :type Float) (R :type Float) (A :type Float) (T :type Float))
  (locals (Tint :type "LinearColor Structure") (Lite :type "LinearColor Structure") (Leaf :type "LinearColor Structure"))
  (set `local.Lite` ({M}MakeColor` 1.0 1.0 1.0 A))
  (set `local.Leaf` ({M}Multiply_LinearColorLinearColor` {col('4fc46a')} (`local.Lite`)))
  (set `local.Tint` ({M}Multiply_LinearColorLinearColor` ({M}SelectColor` {col('7ff0ff')} {ecol(f'({M}Min` El 9)')} (>= El 10)) (`local.Lite`)))
  (switch `int` Sty
    (:`0`
      (for _i (range 90)
        (bind _h {fl(mod('_i',3))}) (bind _an (+ (* 0.2094 {fl(div('_i',3))}) (* (+ 4.0 _h) T)))
        (bind _px (+ Cx (* (* R 0.95) ({M}Cos` _an))))
        (bind _py (+ (+ Cy (* (* R 0.42) (- _h 1.0))) (* (* R 0.3) ({M}Sin` (+ _an (* 0.9 _h))))))
        (`self.Rect` _px _py 7.0 3.0 (`local.Tint`)) (`self.Rect` _px (- _py 1.0) 7.0 1.0 (`local.Lite`))))
    (:`1`
      (for _i (range 108)
        (bind _h {fl(mod('_i',3))}) (bind _k ({M}Fraction` (+ (* 1.3 T) (* 0.333 _h)))) (bind _an (* 0.1745 {fl(div('_i',3))}))
        (`self.Rect` (+ Cx (* (* R 1.15) ({M}Cos` _an))) (+ (- (+ Cy 34.0) (* (* R 1.7) _k)) (* (* R 0.3) ({M}Sin` _an))) 7.0 3.0 ({M}SelectColor` ({M}Multiply_LinearColorLinearColor` {col('e0a45c')} (`local.Lite`)) (`local.Tint`) (== _h 1.0))))
      (for _i (range 10)
        (bind _k ({M}Fraction` (+ (* 1.7 T) (* 0.37 {fl('_i')}))))
        (`self.Rect` (+ (- Cx (* R 1.2)) (* (* R 0.26) {fl('_i')})) (- (+ Cy 38.0) (* 26.0 _k)) 4.0 4.0 {col('b98a5a')})))
    (:`2`
      (for _i (range 250)
        (bind _u (* R (- (* 0.0833 {fl(mod('_i',25))}) 1.0))) (bind _w (* R (- (* 0.5 {fl(mod(div('_i',25),5))}) 1.0)))
        (bind _fl {si(1,0,'(>= _i 125)')}) (bind _gx (* 0.72 (+ _u _w))) (bind _gy (* 0.72 ({M}SelectFloat` (- _u _w) (- _w _u) (== _fl 0))))
        (bind _sag (* 2.0 ({M}Sin` (+ (* 6.0 T) (* 0.12 _gx)))))
        (`self.Rect` (+ Cx _gx) (+ (+ Cy _gy) _sag) 3.0 3.0 ({M}SelectColor` (`local.Lite`) (`local.Tint`) (== {mod('_i',4)} 0))))
      (for _i (range 4)
        (bind _an (* 1.5708 {fl('_i')}))
        (`self.Rect` (- (+ Cx (* (* R 1.44) ({M}Cos` _an))) 3.0) (- (+ Cy (* (* R 1.44) ({M}Sin` _an))) 3.0) 7.0 7.0 (`local.Tint`))))
    (:`3`
      (for _i (range 48)
        (bind _an (* 0.1309 {fl('_i')})) (bind _rr (+ R (* 1.5 ({M}Sin` (+ (* 3.0 _an) (* 7.0 T))))))
        (`self.Rect` (+ Cx (* _rr ({M}Cos` _an))) (+ Cy (* _rr ({M}Sin` _an))) 4.0 4.0 (`local.Tint`)))
      (for _i (range 9)
        (bind _an (- (* 0.13 {fl('_i')}) 2.7))
        (`self.Rect` (+ Cx (* (* R 0.78) ({M}Cos` _an))) (+ Cy (* (* R 0.78) ({M}Sin` _an))) 4.0 3.0 (`local.Lite`)))
      (for _i (range 7)
        (bind _k ({M}Fraction` (+ T (* 0.29 {fl('_i')}))))
        (`self.Rect` (+ (- Cx (* R 0.6)) (* (* R 0.2) {fl('_i')})) (- (+ Cy (* R 0.8)) (* (* R 1.5) _k)) 3.0 3.0 (`local.Lite`))))
    (:`4`
      (for _i (range 72)
        (bind _h {fl(mod('_i',3))}) (bind _k (* 0.0435 {fl(div('_i',3))}))
        (if (< _k (* 2.6 T))
          (bind _px (+ Cx (* (* R 0.95) ({M}Sin` (+ (+ (* 6.0 _k) (* 2.09 _h)) (* 0.8 T))))))
          (bind _py (- (+ Cy (* R 1.1)) (* (* R 2.1) _k)))
          (`self.Rect` _px _py 4.0 4.0 (`local.Leaf`))
          (if (== {mod(div('_i',3),4)} 1) (`self.Rect` (+ _px 4.0) (- _py 2.0) 4.0 3.0 (`local.Leaf`)) (`self.Rect` (- _px 4.0) (- _py 4.0) 4.0 4.0 (`local.Tint`)) (`self.Rect` (- _px 3.0) (- _py 3.0) 2.0 2.0 (`local.Lite`))))))
    (:`5`
      (for _i (range 9)
        (bind _an (+ (* 0.698 {fl('_i')}) (* 2.6 T)))
        (bind _px (+ Cx (* (* R 1.1) ({M}Cos` _an)))) (bind _py (+ (+ Cy (* (* R 0.75) ({M}Sin` _an))) (* 4.0 ({M}Sin` (+ (* 9.0 T) {fl('_i')})))))
        (bind _c ({M}SelectColor` (`local.Lite`) (`local.Tint`) (== {mod('_i',3)} 0)))
        (`self.Rect` (- _px 4.0) (+ _py 3.0) 6.0 4.0 _c) (`self.Rect` _px (- _py 7.0) 2.0 11.0 _c) (`self.Rect` _px (- _py 7.0) 6.0 2.0 _c)
        (if (== {mod('_i',2)} 0) (`self.Rect` (+ _px 6.0) (- _py 7.0) 2.0 11.0 _c) (`self.Rect` (+ _px 2.0) (+ _py 3.0) 6.0 4.0 _c))))))
; A full page about one Beastkin
(fn `DrawCard`
  (params (Sp :type Integer))
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.55))}
  {box(8,4,368,208)}
  (bind _kn (> {pa('Dex','Sp')} 0))
  (bind _see (or _kn (and (== {P('Mode')} 2) (== Sp {P('FoeS')}))))
  {rect(18,12,92,92,ROW)}
  {spr('T_PocketBattlers',24,18,80,80,f"(/ {fl('(* 6 '+mod('Sp',5)+')')} 30.0)",f"(/ {fl(div('Sp',5))} 52.0)",1/30,1/52,f"({M}SelectColor` {W_} {col('2a2440')} _see)")}
  {txt(cat('"No. "',st('(+ Sp 1)')),18,110,SOFT)} {txt(ss(cat('"Caught "',st(pa('Dex','Sp'))),'"Not caught"','_kn'),18,122,GO)}
  {s('TextSize',2.0)} {txt(ss(name('Sp'),'"? ? ?"','_see'),120,14,GO)} {s('TextSize',1.0)}
  {txt(ss(sel(pa('Elem','Sp'),EL,'String'),'"Unknown element"','_see'),120,36,ecol(pa('Elem','Sp')))}
  {txt(ss(sel(pa('Elem','Sp'),VSN,'String'),'""','_see'),120,48,WH,40)}
  {txt(q('Health'),120,74,SOFT)} {txt(q('Attack'),120,85,SOFT)} {txt(q('Speed'),120,96,SOFT)}
  (if _kn {bar(166,76,190,f"({M}FClamp` (/ {fl(mhp('Sp','50'))} 320.0) 0.05 1.0)",col('6ee07a'))} {bar(166,87,190,f"({M}FClamp` (/ {fl(pa('Atk','Sp'))} 190.0) 0.05 1.0)",col('ff8a5a'))} {bar(166,98,190,f"({M}FClamp` (/ {fl(pa('Spd','Sp'))} 14.0) 0.05 1.0)",CY)}
    (else {txt(q('Catch one to fill in this page.'),166,85,SOFT)}))
  {rect(18,134,348,1,EDGE)}
  (for _i (range 9)
    {txt(ss(cat(move('Sp','_i'),ss('""',cat('" L"',st(sel('_i',SKL))),'(< _i 3)')),'"- - -"','_kn'),"(+ 18.0 (* 118.0 "+fl(mod('_i',3))+"))","(+ 139.0 (* 11.0 "+fl(div('_i',3))+"))",f"({M}SelectColor` {WH} {SOFT} _kn)")})
  {rect(18,173,348,1,EDGE)}
  {txt(cat('"Home: "',pa('WhereT','Sp')),18,178,SOFT)}
  {txt(ss(ss(cat('"Grows into "',name(pa('Evo','Sp')),'" at level "',st(pa('EvoLv','Sp'))),'"This is its last form."',f"(> {pa('Evo','Sp')} 0)"),'""','_kn'),18,189,CY)}
  {txt(q('^E more info   ^H next   ^X back'),150,200,SOFT)})
; The second page: a note, its size, where to look, how hard it is to catch and who it grows with
(fn `DrawCard2`
  (params (Sp :type Integer))
  {ME}
  {rect(-400,-300,1200,900,col('08060a',.55))}
  {box(8,4,368,208)}
  (bind _kn (> {pa('Dex','Sp')} 0))
  (bind _see (or _kn (and (== {P('Mode')} 2) (== Sp {P('FoeS')}))))
  {s('TextSize',2.0)} {txt(ss(name('Sp'),'"? ? ?"','_see'),18,12,GO)} {s('TextSize',1.0)}
  {rtxt(ss(pa('Size','Sp'),'"Size unknown"','_kn'),366,16,SOFT)}
  {txt(ss(pa('Lore','Sp'),'"Catch one, and you can write its story here."','_kn'),18,34,WH,56)}
  {rect(18,70,348,1,EDGE)}
  {txt(q('Where'),18,76,CY)} {txt(pa('WhereT','Sp'),96,76,WH)}
  {txt(q('When'),18,88,CY)} {txt(ss(cat('"After "',st(pa('NeedT','Sp')),ss('" dojo trophy"','" dojo trophies"',f"(== {pa('NeedT','Sp')} 1)")),'"From the start"',f"(> {pa('NeedT','Sp')} 0)"),96,88,WH)}
  {txt(q('Catching'),18,100,CY)} {txt(ss(ss(ss('"Easy"','"Takes some care"',f"(>= {pa('Rate','Sp')} 95)"),'"Hard. Tire it out first"',f"(>= {pa('Rate','Sp')} 70)"),'"?"','_see'),96,100,WH)}
  {txt(q('Card'),18,112,CY)} {txt(ss(cat('"HP "',st(pa('CHp','Sp')),'", hits for "',st(pa('CDm','(* 2 Sp)')),'" or "',st(pa('CDm','(+ 1 (* 2 Sp))'))),'"?"','_kn'),96,112,WH)}
  {txt(q('Combo'),18,124,CY)}
  (if (and (>= Sp 5) (< Sp 224))
    (bind _f0 (- Sp {mod('(- Sp 5)',3)}))
    {txt(ss(cat('"Pairs with "',name("COMBO")),'"No partner known"',"(>= COMBO 0)").replace('COMBO',combo('_f0')),96,124,WH)}
    {rect(18,138,348,1,EDGE)}
    (for _i (range 3)
      (bind _k (+ _f0 _i)) (bind _fx (+ 56.0 (* 108.0 {fl('_i')}))) (bind _ko (> {pa('Dex','_k')} 0))
      {mini('_k',0,'_fx',142,c=f"({M}SelectColor` {W_} {col('2a2440')} _ko)")}
      {txt(ss(name('_k'),'"? ? ?"','_ko'),'(- _fx 6.0)',176,f"({M}SelectColor` {GO} {SOFT} (== _k Sp))")}
      (if (< _i 2) {txt(cat('"L"',st(pa('EvoLv','_k')),'" >"'),'(+ _fx 54.0)',156,CY)}))
    (else {txt(q('One of a kind'),96,124,WH)} {rect(18,138,348,1,EDGE)} {mini('Sp',0,170,142,c=f"({M}SelectColor` {W_} {col('2a2440')} _kn)")}))
  {txt(q('^E first page   ^H next   ^X back'),150,198,SOFT)})
; Light from a wristband spreads out until a Beastkin stands in it
(fn `HoloBeam`
  (params (X0 :type Float) (Y0 :type Float) (X1 :type Float) (Y1 :type Float) (T :type Float))
  (bind _a (* 0.5 {c01('(- 1.1 T)')})) (bind _w {c01('(* 4.0 T)')})
  (for _i (range 30)
    (bind _k (* _w (* 0.0345 {fl('_i')}))) (bind _hh (+ 1.0 (* 38.0 _k)))
    (`self.Rect` (- ({M}Lerp` X0 X1 _k) 1.0) (- ({M}Lerp` Y0 Y1 _k) _hh) 3.0 (* 2.0 _hh) ({M}MakeColor` 0.25 0.9 1.0 (* _a 0.55))))
  (for _j (range 9)
    (bind _y (- (+ Y1 38.0) ({M}Percent_FloatFloat` (+ (* 9.0 {fl('_j')}) (* 60.0 T)) 80.0)))
    (`self.Rect` (- X1 38.0) _y 76.0 1.0 ({M}MakeColor` 0.6 1.0 1.0 (* _a _w))))
  (`self.Rect` (- X0 3.0) (- Y0 3.0) 6.0 6.0 ({M}MakeColor` 0.9 1.0 1.0 (* 1.6 _a))))
(fn `HitStar`
  (params (X :type Float) (Y :type Float) (T :type Float) (Tint :type "LinearColor Structure"))
  (if (< T 0.34)
    (for _i (range 30)
      (bind _an (* 0.6283 {fl(div('_i',3))})) (bind _r (+ (* 120.0 T) (* 5.0 {fl(mod('_i',3))}))) (bind _z (- 6.0 (* 1.5 {fl(mod('_i',3))})))
      {rect(f"(+ X (* _r ({M}Cos` _an)))",f"(+ Y (* _r {sin('_an')}))",'_z','_z',f"({M}SelectColor` {W_} Tint (== {mod('_i',3)} 0))")})))
(fn `MoveFx`
  (params (El :type Integer) (Kind :type Integer) (Sx :type Float) (Sy :type Float) (Tx :type Float) (Ty :type Float) (T :type Float))
  (locals (A :type Float) (G :type Float) (GS :type Float) (Lite :type "LinearColor Structure") (Tint :type "LinearColor Structure"))
  (if (< T 1.35)
  (set `local.A` ({M}FMin` ({M}FClamp` (* 8.0 T) 0.0 1.0) ({M}FClamp` (* 4.0 (- 1.35 T)) 0.0 1.0)))
  (set `local.G` (+ Ty 38.0)) (set `local.GS` (+ Sy 38.0))
  (set `local.Lite` ({M}MakeColor` 1.0 1.0 1.0 (`local.A`)))
  (set `local.Tint` ({M}Multiply_LinearColorLinearColor` {ecol('El')} (`local.Lite`)))
  (bind _q ({M}FClamp` (* 1.5 (- T 0.4)) 0.0 1.0))
  (switch `int` {si(4,si(0,'Kind','(> Kind 3)'),'(== Kind 6)')}
    (:`1`
      ; strength streams back from the target
      (for _i (range 54)
        (bind _k (- (* 1.5 T) (* 0.05 {fl(div('_i',3))})))
        (if (and (> _k 0.0) (< _k 1.0))
          (bind _w (* 16.0 ({M}Sin` (+ (* 6.28 _k) (* 2.09 {fl(mod('_i',3))})))))
          (`self.Rect` ({M}Lerp` Tx Sx _k) (+ (- ({M}Lerp` Ty Sy _k) (* 22.0 ({M}Sin` (* 3.14 _k)))) _w) 5.0 5.0 ({M}SelectColor` (`local.Lite`) (`local.Tint`) (== {mod(div('_i',3),4)} 0)))))
      (for _i (range 24)
        (bind _an (* 0.2618 {fl('_i')})) (bind _r (* 44.0 (- 1.0 ({M}Fraction` (* 1.6 T)))))
        {rect('(+ Sx (* _r ({M}Cos` _an)))'.replace('{M}',M),'(+ Sy (* _r ({M}Sin` _an)))'.replace('{M}',M),4,4,KT('7af0a0'))}))
    (:`2`
      ; light climbs around the one that powers up
      (for _i (range 40)
        (bind _k ({M}Fraction` (+ (* 1.5 T) (* 0.29 {fl('_i')})))) (bind _an (+ (* 0.785 {fl('_i')}) (* 5.0 T)))
        {rect('(+ Sx (* 40.0 ({M}Cos` _an)))'.replace('{M}',M),'(- (+ (`local.GS`) (* 6.0 ({M}Sin` _an))) (* 84.0 _k))'.replace('{M}',M),4,'(+ 5.0 (* 12.0 (- 1.0 _k)))',f"({M}SelectColor` (`local.Lite`) (`local.Tint`) (== {mod('_i',3)} 0))")})
      (for _i (range 15)
        (bind _k ({M}Fraction` (+ (* 1.1 T) (* 0.333 {fl(div('_i',5))})))) (bind _d {fl(mod('_i',5))})
        {rect("(+ (- Sx 2.0) (* 7.0 (- _d 2.0)))","(+ (- (+ Sy 26.0) (* 66.0 _k)) (* 5.0 ({M}Abs` (- _d 2.0))))".replace('{M}',M),7,5,KT('ffe04a'))}))
    (:`3`
      ; a shield of little tiles
      (for _i (range 63)
        (bind _cxx {fl(mod('_i',9))}) (bind _ry {fl(div('_i',9))}) (bind _ux (- _cxx 4.0)) (bind _uy (- _ry 3.0))
        (if (and (< (+ (* _ux _ux) (* 1.7 (* _uy _uy))) 17.5) (> (* 3.2 T) (* 0.14 (+ _cxx _ry))))
          (bind _sw ({M}Fraction` (- (* 1.3 T) (* 0.06 (+ _cxx _ry)))))
          (`self.Rect` (+ (- Sx 4.0) (* 10.0 _ux)) (+ (- Sy 4.0) (* 11.0 _uy)) 9.0 10.0 ({M}Multiply_LinearColorLinearColor` ({M}SelectColor` {W_} {ecol('El')} (< _sw 0.16)) ({M}MakeColor` 1.0 1.0 1.0 (* (`local.A`) 0.62)))))))
    (:`4`
      ; three quick slashes
      (for _i (range 48)
        (bind _j {fl(div('_i',3))}) (bind _n {fl(mod('_i',3))})
        (bind _hd (- (* 4.4 (- T (* 0.12 _n))) (* 0.0625 _j)))
        (if (and (> _hd 0.0) (< _hd 1.0))
          (bind _z (+ 1.0 (* 5.0 ({M}Sin` (* 0.2 _j)))))
          (`self.Rect` (+ (+ (- Tx 42.0) (* 14.0 _n)) (* 4.0 _j)) (+ (- Ty 34.0) (* 4.0 _j)) 5.0 _z ({M}SelectColor` (`local.Lite`) (`local.Tint`) (< _hd 0.35))))))
    (:Default
      (if (== Kind 5)
        {rect(0,0,384,216,f"({M}Multiply_LinearColorLinearColor` {ecol('El')} ({M}MakeColor` 0.35 0.35 0.35 (* 0.34 (`local.A`))))")}
        (if (> _q 0.0)
          (for _i (range 56)
            (bind _an (* 0.1122 {fl('_i')})) (bind _r (+ 10.0 (* 84.0 _q)))
            {rect('(+ Tx (* _r ({M}Cos` _an)))'.replace('{M}',M),'(+ (- (`local.G`) 2.0) (* (* 0.3 _r) ({M}Sin` _an)))'.replace('{M}',M),6,3,f"({M}MakeColor` 1.0 1.0 1.0 (- 1.0 _q))")})))
      (`self.ElFx` El Sx Sy Tx Ty T _q (`local.Tint`) (`local.Lite`))
      (if (and (== Kind 4) (> _q 0.0))
        ; little stars go round the head
        (for _i (range 5)
          (bind _an (+ (* 1.2566 {fl('_i')}) (* 6.0 T))) (bind _px (+ Tx (* 30.0 ({M}Cos` _an)))) (bind _py (+ (- Ty 38.0) (* 8.0 ({M}Sin` _an))))
          {rect('(- _px 4.0)','(- _py 1.0)',9,3,KT('ffe04a'))} {rect('(- _px 1.0)','(- _py 4.0)',3,9,KT('ffe04a'))}))))))
(fn `ElFx`
  (params (El :type Integer) (Sx :type Float) (Sy :type Float) (Tx :type Float) (Ty :type Float) (T :type Float) (Q :type Float) (Tint :type "LinearColor Structure") (Lite :type "LinearColor Structure"))
  (locals (G :type Float))
  (set `local.G` (+ Ty 38.0))
  (switch `int` El
    (:`0`
      ; Rhythm: notes dance over, sound rings burst out
      (for _i (range 9)
        (bind _k (- (* 2.1 T) (* 0.1 {fl('_i')})))
        (if (and (> _k 0.0) (< _k 1.0))
          (bind _px ({M}Lerp` Sx Tx _k)) (bind _py (+ ({M}Lerp` Sy Ty _k) (* 20.0 ({M}Sin` (+ (* 7.0 _k) (* 1.3 {fl('_i')}))))))
          (bind _c ({M}SelectColor` Lite Tint (== {mod('_i',3)} 0)))
          (`self.Rect` (- _px 4.0) (+ _py 3.0) 7.0 5.0 _c) (`self.Rect` (+ _px 1.0) (- _py 8.0) 2.0 12.0 _c) (`self.Rect` (+ _px 1.0) (- _py 8.0) 7.0 3.0 _c)))
      (if (> Q 0.0) (for _i (range 84)
        (bind _an (* 0.2244 {fl(mod('_i',28))})) (bind _r (* 58.0 ({M}Fraction` (+ Q (* 0.333 {fl(div('_i',28))})))))
        {rect('(+ Tx (* _r ({M}Cos` _an)))'.replace('{M}',M),'(+ Ty (* _r ({M}Sin` _an)))'.replace('{M}',M),4,4,f"({M}SelectColor` Lite Tint (== {div('_i',28)} 1))")})))
    (:`1`
      ; Stone: boulders drop, dust rolls out
      (for _i (range 7)
        (bind _k ({M}FClamp` (* 2.6 (- T (* 0.08 {fl(mod('(* 3 _i)',7))}))) 0.0 1.0)) (bind _z (+ 11.0 (* 4.0 {fl(mod('_i',3))})))
        (bind _px (+ (- Tx 46.0) (* 13.0 {fl('_i')}))) (bind _py (- ({M}Lerp` (- Ty 76.0) (`local.G`) (* _k _k)) _z))
        (if (> _k 0.0) {rect('(- _px 1.0)','(- _py 1.0)','(+ _z 2.0)','(+ _z 2.0)',KL('3a2e2a'))} {rect('_px','_py','_z','_z',KL('a08a74'))} {rect('_px','_py','(- _z 4.0)',3,KL('d8c4a8'))} {rect('(+ _px 3.0)','(+ _py 6.0)',4,2,KL('6a5848'))}))
      (if (> Q 0.0) (for _i (range 22)
        (bind _d (- {fl('_i')} 10.5))
        {rect('(+ Tx (* _d (+ 2.5 (* 4.0 Q))))','(- (- (`local.G`) 2.0) (* (* 22.0 ({M}Sin` (* 3.14 Q))) ({M}Fraction` (* 0.37 {fl(\'_i\')}))))'.replace('{M}',M).replace("{fl('_i')}",fl('_i')),7,5,f"({M}Multiply_LinearColorLinearColor` {col('d8c4a8')} ({M}MakeColor` 1.0 1.0 1.0 (- 1.0 Q)))")})))
    (:`2`
      ; Shard: crystals close in from every side and shatter
      (for _i (range 72)
        (bind _n {fl(div('_i',6))}) (bind _j {fl(mod('_i',6))})
        (bind _k ({M}FClamp` (* 2.4 (- T (* 0.02 _n))) 0.0 1.0)) (bind _an (+ 0.26 (* 0.5236 _n)))
        (bind _r (+ ({M}Lerp` 66.0 8.0 (* _k _k)) (* 5.0 _j))) (bind _z (- 8.0 (* 2.0 ({M}Abs` (- _j 2.0)))))
        (if (and (> _k 0.0) (< Q 0.35)) {rect('(+ Tx (* _r ({M}Cos` _an)))'.replace('{M}',M),'(+ Ty (* _r ({M}Sin` _an)))'.replace('{M}',M),'_z','_z',f"({M}SelectColor` Lite Tint (<= _j 1.0))")}))
      (if (> Q 0.1) (for _i (range 26)
        (bind _an (* 2.4 {fl('_i')})) (bind _r (* (* 70.0 Q) (+ 0.35 ({M}Fraction` (* 0.618 {fl('_i')})))))
        {rect('(+ Tx (* _r ({M}Cos` _an)))'.replace('{M}',M),'(+ (+ Ty (* _r ({M}Sin` _an))) (* 26.0 (* Q Q)))'.replace('{M}',M),5,5,f"({M}SelectColor` Lite Tint (== {mod('_i',3)} 0))")})))
    (:`3`
      ; Moon: night falls, a crescent swings down among the stars
      {rect(0,0,384,216,f"({M}Multiply_LinearColorLinearColor` {col('10083a',.45)} Lite)")}
      (for _i (range 16)
        (bind _k ({M}Fraction` (+ (* 0.9 T) (* 0.618 {fl('_i')})))) (bind _px (+ (- Tx 76.0) (* 10.0 {fl(mod('(* 7 _i)',16))}))) (bind _py (+ (- Ty 84.0) (* 120.0 _k)))
        {rect('(- _px 2.0)','_py',5,1,'Lite')} {rect('_px','(- _py 2.0)',1,5,'Lite')})
      (bind _mu ({M}FClamp` (* 2.0 T) 0.0 1.0)) (bind _mx ({M}Lerp` (- Tx 70.0) Tx _mu)) (bind _my ({M}Lerp` (- Ty 84.0) Ty (* _mu _mu)))
      (for _i (range 46)
        (bind _an (- (* 0.0667 {fl('_i')}) 1.5)) (bind _w (* 15.0 ({M}Cos` _an)))
        {rect('(- (+ _mx (* 32.0 ({M}Cos` _an))) _w)'.replace('{M}',M),'(+ _my (* 34.0 ({M}Sin` _an)))'.replace('{M}',M),'(+ 2.0 _w)',3,f"({M}SelectColor` Lite Tint (== {mod('_i',5)} 0))")}))
    (:`4`
      ; Thorn: vines burst out of the ground
      (for _i (range 70)
        (bind _h {fl(mod('_i',5))}) (bind _k (* 0.0714 {fl(div('_i',5))}))
        (if (< _k (- (* 2.2 T) (* 0.08 _h)))
          (bind _px (+ (+ (- Tx 44.0) (* 21.0 _h)) (* 6.0 ({M}Sin` (+ (* 6.0 _k) _h))))) (bind _py (- (`local.G`) (* (+ 58.0 (* 5.0 {fl(mod('(* 3 _i)',5))})) _k)))
          {rect('(- _px 1.0)','_py',8,7,KL('1e4a2c'))} {rect('_px','_py',5,6,KL('4fc46a'))}
          (if (== {mod(div('_i',5),4)} 1) {rect('(+ _px 5.0)','(+ _py 1.0)',4,3,'Tint')} {rect('(+ _px 8.0)','_py',2,2,'Lite')})
          (if (== {mod(div('_i',5),4)} 3) {rect('(- _px 5.0)','(+ _py 1.0)',5,3,'Tint')})))
      (if (> Q 0.0) (for _i (range 12)
        (bind _an (* 0.5236 {fl('_i')})) {rect('(+ Tx (* (* 60.0 Q) ({M}Cos` _an)))'.replace('{M}',M),'(+ Ty (* (* 46.0 Q) ({M}Sin` _an)))'.replace('{M}',M),6,4,'Tint')})))
    (:`5`
      ; Tide: a wave rolls over the target
      (bind _tk ({M}FClamp` (* 1.15 T) 0.0 1.0)) (bind _wx ({M}Lerp` Sx (+ Tx ({M}SelectFloat` 24.0 -24.0 (> Tx Sx))) _tk)) (bind _yb ({M}Lerp` (+ Sy 40.0) (+ Ty 40.0) _tk))
      (bind _thh (* 78.0 ({M}Sin` (* 3.14 ({M}FClamp` (* 0.82 T) 0.0 1.0)))))
      (for _i (range 26)
        (bind _u (* 0.04 {fl('_i')})) (bind _h (+ 2.0 (* _thh ({M}Sin` (* 3.14 (* _u _u)))))) (bind _bx ({M}SelectFloat` (- (+ _wx (* 104.0 _u)) 62.0) (+ (- _wx (* 104.0 _u)) 58.0) (> Tx Sx)))
        {rect('_bx','(- _yb _h)',5,'_h',f"({M}Multiply_LinearColorLinearColor` {col('2f78d8',.86)} Lite)")} {rect('_bx','(- _yb (* 0.72 _h))',5,'(* 0.2 _h)','Tint')}
        {rect('_bx','(- _yb (+ _h (* 2.0 ({M}Sin` (+ (* 14.0 T) (* 0.9 {I}))))))'.replace('{M}',M).replace('{I}',fl('_i')),5,4,'Lite')})
      (if (> Q 0.0) (for _i (range 18)
        (bind _d (- {fl('_i')} 8.5)) {rect('(+ Tx (* _d (+ 2.0 (* 6.0 Q))))','(- (+ Ty 18.0) (* (+ 24.0 (* 6.0 {J})) ({M}Sin` (* 3.14 Q))))'.replace('{M}',M).replace('{J}',fl(mod('(* 5 _i)',7))),4,5,f"({M}SelectColor` Lite Tint (== {mod('_i',2)} 0))")})))
    (:`6`
      ; Ember: a fireball flies over, then flames climb
      (bind _ek (* 2.3 T))
      (if (< _ek 1.0)
        (for _i (range 10)
          (bind _kk ({M}FMax` 0.0 (- _ek (* 0.045 {fl('_i')})))) (bind _z (- 22.0 (* 2.0 {fl('_i')})))
          (bind _px ({M}Lerp` Sx Tx _kk)) (bind _py (- ({M}Lerp` Sy Ty _kk) (* 26.0 ({M}Sin` (* 3.14 _kk)))))
          (`self.Rect` (- _px (* 0.5 _z)) (- _py (* 0.5 _z)) _z _z ({M}SelectColor` {col('ffe88a')} ({M}SelectColor` {col('ff9a3c')} {col('d83a2a',.7)} (< _i 5)) (< _i 2))))
        (else (for _i (range 46)
          (bind _u ({M}Fraction` (+ (* 1.9 T) (* 0.618 {fl('_i')})))) (bind _z (* 15.0 (- 1.0 _u)))
          {rect('(- (+ (- Tx 44.0) (* 4.0 {J})) (* 0.5 _z))'.replace('{J}',fl(mod('(* 5 _i)',23))),'(- (- (`local.G`) (* 74.0 _u)) _z)','_z','_z',f"({M}Multiply_LinearColorLinearColor` ({M}SelectColor` {col('ffe88a')} ({M}SelectColor` {col('ff9a3c')} {col('d83a2a')} (< _u 0.6)) (< _u 0.25)) Lite)")}))))
    (:`7`
      ; Gale: a whirlwind crosses over and spins in place
      (bind _cx (+ ({M}Lerp` Sx Tx ({M}FClamp` (* 1.9 T) 0.0 1.0)) (* 5.0 ({M}Sin` (* 9.0 T))))) (bind _gy ({M}Lerp` (+ Sy 40.0) (`local.G`) ({M}FClamp` (* 1.9 T) 0.0 1.0)))
      (for _i (range 90)
        (bind _row {fl(div('_i',5))}) (bind _an (+ (+ (* 12.0 T) (* 0.45 _row)) (* 1.2566 {fl(mod('_i',5))}))) (bind _w (+ 6.0 (* 2.5 _row)))
        {rect('(- (+ _cx (* _w ({M}Cos` _an))) 5.0)'.replace('{M}',M),'(+ (- _gy (* 5.0 _row)) (* (* 0.16 _w) ({M}Sin` _an)))'.replace('{M}',M),10,3,f"({M}SelectColor` Lite Tint (== {mod('_i',5)} 0))")})
      (for _i (range 8) (bind _k ({M}Fraction` (+ (* 1.7 T) (* 0.37 {fl('_i')})))) {rect('(+ (- Tx 90.0) (* 150.0 _k))','(+ (- Ty 46.0) (* 11.0 {I}))'.replace('{I}',fl('_i')),22,2,f"({M}Multiply_LinearColorLinearColor` {col('ffffff',.5)} Lite)")}))
    (:`8`
      ; Frost: ice spikes grow from the floor while snow falls
      {rect(0,0,384,216,f"({M}Multiply_LinearColorLinearColor` {col('bfe6ff',.16)} Lite)")}
      (for _i (range 63)
        (bind _n {fl(mod('_i',7))}) (bind _j {fl(div('_i',7))}) (bind _gr ({M}FClamp` (* 3.2 (- T (* 0.07 _n))) 0.0 1.0))
        (bind _hh (* _gr (+ 42.0 (* 9.0 {fl(mod('(* 3 _i)',7))})))) (bind _w (* 15.0 (- 1.0 (* 0.111 _j)))) (bind _px (+ (- Tx 45.0) (* 15.0 _n)))
        (if (> _gr 0.0) {rect('(- _px (* 0.5 _w))','(- (`local.G`) (* (* 0.111 (+ _j 1.0)) _hh))','_w','(+ 1.0 (* 0.111 _hh))','Tint')} {rect('(- _px (* 0.5 _w))','(- (`local.G`) (* (* 0.111 (+ _j 1.0)) _hh))','(* 0.3 _w)','(+ 1.0 (* 0.111 _hh))','Lite')}))
      (for _i (range 22)
        (bind _k ({M}Fraction` (+ (* 1.1 T) (* 0.618 {fl('_i')}))))
        {rect('(+ (+ (- Tx 70.0) (* 6.5 {I})) (* 6.0 ({M}Sin` (+ (* 5.0 T) {I}))))'.replace('{M}',M).replace('{I}',fl('_i')),'(+ (- Ty 80.0) (* 120.0 _k))',3,3,'Lite')}))
    (:Default
      ; Neon: bolts crackle down and sparks jump
      {rect(0,0,384,216,f"({M}Multiply_LinearColorLinearColor` {col('2a0840',.35)} Lite)")}
      (bind _stp ({M}Conv_IntToDouble` ({M}FFloor` (* 11.0 T))))
      (for _i (range 54)
        (bind _b {fl(div('_i',18))}) (bind _j {fl(mod('_i',18))})
        (if (> (* 3.0 T) (+ (* 0.45 _b) (* 0.03 _j)))
          (bind _z0 (* 9.0 ({M}Sin` (+ (+ (* 0.75 _j) (* 1.9 _stp)) (* 4.0 _b)))))
          (bind _px (+ (+ Tx (* 24.0 (- _b 1.0))) _z0)) (bind _py (+ (- (`local.G`) 126.0) (* 7.0 _j)))
          {rect('(- _px 3.0)','_py',8,8,'Tint')} {rect('(- _px 1.0)','_py',4,8,'Lite')}))
      (for _i (range 20)
        (bind _an (+ (* 2.4 {fl('_i')}) _stp)) (bind _r (+ 14.0 (* 34.0 ({M}Fraction` (+ (* 2.0 T) (* 0.618 {fl('_i')}))))))
        {rect('(+ Tx (* _r ({M}Cos` _an)))'.replace('{M}',M),'(+ Ty (* _r ({M}Sin` _an)))'.replace('{M}',M),5,2,f"({M}SelectColor` Lite Tint (== {mod('_i',2)} 0))")}))))
(fn `DrawBattle`
  (locals (FS :type Float) (OS :type Float))
  {ME}
  (bind _sh {sf(f"({M}FClamp` (- (+ (* 3.0 {P('TCell')}) (* 0.5 (- 384.0 {P('TW')}))) 5.0) 0.0 44.0)",0.0,P('TOn'))})
  {seas(spr('T_PocketArenas10',0,0,384,216,f"(* 0.5 {fl(mod(P('Arena'),2))})",f"(/ {fl(div(P('Arena'),2))} 6.0)",.5,1/6),'T_PocketArenas10')}
  (if (<= {P('Arena')} 5)
    (`self.Dusk` 0.0 0.0 384.0 216.0)
    (if (> {P('Night')} 0.3) (for _st (range 26) {rect(fl(mod('(+ 11 (* _st 137))',384)),fl(mod('(+ 5 (* _st 53))',58)),1,1,f"({M}MakeColor` 1.0 1.0 1.0 (* {P('Night')} (+ 0.55 (* 0.4 {sin('(+ '+fl('_st')+' (* 2.0 '+P('Clock')+'))')}))))")}))
    (`self.Weather` 0.0 0.0 384.0 216.0))
  ; Everyone picks up a little of the local light
  (bind _lit (select `int` {P('Arena')} :`0` {col('ffffff')} :`1` {col('f2fbff')} :`2` {col('fff0dc')} :`3` {col('cfd2ff')} :`4` {col('eef0f6')} :`5` {col('ffeadc')} :`6` {col('fff4e4')} :`7` {col('ffe8dc')} :`8` {col('dcd4f4')} :`9` {col('fff0d4')} :`10` {col('fff4e2')} :`11` {col('e4f0ea')} :!type "LinearColor Structure"))
  ; Creatures hold their stance in battle; only hits, casts and entrances move them
  ; Foe
  (set `local.FS` 1.0)
  (if {fx(4)} (set `local.FS` {mx(0.0,f'(- 1.0 (* 1.3 {FT}))')})
    (elif {fx(10)} (set `local.FS` ({M}FClamp` (* 3.0 {FT}) 0.0 1.0)))
    (elif {fx(5)} (set `local.FS` {mx(0.0,f'(- 1.0 (* 2.0 {FT}))')})))
  (bind _shx {sf(f'(* 5.0 {sin(f"(* 60.0 {FT})")})',0.0,f'(and {fx(1)} (< {FT} 0.4))')})
  (bind _hol (and (> {P('Duel')} 0) (or {fx(8)} {fx(17)})))
  (if _hol (set `local.FS` ({M}FClamp` (* 1.5 (- {FT} 0.15)) 0.0 1.0)))
  (bind _in {sf(f'(* 180.0 {mx(0.0,f"(- 1.0 (* 2.0 {FT}))")})',0.0,f"(and {fx(8)} (== {P('Duel')} 0))")})
  (if (and (> {P('Duel')} 0) (> {P('ShownR')} 0))
    (bind _rsh {sf(f'(* 5.0 {sin(f"(* 60.0 {FT})")})',0.0,f'(and {fx(14)} (< {FT} 0.4))')})
    (bind _rl {sf(f'(* -24.0 {sin(mn(3.14,f"(* 5.0 {FT})"))})',0.0,f"(and {HUMP} (or {fx(15)} {fx(2)}))")})
    (bind _rg {pa('RGear','(- '+P('Duel')+' 1)')}) (bind _rr {pa('RRow','(- '+P('Duel')+' 1)')}) (bind _rm {si(0,1,f"(> {pa('WGun','_rg')} 0)")})
    (if {HUMP} {arm('_rg',f"(+ (+ 306.0 (+ _rsh _rl)) {sf(-5.0,-12.0,'(== _rm 0)')})",sf(66.0,60.0,'(== _rm 0)'),flip=True)})
    {spr('T_PocketFolkCast','(+ 306.0 (+ _rsh _rl))',30,80,96,f"(/ {fl('(+ (* 3 '+mod('_rr',4)+') '+si('_rm',2,HUMP)+')')} 12.0)",f"(/ {fl(div('_rr',4))} 12.0)",1/12,1/12)}
    (if (and {fx(15)} (and (== {pa('WGun','_rg')} 2) (< {FT} 0.45))) (bind _ak (/ {FT} 0.45)) (`self.Arrow` ({M}Lerp` 300.0 (+ _sh 74.0) _ak) (+ ({M}Lerp` 84.0 122.0 _ak) (* -16.0 {sin('(* 3.14 _ak)')})) -1.0))
    (if (and (== {pa('WGun','_rg')} 1) (and {fx(15)} (< {FT} 0.14))) {spr('T_PocketHunter',288,78,16,16,160/176,0,4/176,.05,col('ff9a3c'))} {spr('T_PocketHunter',292,82,8,8,160/176,0,4/176,.05,col('fff6c8'))}))
  (if (and _hol (< {FT} 1.1)) (`self.HoloBeam` 322.0 92.0 278.0 86.0 {FT}))
  (if (or (not {P('FoeGone')}) (or {fx(4)} {fx(5)}))
    {spr('T_PocketBattlers',f"(+ (- 278.0 (* 40.0 (`local.FS`))) (+ _shx _in))",f"(- 126.0 (* 80.0 (`local.FS`)))",'(* 80.0 (`local.FS`))','(* 80.0 (`local.FS`))',f"(/ {fl('(+ (* 6 '+mod(P('FoeS'),5)+') 0)')} 30.0)",f"(/ {fl(div(P('FoeS'),5))} 52.0)",1/30,1/52,f"({M}SelectColor` {col('ff9090')} _lit (and (and {fx(1)} (< {FT} 0.42)) (< ({M}FMod` {FT} 0.14) 0.07)))")})
  ; Own creature
  (set `local.OS` 1.0)
  (if {fx(6)} (set `local.OS` {mx(0.0,f'(- 1.0 (* 2.0 {FT}))')}))
  (bind _own_in (* 0.0 {FT}))
  (if {fx(9)} (set `local.OS` ({M}FClamp` (* 1.5 (- {FT} 0.15)) 0.0 1.0)))
  (bind _osh {sf(f'(* 5.0 {sin(f"(* 60.0 {FT})")})',0.0,f'(and {fx(2)} (< {FT} 0.4))')})
  (if (and {fx(9)} (< {FT} 1.1)) (`self.HoloBeam` (+ _sh 52.0) 128.0 (+ _sh 100.0) 122.0 {FT}))
  (if (or (not {P('OwnGone')}) {fx(6)})
    {spr('T_PocketBattlers',f"(+ (- (+ _sh 100.0) (* 40.0 (`local.OS`))) (+ _osh _own_in))",'(- 162.0 (* 80.0 (`local.OS`)))','(* 80.0 (`local.OS`))','(* 80.0 (`local.OS`))',f"(/ {fl('(+ (+ 3 (* 6 '+mod(P('OwnS'),5)+')) 0)')} 30.0)",f"(/ {fl(div(P('OwnS'),5))} 52.0)",1/30,1/52,f"({M}SelectColor` {col('ff9090')} _lit (and (and {fx(2)} (< {FT} 0.42)) (< ({M}FMod` {FT} 0.14) 0.07)))").replace('_lit (and',f"({M}SelectColor` {col('8af4ff',.75)} _lit (and {fx(9)} (< {FT} 0.8))) (and",1)})
  ; The hunter stands beside the team with the equipped weapon
  (bind _hl {sf(f'(* 30.0 {sin(mn(3.14,f"(* 5.0 {FT})"))})',0.0,fx(11))})
  (bind _hs {sf(f'(* 5.0 {sin(f"(* 60.0 {FT})")})',0.0,f'(and {fx(15)} (< {FT} 0.4))')})
  (bind _hx (+ (- (+ _hl _hs) (- 10.0 _sh)) {sf(f'(* 4.0 {sin(f"(* 40.0 {FT})")})',0.0,f'(and {fx(12)} (< {FT} 0.5))')}))
  (bind _hy {sf(74.0,160.0,f"(> {P('ShownH')} 0)")})
  (if (or {fx(13)} {fx(16)})
    (for _i (range 16)
      (bind _an (+ (* 0.3927 {fl('_i')}) (* 2.0 {FT})))
      {spr('T_PocketHunter',f"(+ (+ _sh 20.0) (* 30.0 ({M}Cos` _an)))",f"(+ 158.0 (* 8.0 {sin('_an')}))",5,5,160/176,0,4/176,.05,f"({M}SelectColor` {col('9cffb0')} {ecol(P('CastEl'))} {fx(16)})")}))
  (`self.HunterCast` _hx _hy {si(si(0,1,f"(> {pa('WGun',P('Weapon'))} 0)"),2,f"(or {HUMP} (== {P('Duel')} 0))")})
  ; Muzzle flash, or the arc of a blade. Catching shots land where the ring was
  (bind _wild (== {P('Duel')} 0))
  (bind _tx2 {sf(f"(+ 278.0 {P('AimX')})",sf(346.0,278.0,P('AtRival')),'_wild')})
  (bind _ty2 {sf(f"(+ 86.0 {P('AimY')})",86.0,'_wild')})
  (bind _wk {pa('WGun',P('Weapon'))})
  (if (and (== _wk 1) (and {fx(12)} (< {FT} 0.14))) {spr('T_PocketHunter','(+ _hx 78.0)','(+ _hy 48.0)',16,16,160/176,0,4/176,.05,col('ff9a3c'))} {spr('T_PocketHunter','(+ _hx 82.0)','(+ _hy 52.0)',8,8,160/176,0,4/176,.05,col('fff6c8'))})
  (if (and {fx(11)} (and (> {FT} 0.18) (< {FT} 0.55)))
    (for _i (range 12)
      (bind _an (+ -1.2 (* 0.2 {fl('_i')})))
      (if (< (* 0.025 {fl('_i')}) (- {FT} 0.18)) {rect(f"(+ (- _tx2 16.0) (* 30.0 ({M}Cos` _an)))",f"(+ _ty2 (* 34.0 {sin('_an')}))",5,5,ecol(pa('WEl',P('Weapon'))))})))
  (if (and (== _wk 2) (and {fx(12)} (< {FT} 0.45))) (bind _ao (/ {FT} 0.45)) (`self.Arrow` ({M}Lerp` (+ _sh 84.0) _tx2 _ao) (+ ({M}Lerp` 126.0 _ty2 _ao) (* -16.0 {sin('(* 3.14 _ao)')})) 1.0))
  (if (and (== _wk 1) (and {fx(12)} (< {FT} 0.8)))
    (for _i (range 3)
      (bind _k (- (* 3.0 {FT}) (* 0.35 {fl('_i')})))
      (if (and (> _k 0.0) (< _k 1.0)) {rect(f"({M}Lerp` (+ _sh 74.0) _tx2 _k)",f"({M}Lerp` 129.0 _ty2 _k)",10,3,ecol(pa('WEl',P('Weapon'))))} {rect(f"({M}Lerp` (+ _sh 68.0) (- _tx2 6.0) _k)",f"({M}Lerp` 130.0 (+ _ty2 1.0) _k)",8,1,W_)})))
  (if {fx(13)} (`self.MoveFx` {P('CastEl')} 5 (+ _sh 46.0) 120.0 _tx2 _ty2 {FT}))
  (if (>= {P('BtlFx')} 1000)
    (bind _fo (>= {P('BtlFx')} 2000)) (bind _kd {mod(P('BtlFx'),10)}) (bind _ox (+ _sh 100.0))
    (`self.MoveFx` {mod(div(P('BtlFx'),10),10)} _kd {sf(278.0,'_ox','_fo')} {sf(86.0,122.0,'_fo')} {sf('_ox',278.0,'_fo')} {sf(122.0,86.0,'_fo')} {FT}))
  (if (or {fx(1)} {fx(14)}) (`self.HitStar` {sf(278.0,346.0,fx(1))} 86.0 {FT} {GO}))
  (if {fx(2)} (`self.HitStar` (+ _sh 100.0) 122.0 {FT} {GO}))
  (if {fx(15)} (`self.HitStar` (+ _sh 34.0) 124.0 {FT} {GO}))
  (if (and {fx(16)} (< {FT} 1.2))
    (for _i (range 12)
      (bind _k ({M}Fraction` (+ (* 1.2 {FT}) (* 0.37 {fl('_i')}))))
      {spr('T_PocketTiles',f"(+ (+ _sh 10.0) (* 11.0 {fl('_i')}))",'(- 160.0 (* 80.0 _k))',10,10,144/256,0,1/16,.5,col('9cffb0'))}))
  ; What the weapon catches with: closes in, shrinks away with a caught friend, or bursts apart
  (bind _ws (and _wild (== {P('HAct')} 0)))
  (bind _sty {sel(P('Weapon'),STY)}) (bind _wel {pa('WEl',P('Weapon'))})
  (if (and _ws (and (== {P('Phase')} 0) {fx(3)})) (`self.CatchFx` _sty _wel 278.0 88.0 ({M}Lerp` 62.0 36.0 ({M}FClamp` (* 1.6 {FT}) 0.0 1.0)) ({M}FClamp` (* 5.0 {FT}) 0.0 1.0) {FT}))
  (if (and _ws (and {fx(4)} (< {FT} 0.85))) (`self.CatchFx` _sty _wel 278.0 (+ 88.0 (* 34.0 {FT})) {mx(1.0,f'(- 36.0 (* 42.0 {FT}))')} 1.0 (+ 1.5 (* 2.0 {FT}))))
  (if (and _ws (and {fx(10)} (< {FT} 0.5))) (`self.CatchFx` _sty _wel 278.0 88.0 (+ 36.0 (* 110.0 {FT})) (- 1.0 (* 2.0 {FT})) (+ 1.5 {FT})))
  ; Spark flight and burst
  (if (and (not _ws) (and (== {P('Phase')} 0) {fx(3)}))
    (bind _k (* 1.8 {FT}))
    (if (< _k 1.0)
      (for _i (range 5)
        (bind _kk {mx(0.0,f'(- _k (* 0.05 {fl("_i")}))')})
        (bind _z (- 16.0 (* 2.5 {fl('_i')})))
        {spr('T_PocketTiles',f"(- ({M}Lerp` (+ _sh 120.0) (+ 278.0 {P('AimX')}) _kk) (* 0.5 _z))",f"(- (- ({M}Lerp` 150.0 (+ 84.0 {P('AimY')}) _kk) (* 30.0 {sin('(* 3.14 _kk)')})) (* 0.5 _z))",'_z','_z',144/256,0,1/16,.5)})
      (elif (< _k 2.0)
        (for _i (range 8)
          (bind _an (* 0.785 {fl('_i')}))
          {spr('T_PocketTiles',f"(+ (+ 272.0 {P('AimX')}) (* (* 34.0 (- _k 1.0)) ({M}Cos` _an)))",f"(+ (+ 78.0 {P('AimY')}) (* (* 34.0 (- _k 1.0)) {sin('_an')}))",12,12,144/256,0,1/16,.5,f"({M}MakeColor` 1.0 1.0 1.0 (- 2.0 _k))")}))))
  ; Name plates: every one has its name on top and its meter underneath
  (bind _dy {sf(17.0,0.0,f"(> {P('Duel')} 0)")})
  (bind _bh {sf('50.0',34.0,f"(> {P('Duel')} 0)")})
  (`self.Panel` 6.0 (+ 6.0 _dy) 146.0 _bh)
  (if (> {P('Duel')} 0)
    {box(6,1,146,21)}
    (bind _many {si(2,3,KIDW%(P('Duel'),P('Duel')))})
    (for _i (range 3)
      (if (< _i _many)
      (bind _gone (or (< _i {P('ShownI')}) (and (== _i {P('ShownI')}) (and {P('FoeGone')} (not {fx(8)})))))
      {mini(pa('RTeam',f"(+ (* 3 (- {P('Duel')} 1)) _i)"),0,"(+ 10.0 (* 28.0 "+fl('_i')+"))",-3.0,24,f"({M}SelectColor` {col('2a2630')} {W_} _gone)",fr=0)}
      (if _gone {rect("(+ 17.0 (* 28.0 "+fl('_i')+"))",11,10,2,col('ff5a6a'))})))
    {txt(cat(st(f"({M}Max` 0 (- (- _many {P('ShownI')}) {si(1,0,P('FoeGone'))}))"),'" left"'),102,8,GO)})
  {txt(name(P('FoeS')),16,'(+ 14.0 _dy)')} {rtxt(cat('"Lv "',st(P('FoeL'))),142,'(+ 14.0 _dy)',SOFT)}
  (if (> {pa('Dex',P('FoeS'))} 0) {rect(89,'(+ 12.0 _dy)',11,11,INK)} {rect(90,'(+ 13.0 _dy)',9,9,GO)} {rect(91,'(+ 17.0 _dy)',2,2,INK)} {rect(92,'(+ 18.0 _dy)',2,2,INK)} {rect(93,'(+ 17.0 _dy)',2,2,INK)} {rect(94,'(+ 16.0 _dy)',2,2,INK)} {rect(95,'(+ 15.0 _dy)',2,2,INK)} {rect(96,'(+ 14.0 _dy)',2,2,INK)})
  (bind _ff (/ {P('ShownFoe')} {fl(P('FoeMax'))}))
  {txt(q('HP'),16,'(+ 26.0 _dy)',SOFT)} {meterv(34,'(+ 27.0 _dy)',107,'_ff')}
  (if (> {P('Duel')} 0)
    {rect(12,57,134,1,EDGE)} {txt(pa('RName','(- '+P('Duel')+' 1)'),16,61,GO)}
    (if {HUMP} (bind _rf (/ {fl(P('ShownR'))} {mx(1.0,fl(P('RMax')))})) {meter(110,62,31,'_rf')}))
  (if {HUMP}
    {box(232,6,146,34)}
    (bind _hf (/ {fl(P('ShownH'))} {fl(HMAX())}))
    {txt(q('YOU'),242,14,GO)} {meter(266,15,76,'_hf')} {rtxt(st(P('ShownH')),368,14)}
    (bind _mf (/ {fl(P('HMP'))} {mx(1.0,fl(P('MMax')))}))
    {txt(q('MP'),242,26,CY)} {meter(266,27,76,'_mf',CY)} {rtxt(st(P('HMP')),368,26)})
  (if (not {P('OwnGone')})
    (bind _om {mhp(P('OwnS'),P('OwnL'))})
    (bind _of (/ {P('ShownOwn')} {fl('_om')}))
    {box(232,133,146,34)}
    {txt(P('OwnN'),242,141)} {rtxt(cat('"Lv "',st(P('OwnL'))),368,141,SOFT)}
    {txt(q('HP'),242,153,SOFT)} {meter(260,154,62,'_of')}
    {rtxt(cat(st(f"({M}Round` {P('ShownOwn')})"),'"/"',st('_om')),368,153)})
  {box(6,170,372,42)}
  (if (and (>= {P('Phase')} 1) (<= {P('Phase')} 2))
      {box(6,44,142,18)} {txt(ss('"^R Last attack: on"','"^R Last attack: off"',f"(== {P('MvOff')} 0)"),15,49,f"({M}SelectColor` {CY} {SOFT} (== {P('MvOff')} 0))")})
  (switch `int` {P('Phase')}
    (:`0` {txt(P('Line'),18,midy(P('Line'),57),WH,57,tr(f"(* 45.0 {P('QT')})"))})
    (:`1`
      (if (!= {P('Msg')} "") {txt(P('Msg'),18,midy(P('Msg'),29),WH,29)}
        (else {txt(ss('"What will you and"','"What will"',HUMP),18,177)} {txt(cat(P('OwnN'),'" do?"'),18,188)} {txt(q('^T: field notes'),18,199,SOFT)}))
      {menu(P('Cursor'))})
    (:`2`
      (bind _kn {nk(P('OwnL'))})
      (for _i (range 9) (`self.Text` {ss(move(P('OwnS'),'_i'),cat('"Lv "',st(sel('_i',SKL))),'(< _i _kn)')} (+ 24.0 (* 90.0 {fl(mod('_i',3))})) (+ 177.0 (* 11.0 {fl(div('_i',3))})) ({M}SelectColor` {GO} ({M}SelectColor` {WH} {DIM} (< _i _kn)) (== _i {P('Cursor')})) 99 999))
      {ptr(f"(+ 12.0 (* 90.0 {fl(mod(P('Cursor'),3))}))",f"(+ 177.0 (* 11.0 {fl(div(P('Cursor'),3))}))")}
      (bind _mv {mi(P('OwnS'),P('Cursor'))})
      {rect(286,177,1,28,SOFT)}
      (bind _vs {si(0,pa('Chart',f"(+ (* 10 {pa('Elem',P('OwnS'))}) {pa('Elem',P('FoeS'))})"),f"(or (== {P('Cursor')} 0) (== {pa('MoveP','_mv')} 0))")})
      {txt(ss('"No element"',cat(sel(pa('Elem',P('OwnS')),EL,'String'),sel('_vs',['',' strong',' weak'],'String')),f"(== {P('Cursor')} 0)"),292,177,f"({M}SelectColor` {col('6ee07a')} ({M}SelectColor` {col('ff7a7a')} {CY} (== _vs 2)) (== _vs 1))")}
      {txt(ss('"Status"',cat('"Pow "',st(pa('MoveP','_mv')),'" "',st(pa('MoveA','_mv')),'"%"'),f"(== {pa('MoveP','_mv')} 0)"),292,188)}
      {txt(sel(pa('MoveD','_mv'),['','Drains health','Power up','Guard','May stun'],'String'),292,199,SOFT)})
    (:`3`
      (if (== {P('HAct')} 0) {txt(q('Press ^E when the ring crosses the middle!  ^X to go back'),18,181.5)}
        {txt(cat(pa('WName',P('Weapon')),'": catches "',st(f"(* 2 {pa('WPow',P('Weapon'))})"),'"% better, does no harm"'),18,192.5,CY)}
        (else {txt(q('Press ^E when the ring crosses the middle!  ^X to go back'),18,187)}))
      {rect(273,79,10,10,BK)} {rect(274,80,8,8,W_)} {rect(276,82,4,4,BK)} {rect(277,83,2,2,W_)}
      (bind _ax (+ 278.0 {P('AimX')})) (bind _ay (+ 84.0 {P('AimY')}))
      (bind _hit (< (+ (* {P('AimX')} {P('AimX')}) (* {P('AimY')} {P('AimY')})) 1444.0))
      (bind _ac ({M}SelectColor` {col('ffe23c')} {col('ff3ea5')} _hit))
      {cross()})
    (:`4` (`self.DrawParty`))
    (:`5`
      (for _i (range 7)
        (bind _sl ({M}Max` 0 (- _i 1)))
        (`self.Text` {ss(pa('WName',P('Weapon')),ss(cat(pa('SpName','_sl'),'" "',st(pa('SpCost','_sl'))),'"- - -"',f"(> {pa('Spells','_sl')} 0)"),'(== _i 0)')} (+ 24.0 (* 122.0 {fl(div('_i',3))})) (+ 177.0 (* 11.0 {fl(mod('_i',3))})) ({M}SelectColor` {GO} {WH} (== _i {P('Cursor')})) 99 999))
      {ptr(f"(+ 12.0 (* 122.0 {fl(div(P('Cursor'),3))}))",f"(+ 177.0 (* 11.0 {fl(mod(P('Cursor'),3))}))")}
      {txt(P('Msg'),268,188,SOFT,17)})
    (:`6`
      (for _i (range 4)
        (`self.Text` {ss('"Switch weapon"',cat(sel('_i',ITEMS+['']  ,'String'),'" x"',st(pa('Bag',f'({M}Min` _i 2)'))),'(== _i 3)')} (+ 24.0 (* 118.0 {fl(mod('_i',2))})) (+ 180.0 (* 16.0 {fl(div('_i',2))})) ({M}SelectColor` {GO} ({M}SelectColor` {DIM} {WH} (or (and (< _i 3) (<= {pa('Bag',f'({M}Min` _i 2)')} 0)) (and (== _i 3) (and (> {P('Duel')} 0) (not {HUMP}))))) (== _i {P('Cursor')})) 99 999))
      {ptr(f"(+ 12.0 (* 118.0 {fl(mod(P('Cursor'),2))}))",f"(+ 180.0 (* 16.0 {fl(div(P('Cursor'),2))}))")}
      {rect(260,177,1,28,SOFT)}
      {txt(ss(sel(P('Cursor'),['Half health for your friend','Full health for your friend','Wakes a friend who is out cold','Does not use up your turn'],'String'),P('Msg'),f"(== {P('Msg')} \"\")"),267,182,SOFT,17)})
    (:`7`
      (bind _dtx {ss(sel(P('Cursor'),['The ring moves slower, so it is easier to aim.','Catches better, but the ring moves faster.','Two partners become one new beast for good.'],'String'),P('Msg'),f"(== {P('Msg')} \"\")")})
      {txt('_dtx',18,sf(181.5,177.0,f"(== {P('Msg')} \"\")"),WH,29)}
      {menu('3')}
      {box(196,109,182,61)}
      {rect(200,f"(+ 114.0 (* 17.0 {fl(P('Cursor'))}))",174,16,SEL)}
      (bind _wl (== {P('Duel')} 0)) (bind _ch (> {P('Charm')} 0))
      {txt(q('Spark'),216,118,f"({M}SelectColor` {GO} ({M}SelectColor` {WH} {DIM} _wl) (== {P('Cursor')} 0))")} {rtxt(ss('"Easy aim"','"Wild only"','_wl'),370,118,f"({M}SelectColor` {CY} {DIM} _wl)")}
      {txt(pa('WName',P('Weapon')),216,135,f"({M}SelectColor` {GO} ({M}SelectColor` {WH} {DIM} _wl) (== {P('Cursor')} 1))")} {rtxt(cat('"+"',st(f"(* 2 {pa('WPow',P('Weapon'))})"),'"%"'),370,135,f"({M}SelectColor` {CY} {DIM} _wl)")}
      {txt(q('Combine'),216,152,f"({M}SelectColor` {GO} ({M}SelectColor` {WH} {DIM} _ch) (== {P('Cursor')} 2))")} {rtxt(ss('"2 into 1"','"Needs charm"','_ch'),370,152,f"({M}SelectColor` {CY} {DIM} _ch)")}
      {ptr(204,f"(+ 118.0 (* 17.0 {fl(P('Cursor'))}))")})
    (:`8`
      (bind _swn ({AR}Array_Length` {P('OwnList')})) (bind _swpg (* 6 {div(P('Cursor'),6)}))
      (for _i (range 6)
        (bind _swk (+ _swpg _i))
        (if (< _swk _swn)
          (bind _swid {pa('OwnList','_swk')})
          (`self.Text` {pa('WName','_swid')} (+ 24.0 (* 122.0 {fl(div('_i',3))})) (+ 177.0 (* 11.0 {fl(mod('_i',3))})) ({M}SelectColor` {GO} ({M}SelectColor` {CY} {WH} (== _swid {P('Weapon')})) (== _swk {P('Cursor')})) 99 999)))
      {ptr(f"(+ 12.0 (* 122.0 {fl(div(mod(P('Cursor'),6),3))}))",f"(+ 177.0 (* 11.0 {fl(mod(P('Cursor'),3))}))")}
      {rect(262,177,1,28,SOFT)}
      (bind _swsel {pa('OwnList',P('Cursor'))})
      {txt(cat('"Catch +"',st(f"(* 2 {pa('WPow','_swsel')})"),'"%"'),268,177,CY)}
      {txt(cat('"Pow "',st(pa('WPow','_swsel')),'" "',st(pa('WAcc','_swsel')),'"%"'),268,188)}
      {txt(sel(pa('WEl','_swsel'),EL+['No element'],'String'),268,199,SOFT)}
      (if (> _swn 6) {rtxt(cat(st(f"(+ 1 {div(P('Cursor'),6)})"),'"/"',st(div('(+ _swn 5)',6))),372,199,GO)}))
    (:`9` (if (== {P('NotePg')} 1) (`self.DrawCard2` {P('Note')}) (else (`self.DrawCard` {P('Note')}))))))
'''
from gen_fix import end
CALL=re.compile(r'\(`(?:PlayerController\.\w+|AudioComponent\.Stop)` (?=[(_])')
def fix(t):
    p=0
    while (m:=CALL.search(t,p)):
        a=m.end(); b=end(t,a); e=end(t,m.start())-1
        t=t[:a]+t[b:e].lstrip()+(' ' if t[b:e].strip() else '')+':`self` '+t[a:b]+t[e:]; p=m.start()+1
    return t
def nest(t):
    # sibling (elif)(elif)(else) -> each branch nested as the last form of the one before
    while True:
        for m in re.finditer(r'\(elif ',t):
            b=end(t,m.start()); k=re.match(r'\s*(?=\((?:elif|else)\b)',t[b:])
            if k:
                a=b+k.end(); e=end(t,a); t=t[:b-1]+'\n'+t[a:e]+')'+t[e:]; break
        else: return t
PV=dict(KeyT='Array of Key Structure',KB='Array of Integer',KeyA='Array of Integer',KeyH='Array of String',KWait='Integer',KWT='Float',MvMem='Array of Integer',MvOff='Integer',**{k_:'Array of Integer' for k_ in NEST[:4]},NNick='Array of String',**{k_:'Integer' for k_ in ('EggW','EggS','EggC','EggH','EggP','KinR')},BPrev='Boolean',Phone='Boolean',**{k_:'Integer' for k_ in ('PSel','BJam','ShSort','ShFor','UpM','VizM','MBtn','FrI','FrS','SceneM','VoK','VoF','VoN','VoD')},**{k_:'Float' for k_ in ('VoX','VoY','VoU','VoV','VoT')},**{k_:'Array of Integer' for k_ in ('ShOrd','ShKey','Relic','FlDone','CWin','Jig','CDeck','CHand','OHand','ODeck','KMon','KHp','KEn','KEo','KSt','KNew','KGu','KCnt')},KQ='Array of String',**{k_:'Integer' for k_ in ('CNext','KEl','KTurn','KAtt','KRet','KBst','KSel','KHit','KWon')},**{k_:'Integer' for k_ in ('JigH','NotePg','CWho','CSc','OSc','CPh')},CT='Float',Und='Array of Integer',UndN='Array of Integer',SortS='Array of String',TMid='Float',WrenP='Integer',WrenT='Integer',WrenD='Integer',WrenW='Integer',TUp='Float',SaveN='Integer',SlotStep='Integer',SlotW='Integer',LoadOk='Boolean',SlotU='Array of Integer',SlotP='Array of Integer',SlotT='Array of String',SlotX='Array of String',TapX='Float',TapY='Float',TapN='Integer',Boul='Array of Integer',BoulI='Integer',SortK='Array of Integer',SortBy='Integer',TripA='Integer',TripFrom='String',TripTo='String',TripT='Float',TripN='Integer',TripHide='Boolean',TripFull='Boolean',TripSnd='AudioComponent Object Reference',PadSet='Integer',PadIn='Integer',PadK='Integer',PadBrand='Integer',PadSeen='Boolean',PadT='Float',PadName='String',TouchM='Integer',SaveBad='Boolean',RunLock='Boolean',TGrab='Array of Integer',TBig='Float',TCell='Float',TOn='Boolean',TStep='Boolean',TPulse='Boolean',RideKey='Boolean',TDir='Integer',TS='Float',TW='Float',TH='Float',TRep='Float',Btn='Array of Integer',BtnP='Array of Integer',TTest='Array of Float',Trial='Array of Integer',RideC='Array of Integer',PG='Array of Integer',PH='Array of Integer',PKind='Integer',PPad='Integer',PFl='Float',NoteO='Integer',Best='Integer',Knock='Boolean',PNick='Array of String',SNick='Array of String',QNick='Array of String',PlayerN='String',Typed='String',OwnN='String',NameT='Integer',Opening='Integer',Extra='Integer',TeamO='Integer',VizF='Array of Float (single-precision)',VizB='Array of Float',VizP='Array of Float',VizC='Array of Float',Charm='Integer',PairF='Integer',PairA='Integer',PairB='Integer',Bag='Array of Integer',OwnList='Array of Integer',NF='Array of Integer',GOld='Array of Integer',GNew='Array of Integer',GMix='Array of Integer',Chart='Array of Integer',Spec='Array of Integer',CmbA='Array of Integer',CmbB='Array of Integer',Jam='Integer',JamK='Integer',JamT='Float',Link='String',LinkW='UserWidget Object Reference',HintN='Integer',Arm='Integer',GT='Float',GBack='Integer',ShownI='Integer',WanI='Integer',WanX='Integer',WanY='Integer',WanT='Float',WanC='Float',DoorHold='Boolean',AmbI='Integer',AmbD='Integer',AmbX='Integer',AmbY='Integer',AmbLast='Integer',AmbT='Float',Trap='Boolean',Story='Integer',SLn='Integer',SEnd='Integer',CardT='Float',GoalT='Float',TimeMin='Float',DayN='Integer',Season='Integer',Night='Float',Warm='Float',SeasonT='Float',SkyR='Float',**{a:'Array of Integer' for a in ('OwnW','Spells','Homes','Trophies','Found','QH','QR','Rides','Ruins','Beat','PZ','NHere','SkillT')},**{k:('Array of String' if isinstance(x[0],str) else 'Array of Integer') for k,x in TAB.items() if k!="VizF"},**{a:'Boolean' for a in ('Afloat','PDone','Hint','Fly','GuardO','GuardF','StunO','StunF')},RepT='Float',**{a:'Integer' for a in ('Treats','Calm','Part','Paint_','Tune','Ride','PN','PB','PZId','PLast','Moves','Fare','MapFrom','FMove','BuffO','BuffF','Coins','Weapon','HMP','HHP','MMax','Won7','Badges','Slot','Pending','Shop','Duel','FoeI','RHP','RMax','HAct','Chosen','CastEl','ShownH','ShownR','Call')},AtRival='Boolean',Area='Integer',WarpT='Float',**{a:'Array of Integer' for a in REST[:4]},GC='Integer',GR='Integer',Page='Integer',PickSide='Integer',Standing='Integer',Msg='String',Look='Array of Integer',StyleN='Array of String',StyleC='Array of Integer',StyleO='Array of Integer',NewStart='Boolean',NeedLook='Boolean',Turn_='Integer',Note='Integer',Mode='Integer',Sub='Integer',Phase='Integer',NextPhase='Integer',Cursor='Integer',Picked='Integer',NavX='Integer',NavY='Integer',Held='Integer',PX='Integer',PY='Integer',FX='Integer',FY='Integer',AX='Integer',AY='Integer',BX='Integer',BY='Integer',Dir='Integer',ADir='Integer',Flip='Integer',Grace='Integer',Region='Integer',Kinds='Integer',Lead='Integer',FoeS='Integer',FoeL='Integer',FoeHP='Integer',FoeMax='Integer',Arena='Integer',QI='Integer',BtlFx='Integer',OwnS='Integer',OwnL='Integer',TalkTo='Integer',
 Ok='Boolean',Back='Boolean',MenuKey='Boolean',Run='Boolean',Moving='Boolean',HasSave='Boolean',Confirming='Boolean',FoeGone='Boolean',OwnGone='Boolean',Won='Boolean',Forced='Boolean',
 SplT='Float',SplN='Integer',Clock='Float',MoveT='Float',FxT='Float',RegionT='Float',ShownFoe='Float',ShownOwn='Float',TgtFoe='Float',TgtOwn='Float',QT='Float',FadeT='Float',Roll='Float',AimT='Float',AimX='Float',AimY='Float',Aimed='Float',Volume='Float',
 Sol='String',Line='String',Under='String',Music='AudioComponent Object Reference',**{a:'Array of Integer' for a in ('PSpecies','PLevel','PXP','PHP','Dex','QFoe','QOwn','QSp','QLv','QFx')},QText='Array of String',Names='Array of String',MoveN='Array of String',**{a:'Array of Integer' for a in ('Elem','HPB','HPG','Spd','Atk','Rate','Evo','EvoLv','MSet','Home','ZoneA','ZoneN','MoveP','MoveA','MoveD')})
meta={'BP_PocketPawn':dict(vars=PV,defaults={'Volume':'0.8'}),'BP_PocketHUD':dict(vars={'UpOn':'Boolean','UpK':'Integer','UpNew':'MaterialInstanceDynamic Object Reference','UpTex':'Array of Texture2D Object Reference','UpTint':'Array of LinearColor Structure','UpKey':'Array of Integer','UpMat':'Array of MaterialInstanceDynamic Object Reference',**{k:'Float' for k in('S','VW','VH','Ox','Oy','TextSize','Shade')},**{'C'+n:'LinearColor Structure' for n in ('Ink','Pan','Acc','Hi','Soft','Text','Row','Sel','Edge','Dim','Alt')}},defaults={'TextSize':'1.0'}),'BP_PocketSave':dict(vars={k:PV[k] for k in FIELDS},defaults={'Volume':'0.8'})}
for k,t in D.items():
    t=nest(fix(re.sub(r'(?m)^\s*;.*$','',t))).strip()+'\n'; t=re.sub(r'"[^"\n]*"',lambda m: m.group(0) if '/Game/' in m.group(0) else bk(m.group(0)),t); open(k+'.dsl','w').write(t); meta[k]['fns']=re.findall(r'^\(fn `(\w+)`',t,re.M); print(k,len(t),'balance',t.count('(')-t.count(')'))
json.dump(meta,open('pocket/meta.json','w'))
