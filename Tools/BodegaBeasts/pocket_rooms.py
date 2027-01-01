"""Bodega Beasts: a room behind every door (areas 26-31), the people in them, and the town gates."""
import json,random,math,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
src=open('pocket_world.py').read(); hsrc=open('pocket_heights.py').read(); cut=lambda a,b,s=src:s[s.index(a):s.index(b)]
D='pocket/'; W,H=64,48; import zlib,struct
exec(cut('def png(','# -----')); exec(cut("F='''","fo=Im(")); exec(cut('def paint(t)','# ======',hsrc))
A_="""Come in, come in! Shoes off, please. The floor is new.|We moved here for the quiet. Then the neighbors bought a drum kit.|Dinner is at six. If you are hungry, we can always add a plate.|That hat on the hook was my grandfather's. He won three dojos in it.|You found the only house on this street with a working radiator.|I fix radios. This one only plays the weather, but it plays it well.|I used to be a hunter too. My knees retired before I did.|The secret to good soup is patience. And a very big pot.|Every photo on that wall has a story. Every story has a goat in it.|My sister runs a stall in the next town. Tell her I still have her ladder.|I paint signs for a living. If you can read it, I probably made it.|We leave the porch light on for anybody walking home late.|This couch has seen four generations and one very large beast.|I teach at the school. Yes, the beasts attend too. They are better behaved.|The roof leaks a little, so we named the bucket. His name is Bucket.|You look like somebody who walks a lot. Sit a minute.|My garden won second prize. First prize went to a beast. No hard feelings.|Goldspire offered us money for this house. I offered them the door.|An officer asked if our beast had papers. She ate the papers.|I sew jackets. A good one lasts longer than the person in it.|I drive the night bus. You would not believe who rides at two in the morning.|We are saving up for a moped. Slowly. In a jar.|My cousin says the ruins move at night. My cousin also says he can cook.|Trophies are nice. A clean kitchen is nicer.|Heard you on the radio! Well, somebody like you.|If you meet a beast with purple ears, tell her dinner is ready.|I play upright bass. The neighbors play the wall, with a broom.|The walk to the next town is pretty in the fall. Bring a sweater.|This is my reading chair. That is my other reading chair.|They say two beasts who trust each other can grow into one. Imagine that.|I baked too much. That is not a problem. That is a plan.|My father built this table without a single nail. It wobbles.|I run the lost and found. You have not lost a left boot, have you?|The dojo master buys bread from me. Even legends need toast.|We keep one chair empty, for guests. Today that is you.|I am writing a song about this street. So far it is mostly humming.|Careful, wet paint. The wall was yellow yesterday.|I collect maps. None of them agree with each other.|My knees say rain. The radio says sun. Trust the knees.|I deliver mail to ten towns. The roads are open again, thank goodness.|You need three trophies before the realty office takes you seriously. Ask me how I know.|That clock has been wrong for years. We are used to it.|I cut hair on weekends. No, I would not change a thing. Maybe the sides.|The beasts sing before a storm. We close the shutters when they stop.|There is a chest hidden on every road between the towns. I have found one. One.|I mend nets in the winter and stories in the summer.|A wristband like yours talked to my beast once. They have not stopped since.|We painted the nursery twice. Twins!|My mother swept these steps, and her mother too. Now I have a machine.|I like a window that faces the road. You see everybody twice.|The baker, the barber and the bus driver all live here. All three are me.|If it is broken, bring it. If it is not broken, bring it anyway.|I coach the hoops team. Average height: four feet.|We came for a week. That was eleven years ago.|Somebody has to feed the pigeons. They made a schedule.|You are always welcome in this house. That is the whole rule.""".split('|')
B_="""We have been married thirty years. I have won two arguments.|I am only visiting. I have been visiting since spring.|Shh, the baby just fell asleep.|I am looking for my glasses. Please do not tell me they are on my head.|I practice my trumpet at noon, so be glad it is not noon.|I am learning to cook. The smoke is part of it.|I do the dishes, and somebody else gets the credit.|My beast is out back, pretending to be a bush.|I walked here from the last town. Never again. Beautiful, though.|I water the plants. One of them waters me back.|The crossword wants a word for brave. I put down hunter.|I am between jobs. It is a very comfortable place to be.|Some days I dance in here. The floor is already warm.|The hot water takes four minutes. You learn a lot in four minutes.|Have you eaten? You look like you have not eaten.|I pressed a flower from every road. This one bit me.|I sold my car and bought good shoes. No regrets.|The radio said there is a champion in town. Is that you?|I am the one who shovels the snow. Remember that in winter.|I just finished a double shift. This is me standing up asleep.|You cannot rush a stew, a braid or a beast.|My dream is a boat. My budget is a bathtub.|We trade recipes with the family next door. They are losing.|I keep the spare key under... never mind.|I told the Bureau the noise was me sneezing. In rhythm.|Water beats fire, fire melts frost, and I beat everyone at cards.""".split('|')
C_="""I am going to be a hunter! Mom says after homework.|Is that a real wristband? Does it do cartoons?|My beast is imaginary. He is winning.|I can hold my breath for a whole song!|I am not hiding. You just found me by accident.|When I grow up I want to be tall.|I named my shoes. Left and Lefter.|Did you really go into a cave? With spiders?|I lost a tooth and found it again!|I drew you. You are the one with nine fingers.|Bet you cannot catch me!|Do beasts have birthdays? Every day? I knew it.|I am allowed one cookie. This is cookie one. Again.|I saw a beast glow! Then there was one where there were two!|Grandma says I run like the wind. The wind breaks fewer lamps.|My favorite element is all of them.""".split('|')
HC="""My beast sneezed so hard that it rolled down a hill.|Just a check-up. For me, not for the beast.|We lost at the dojo. We will be back. After a nap.|They gave my beast a sticker. Now I want a sticker.|I always feel better just walking in here.|He ate a sock. Then the other sock.|The nurse here has magic hands and a loud radio.|First time in this town. The beds are free!|I am only here for the snack table.|She is fine. She just likes the attention.|We walked the whole road. My feet need a hero.|Do not worry. Everybody in here goes home smiling.""".split('|')
SC="""I am just looking. For the third time this week.|Too heavy. Too shiny. Too expensive. Perfect.|My aunt says a good weapon picks you. This one keeps falling on me.|Weapons are for the dojos. In the wild, they only help you catch.|I am saving up. I have enough for the handle.|Is this the line? Am I the line?|That bow behind the counter has my name on it. I wrote it there.|I came in for the fan. It is hot out.|Do they gift wrap hammers?|I trade in my old one every spring.""".split('|')
IC="""Do you have the tea that wakes a fainted friend? I may have been careless.|I buy one plate for me and one plate for my beast. He eats both.|Stock up before a cave. Trust me. TRUST me.|The ginger brew keeps wild ones away. My sister-in-law too.|I came in for one thing. That was forty minutes ago.|Treats first, spark second. That is the whole secret.""".split('|')
GC="""She purrs like a beast, does she not? The moped, I mean.|You need three trophies to buy a ride here. Insurance reasons.|One day I will own the plane. Today I own the keychain.|I am waiting for my brakes. I am also waiting for my nerve.|Red ones go faster. That is science.|The boat is a bit far from the water, if you ask me.|I only came in to smell the tires.|My bicycle is in the back. It is very sick.""".split('|')
items=json.load(open('pocket/town_items.json')); T0=json.load(open('pocket/tables_before_routes.json')); SOL=T0['SolT']
OPEN=[]; DOORS=[]                                              # (area, door tiles, y, kind, tag)
DOORS+=[(0,(27,),39,'home','Marrow'),(0,(39,),39,'home','Blue')]
import re
c=open('pocket_city.py').read(); ns={}
for n in ('BR','DOOR','ROW'): exec(re.search(r'(?m)^%s=.*$'%n,c).group(0),ns)
for s,(x,y) in enumerate(ns['ROW']):
    q=random.Random(s*31+5); q.choices(range(8),(5,4,4,3,2,2,2,1)); q.choice(ns['DOOR']); flip=q.random()<.5; tx=x+(2 if flip else 0)
    if (x,y)==(46,6): continue
    if SOL[1][(y+5)*64+tx]!='.': OPEN.append((tx,y+5))
    DOORS.append((1,(tx,),y+4,'home','City'))
for i,l in enumerate(items):
    for n,x,yb,w,p in l:
        if n in('home','heal','gun','blade','rides'): DOORS.append((5+i,(x+2,x+3),yb,n,i))
_seen=set()                                                     # the first home of every town becomes an item shop
for k_,d_ in enumerate(DOORS):
    if d_[0]>=5 and d_[3]=='home' and d_[0] not in _seen: _seen.add(d_[0]); DOORS[k_]=(*d_[:3],'item',d_[4])
assert len(_seen)==10
HQ=len(DOORS); assert HQ==86
for k_ in range(6): DOORS.append((3,(),0,'hq',k_))               # floors 2-4 of Goldspire Tower, then of the Bureau Annex
# Lotus Heights: the ride shop and six family homes (added last, so earlier rooms keep their places)
DOORS.append((2,(5,6),21,'rides','Lotus'))
for x_,y_ in((3,10),(13,17),(43,17),(53,17),(43,10),(43,3)): DOORS.append((2,(x_+2,x_+3),y_+3,'home','Lotus'))
# Estates (pocket_sites.py): a realty office and a home for sale in every dojo town, and as many family homes as there is room for
EST=json.load(open(D+'estates.json')); FIRST=len(DOORS); assert FIRST==99
for k_ in ('own','keys','home'):
    for a_,x_,yb_,kind_,tag_ in EST:
        if kind_==k_ and len(DOORS)<128: DOORS.append((a_,(x_+2,x_+3),yb_,kind_,tag_))
KC=['I want a place with a big window. My Beastkin likes to watch rain.','Three trophies first, then they hand you the keys. Fair enough.','We grew up on this street. Now we get to stay on it.','They showed me four homes. I liked the smell of the second one.',
    'Folks here own their own blocks. That is how you keep Goldspire out.','One day I want a shelf just for trophies.']
AREA=lambda r:4 if r>=112 else 26+r//16                         # the eighth sheet takes the place of the old dojo rooms
HOMES=sum(d[3]=='home' for d in DOORS); print('rooms',len(DOORS),'homes',HOMES); assert len(DOORS)<=128
WALL=[('e8c8a8','c49870'),('c8dcc8','8cb494'),('d8c8e8','a48cc4'),('f0d8b0','d0a868'),('c4d8ec','88a8cc'),('f0c8cc','cc8c98'),('e0e0cc','aeae88'),('d0b8a0','9c7c60')]
FLOOR=[('c08c5c','b88454','a87848'),('b47c54','ac744c','985f3c'),('d8b080','d0a878','bc9464'),('a88468','a07c60','8c6a50'),('c8a0a0','c09898','ac8484'),('9cb0a8','94a8a0','809690')]
FAB=[('b83c5c','e8647c','ffa8b0'),('2c78a8','4ca8d8','a0e0f8'),('a86c1c','e8a438','ffe08c'),('3a7a4a','5cb46c','a8e8a8'),('5a3a8a','8a64c4','c4a8f4'),('30344c','586080','9ca8c8')]
def room(r):
    a,tiles,yb,kind,tag=DOORS[r]; q=random.Random(r*53+9); im=Im(256,192); box,frame,text=paint(im); K='241c3c'
    g=[list('#'*16) for _ in range(3)]+[list('#'+'.'*14+'#') for _ in range(8)]+[list('#######>>#######')]; SP=[]; P=[]
    wall,trim=q.choice(WALL); fa,fb,fl=q.choice(FLOOR); f1,f2=q.sample(FAB,2)
    if kind=='hq': wall,trim,fa,fb,fl=('2c2844','e8b83c','4a4668','443f60','36324e') if tag<3 else ('c4ccc0','4a7a58','8c9890','848f88','6c7870')
    if kind=='item': wall,trim,fa,fb,fl='f4e0b8','38a088','d8b48c','d0a880','b08860'
    if kind=='heal': wall,trim,fa,fb,fl='f4e8ec','e0708c','e8eef4','dce4ee','c4d0e0'
    if kind in('gun','blade'): wall,trim=('4a4468','d8a83a') if kind=='gun' else ('5a4438','c88a4c'); fa,fb,fl='8a7466','826c5e','6c584c'
    if kind=='keys': wall,trim,fa,fb,fl='d8ecdc','c89a2c','d0b890','c8ae84','a88c64'
    if kind=='rides': wall,trim,fa,fb,fl='c8ccd4','e07a2c','8c909c','848894','6c707c'
    for y in range(192):
        for x in range(256):
            if y<48: k=K if y in(0,47) else trim if y>=41 else wall
            elif kind in('home','own','gun','blade'): k=fl if y%8==0 or (x+(y//8%2)*24)%48==0 else fa if (y//8)%2 else fb
            else: k=fl if x%16==0 or y%16==0 else fa if (x//16+y//16)%2 else fb
            if kind=='home' and y<41 and x%16<2 and r%3==0: k=trim
            if x<14 or x>241 or (y>178 and not 110<=x<146): k='1a1433' if x<12 or x>243 or y>180 else K
            im.set(x,y,hx(k))
    def sh(x0,y0,x1,y1):
        for y in range(y0,y1):
            for x in range(x0,x1): i=(y*im.w+x)*4; im.p[i:i+3]=bytes(int(v*.72) for v in im.p[i:i+3])
    def block(x,y,w=1,h=1,i=None):
        for n in range(h):
            for m in range(w):
                g[y+n][x+m]='#' if i is None else '@'
                if i is not None: SP.append((x+m,y+n,i))
    free=lambda x,y,w,h:all(1<=x+m<=14 and 3<=y+n<=10 and g[y+n][x+m]=='.' and not(x+m in(7,8) and y+n>=8) for m in range(w) for n in range(h))
    def bed(x,y,f):
        X,Y=x*16,y*16; sh(X+2,Y+30,X+32,Y+34); frame(X,Y-6,X+31,Y+31,'7a4c34','b07c54'); box(X+2,Y+2,X+29,Y+29,'fff8f0'); frame(X+4,Y+3,X+15,Y+11,'ffffff'); frame(X+16,Y+3,X+27,Y+11,'ffffff'); box(X+2,Y+13,X+29,Y+29,f[1]); box(X+2,Y+13,X+29,Y+16,f[2]); box(X+2,Y+27,X+29,Y+29,f[0]); block(x,y,2,2)
    def sofa(x,y,f):
        X,Y=x*16,y*16; sh(X+1,Y+14,X+48,Y+18); frame(X,Y-7,X+47,Y+15,f[0],f[1]); box(X+6,Y+2,X+41,Y+10,f[1]); box(X+6,Y+2,X+41,Y+4,f[2]); box(X+23,Y+2,X+24,Y+10,f[0]); box(X+1,Y,X+5,Y+14,f[1]); box(X+42,Y,X+46,Y+14,f[1]); block(x,y,3,1)
    def table(x,y):
        X,Y=x*16,y*16; sh(X+2,Y+13,X+32,Y+17); frame(X,Y-3,X+31,Y+10,'9c6440','c89468'); box(X+2,Y+10,X+5,Y+15,'5e3a28'); box(X+26,Y+10,X+29,Y+15,'5e3a28'); frame(X+6,Y-1,X+13,Y+5,'fff8f0'); box(X+18,Y-4,X+23,Y+4,f2[1]); box(X+19,Y-7,X+22,Y-4,'5cb46c'); block(x,y,2,1)
    def shelf(x,y=3,w=2):
        X,Y=x*16,y*16; h_=random.Random(r*7+x); frame(X,Y-26,X+w*16-1,Y+14,'6a4430','946040')
        for n in range(3):
            box(X+2,Y-23+n*12,X+w*16-3,Y-13+n*12,'3a2430'); b=X+3
            while b<X+w*16-6: k=h_.choice(FAB)[1]; e=h_.randint(3,5); box(b,Y-21+n*12+h_.randint(0,2),b+e-1,Y-13+n*12,k); b+=e
        block(x,y,w,1)
    def plant(x,y):
        X,Y=x*16,y*16; frame(X+3,Y+4,X+13,Y+15,'b0583c','dc8458')
        for m,n in((8,-6),(4,-2),(12,-2),(8,1),(5,-7),(11,-7)): box(X+m-3,Y+n-2,X+m+3,Y+n+3,'2e7a48'); box(X+m-2,Y+n-2,X+m+1,Y+n,'6cc874')
        block(x,y)
    def kitchen(x,w):
        X=x*16; frame(X,40,X+w*16-1,63,'d8dce4','ffffff'); box(X+1,40,X+w*16-2,46,'8a94a4'); [box(X+n*16+3,50,X+n*16+13,60,'c0c8d4') for n in range(w)]
        frame(X+2,24,X+14,40,'c4ccd8'); [box(X+17+m*5,41,X+20+m*5,44,'e0503c' if m%2 else '3a3448') for m in range(3)]; frame(X+18,30,X+30,40,'5a6478','8a94a4'); block(x,3,w,1)
        frame(X+w*16,18,X+w*16+15,63,'e8ecf0','ffffff'); box(X+w*16+11,28,X+w*16+13,36,'8a94a4'); box(X+w*16+2,40,X+w*16+14,41,'9aa4b4'); block(x+w,3)
    def tv(x,y=3):
        X,Y=x*16,y*16; frame(X,Y+3,X+31,Y+15,'5e3a28','8a5a40'); frame(X+4,Y-15,X+28,Y+3,'2a2438'); box(X+6,Y-13,X+21,Y+1,'7ae0f0'); box(X+6,Y-5,X+21,Y+1,'5cb46c'); box(X+12,Y-10,X+16,Y-5,'ffd65a'); box(X+23,Y-12,X+26,Y-10,'e0503c'); box(X+10,Y-21,X+11,Y-15,'8a94a4'); box(X+20,Y-21,X+21,Y-15,'8a94a4'); block(x,y,2,1)
    def rug(x,y,w,h,f):
        X,Y=x*16,y*16; box(X,Y,X+w*16,Y+h*16,f[0]); box(X+2,Y+2,X+w*16-2,Y+h*16-2,f[1]); box(X+6,Y+6,X+w*16-6,Y+h*16-6,f[2]); box(X+9,Y+9,X+w*16-9,Y+h*16-9,f[1])
    def window(X): frame(X,9,X+28,34,'8fd4ec','d4f4ff'); box(X+13,9,X+15,34,'fff8ec'); box(X,21,X+28,23,'fff8ec'); box(X-3,7,X+4,36,f1[1]); box(X+24,7,X+31,36,f1[1])
    def art_(X,c_):
        frame(X,12,X+22,30,'fff4dc'); box(X+3,15,X+19,27,c_[2]); box(X+3,22,X+19,27,c_[0]); box(X+11,16,X+15,20,'ffe070')
    def disc_(cx,cy,k): box(cx-2,cy-3,cx+2,cy+2,k); box(cx-3,cy-2,cx+3,cy+1,k); box(cx-1,cy-2,cx,cy-1,'ffffff')
    if kind=='home':
        L=q.randrange(4); m=q.random()<.5
        if L==0: rug(5,6,6,2,f2); kitchen(1,3); bed(12,4,f1); tv(6); sofa(6,8 if 0 else 6,f2) if 0 else None; table(2,7); plant(14,10); window(104 if 0 else 160); shelf(9)
        if L==1: rug(9,6,5,3,f2); bed(1,4,f1); shelf(4); kitchen(9,3); sofa(10,6,f2); table(3,8); plant(1,10); window(100)
        if L==2: rug(4,5,4,3,f1); tv(5); sofa(4,8,f2) if free(4,8,3,1) else None; shelf(1); bed(12,6,f1); kitchen(9,3); plant(1,10); table(11,9); art_(116,f2)
        if L==3: rug(6,5,4,3,f2); shelf(1,w=3); bed(1,6,f1); table(11,7); tv(10); plant(5,3); plant(14,3); window(112); sofa(11,9,f1) if free(11,9,3,1) else None
    elif kind=='own':
        m=tag%3; bx,sx=((12,1),(1,11),(12,5))[m]; rug(5,6,5,3,f2); bed(bx,4,f1); [SP.append((bx+u,4+v,18)) for u in(0,1) for v in(0,1)]
        X=sx*16; frame(X,14,X+47,62,'5e3a28','946040')
        for n in range(3):
            box(X+3,18+n*14,X+44,28+n*14,'2a1c28')
            for u in range(4): box(X+6+u*10,20+n*14,X+11+u*10,24+n*14,('ffd65a','e8f0fc','ffb468')[(u+n)%3]); box(X+8+u*10,24+n*14,X+9+u*10,27+n*14,'b8862c')
        block(sx,3,3,1); [SP.append((sx+u,3,19)) for u in range(3)]
        if m==0: kitchen(5,3); tv(10); sofa(5,9,f2) if 0 else None; table(2,7); plant(1,10); plant(14,10)
        if m==1: kitchen(5,3); table(11,7); plant(14,10); plant(4,3); plant(1,10)
        if m==2: kitchen(1,2); tv(9); table(2,8); plant(1,10); plant(14,10)
        for y_ in range(3,11):
            for x_ in range(16):
                if any(p[0]==x_ and p[1]==y_ for p in SP): g[y_][x_]='@'
    elif kind=='hq':
        gold=tag<3; fl_=tag%3; ac,al=('e8b83c','ffe08a') if gold else ('4a9a68','a8f0b8'); b0=600+5*(tag//3)
        lab=('GOLDSPIRE  FLOOR %d' if gold else 'BUREAU  LEVEL %d')%(fl_+2); w=len(lab)*3
        frame(128-w-6,5,128+w+6,19,'140f28'); text(lab,128-w,9,al)
        def desk(x,y):
            X,Y=x*16,y*16; sh(X+2,Y+14,X+32,Y+18); frame(X,Y-4,X+31,Y+13,'3a3450' if gold else '5c6c64','6a6090' if gold else '9cb0a4'); frame(X+9,Y-14,X+22,Y-3,'1c1830'); box(X+11,Y-12,X+20,Y-5,al); block(x,y,2,1)
        def cab(x):
            X=x*16; frame(X,26,X+15,62,'8a94a4','c4ccd8'); [box(X+3,31+n*10,X+12,37+n*10,'6c7684') or box(X+6,33+n*10,X+9,34+n*10,ac) for n in range(3)]; block(x,3)
        if fl_<2:
            # the console that runs this floor, and the way up behind it
            frame(56,30,103,62,'1c1830','4a4470'); [box(60+n*8,34,65+n*8,39,(ac,'ff5a7a','5ae0ea')[(n+tag)%3]) for n in range(5)]; box(60,43,99,49,'0c0a18'); [box(62+n*6,45,64+n*6,47,al) for n in range(6)]; frame(56,54,103,63,ac,al); block(3,3,4,1); [SP.append((x,3,b0+1+2*fl_)) for x in(4,5)]; g[3][4]=g[3][5]='@'
            frame(162,22,189,63,'140f28',ac); box(166,26,185,63,'2c2844' if gold else '3c5044'); [box(166,58-n*7,185,61-n*7,('6a6090','8a80b8')[n%2] if gold else ('6c8478','94aca0')[n%2]) for n in range(5)]; box(172,29,179,32,al); block(10,3,2,1); [SP.append((x,3,b0+2+2*fl_)) for x in(10,11)]; g[3][10]=g[3][11]='@'
            for x,y in(((1,6),(4,6),(10,6),(13,6),(1,9),(13,9)) if fl_==0 else ((2,7),(12,7),(2,10) if 0 else (4,9),(10,9))): desk(x,y)
            for x in (1,2,14) if fl_==0 else (1,13,14): cab(x)
        else:
            for n in range(5): frame(16+n*46,22,54+n*46,40,'1c2450','4a5ca0'); [box(18+n*46+m*6,30-(m*7+n*5)%7,21+n*46+m*6,39,'0c1230') or box(19+n*46+m*6,33,19+n*46+m*6,33,'ffe08a') for m in range(5)]
            rug(5,6,6,4,('6a4a10','a87820','e8b83c') if gold else ('1c4430','2c6c48','5cb47c')); X=80; sh(82,62,178,66); frame(96,50,160,66,'5e3a28','946040') if 0 else None
            for x in (1,14): plant(x,4); plant(x,10)
            for x in (2,12): desk(x,8)
            frame(18,48,45,63,ac,al); [box(22+n*8,51,26+n*8,58,'fff4c0') for n in range(3)]; block(1,3,2,1)
    else:
        X=80; lab={'item':'ITEM SHOP','heal':'HEAL HOUSE','gun':'VOLT BOLT','blade':'IRON PETAL','rides':'DETH MOTORS','keys':'KEY REALTY'}[kind]; w=len(lab)*3
        frame(128-w-6,5,128+w+6,19,'2a2248'); text(lab,128-w,9,'ffe08a')
        c1,c2=('ffffff','f0a8b8') if kind=='heal' else ('9c6440','c89468') if kind!='rides' else ('e07a2c','ffb468')
        sh(82,94,178,99); frame(80,72,176,95,c1,c2); box(82,76,174,79,'e0708c' if kind=='heal' else '5e3a28'); sid={'item':620,'heal':30,'gun':7,'blade':6,'rides':31,'keys':9}[kind]
        for x in range(5,11): block(x,5,1,1,sid)
        frame(146,60,164,74,'c4ccd8','ffffff'); box(149,63,161,69,'3a4a3a' if kind!='heal' else '7ae0f0')
        for x in (5,10): g[4][x]='#'
        for x in range(6,10): g[4][x]='#'; g[3][x]='#'
        P.append((8,4,'staff',None))
        if kind=='heal':
            for x,y in ((1,3),(3,3),(11,3),(13,3)):
                X_,Y_=x*16+4,y*16; frame(X_,Y_-2,X_+24,Y_+30,'c4ccd8','ffffff'); box(X_+2,Y_+2,X_+22,Y_+28,'ffffff'); box(X_+2,Y_+12,X_+22,Y_+28,('8ad4c4','f4b8c8')[x%4==3]); frame(X_+5,Y_+2,X_+19,Y_+10,'f4f8ff'); block(x,3,2,2)
            [box(56+m,24+n,58+m,26+n,'e0506a') for m in range(-4,5,2) for n in range(-4,5,2) if abs(m)<2 or abs(n)<2]; plant(1,10); plant(14,10); rug(5,7,6,1,FAB[0])
            for x in (1,2,13,14): X_=x*16; frame(X_+1,122,X_+15,136,'4ca8d8','a0e0f8'); block(x,7)
        elif kind=='item':
            for x in (1,2,3,12,13,14):
                X_=x*16; frame(X_,14,X_+15,62,'6a4430','a87850')
                for n in range(3): box(X_+2,18+n*14,X_+13,28+n*14,'3a2430'); [frame(X_+2+m*4,21+n*14,X_+5+m*4,28+n*14,('e0506a','4ca8d8','ffd65a','5cb46c','ff8ac8')[(x+n+m)%5]) for m in range(3)]
                block(x,3)
            for x in (2,11):
                X_=x*16; sh(X_+2,126,X_+48,131); frame(X_,106,X_+47,127,'2c7868','48b89c'); [disc_(X_+8+n*8,108,('e0506a','ffd65a','8ad85c','ff9a4a','c08cff')[n]) for n in range(5)]; block(x,7,3,1)
            plant(1,10); plant(14,10); rug(5,6,6,1,FAB[1])
        elif kind=='keys':
            # listings pinned to the wall, a model of the town and two waiting chairs
            for n,X_ in enumerate((18,44,186,212)):
                frame(X_,8,X_+20,36,'8a5a3a','fff8e8'); c_=FAB[n%5]; box(X_+4,18,X_+17,28,c_[2]); [box(X_+4+u,17-u,X_+17-u,18-u,c_[0]) for u in range(5)]; box(X_+9,23,X_+12,28,c_[0]); box(X_+4,31,X_+17,32,'a89880')
            X_=32; sh(34,126,80,131); frame(32,106,79,127,'6a4430','a87850'); box(35,108,77,117,'8cdcae'); [(box(38+n*10,108-n%2*2,44+n*10,113,FAB[n][1]),box(38+n*10,106-n%2*2,44+n*10,108,FAB[n][0])) for n in range(4)]; block(2,7,3,1)
            for x in (12,13): X_=x*16; frame(X_+1,116,X_+15,127,'2c7868','48b89c'); block(x,7)
            plant(1,10); plant(14,10); rug(5,6,6,1,FAB[3])
        elif kind in('gun','blade'):
            for X_ in (18,42,182,206):
                frame(X_,6,X_+22,40,'3a2c28','6a5040')
                for n in range(3): (box(X_+4,11+n*9,X_+18,14+n*9,'b8c4d8') or box(X_+4,14+n*9,X_+8,18+n*9,'8a5a40')) if kind=='gun' else (box(X_+4,12+n*9,X_+15,14+n*9,'e8f0fc') or box(X_+15,10+n*9,X_+17,16+n*9,'ffd65a'))
            for x in (1,12):
                X_=x*16; sh(X_+2,126,X_+48,131); frame(X_,104,X_+47,127,'6a4430','946040'); box(X_+3,107,X_+44,120,'8fd4ec'); [box(X_+6+n*10,110,X_+13+n*10,114,('e0503c','ffd65a','5cb46c','b8c4d8')[n]) for n in range(4)]; block(x,7,3,1)
            frame(200,60,222,78,'8a5a3a','b88458'); box(200,66,222,68,'3a2c28'); block(12,4,2,1); plant(1,10); plant(14,10)
        else:
            for x,cv in ((1,'a04cc8'),(11,'3aa8b8')):
                X_=x*16; sh(X_+2,140,X_+62,146); box(X_+4,112,X_+60,136,K); box(X_+5,113,X_+59,135,cv); box(X_+16,104,X_+48,120,K); box(X_+17,105,X_+47,119,'fff4e0'); box(X_+20,108,X_+31,118,'8fd4ec'); box(X_+34,108,X_+45,118,'8fd4ec'); box(X_+5,124,X_+59,127,'fff4e0')
                for t in (12,44): box(X_+t,130,X_+t+10,142,K); box(X_+t+3,133,X_+t+7,139,'c4ccd8')
                block(x,6,4,3)
            for n in range(5): box(20+n*10,12,23+n*10,34,'5a6478'); box(18+n*10,12,25+n*10,16,'8a94a4')
            for n in range(3): frame(186+n*16,14,200+n*16,30,'3a3448'); box(190+n*16,18,196+n*16,26,'8a94a4')
            block(1,3) ; frame(17,44,31,63,'e0503c','ff8a6a'); [box(19,48+n*5,29,49+n*5,'7a2430') for n in range(3)]
    # floor people
    F=[(x,y) for y in range(5,11) for x in range(1,15) if g[y][x]=='.' and not(x in(6,7,8,9) and y>=9)]
    seen={(7,10)}; st=[(7,10)]
    while st:
        x,y=st.pop()
        for m,n in((1,0),(-1,0),(0,1),(0,-1)):
            t=(x+m,y+n)
            if t not in seen and 0<=t[0]<16 and 0<=t[1]<11 and g[t[1]][t[0]]=='.': seen.add(t); st.append(t)
    F=[t for t in F if t in seen]; q.shuffle(F); n=(q.choice((2,2,3)) if kind=='home' else 0 if kind in('hq','own') else 3); got=[]
    for t in F:
        if len(got)==n: break
        if all(abs(t[0]-o[0])+abs(t[1]-o[1])>=3 for o in got): got.append(t)
    for j,t in enumerate(got): P.append((*t,('adult','second','kid')[j] if kind=='home' else kind,None))
    for x,y,i in SP: assert any((x+m,y+n) in seen for m,n in((0,1),(1,0),(-1,0))) or y<5 or 1
    assert len(got)>=2 or kind in('hq','own'),(r,kind,len(F)); return bytes(im.p),[''.join(l) for l in g],SP,P
def sheet(a):
    px=bytearray(1024*768*4); out=[]
    for i in range(1024*768): px[i*4:i*4+4]=b'\x1a\x14\x33\xff'
    for r in range(a*16,min(len(DOORS),a*16+16)):
        p,g,SP,P=room(r); X,Y=(r%4)*256,(r%16//4)*192
        for y in range(192): i=((Y+y)*1024+X)*4; px[i:i+1024]=p[y*1024:y*1024+1024]
        out.append((r,g,SP,P))
    png(D+'T_PocketRooms%d.png'%a,1024,768,px); return out
if __name__=='__main__':
    n=(len(DOORS)+15)//16
    with ProcessPoolExecutor(6) as e: R=[x for l in e.map(sheet,range(n)) for x in l]
    S=[[['#']*64 for _ in range(48)] for _ in range(n)]; spots=[]; warps=[]; people=[]; reg=[]; q=random.Random(3); pools={'adult':A_[:],'second':B_[:],'kid':C_[:],'heal':HC[:],'gun':SC[:],'blade':SC[:],'rides':GC[:],'item':IC[:],'keys':KC[:]}; use={k:0 for k in pools}
    names='Banks Carter Dixon Ellis Foster Greene Hayes Irving Jackson Kelly Lewis Mason Nash Owens Parker Quinn Reed Simms Tate Upton Vance Walker Young Zell Avery Bishop Coles Drew Easton Finley Grant Holmes Ivory James Knox Lane Moss Neal Otis Price Rhodes Shaw Turner Usher Vaughn Wells York Ames Boone Cobb Dale Ford Gaines Hill Ingram Joyner Kemp Lyons Monroe Nolan Osborne Pratt Rowe Sutton Thorne Underwood Vaden Whitfield Yancey Ashby Bell Crane Duvall Everett Flood Gibbs'.split()
    h=0
    for r,g,SP,P in R:
        a,tiles,yb,kind,tag=DOORS[r]; A=AREA(r); X,Y=(r%4)*16,(r%16//4)*12
        for y in range(12):
            for x in range(16): S[r//16][Y+y][X+x]=g[y][x]
        for x,y,i in SP: spots.append((A,X+x,Y+y,i))
        for x in tiles: spots.append((a,x,yb,957+tag)) if kind=='own' else warps.append((a,x,yb,A,X+7,Y+10,3))
        for x in (7,8):
            if kind=='hq':                                       # back down to the floor below
                f_=tag%3; dn=(3,3,28) if tag==0 else (3,19,28) if tag==3 else (A,((r-1)%4)*16+10,((r-1)%16//4)*12+4)
                warps.append((A,X+x,Y+11,*dn,0))
            else: warps.append((A,X+x,Y+11,a,tiles[min(x-7,len(tiles)-1)],yb+1,0))
        for x,y,k,_ in P:
            if k=='staff': people.append((A,X+x,Y+y,{'heal':9,'item':4}.get(kind,q.choice((26,28,30,33,36))),'',0,0)); continue
            l=pools[k][use[k]%len(pools[k])]; use[k]+=1
            if tag=='Marrow' and k=='adult': l='This is Marrow\'s house. She is out by the path, as usual, waiting for hunters to come home.'
            people.append((A,X+x,Y+y,48+q.randrange(24),l,1,int(k=='kid'))); S[r//16][Y+y][X+x]='@'
        reg.append('Marrow\'s House' if tag=='Marrow' else dict(heal='Heal House',gun='Volt Bolt',blade='Iron Petal',rides='Deth Motors',item='Item Shop',keys='Key Realty',own='Your Home',hq=('Goldspire Floor %d' if tag in(0,1,2) else 'Bureau Level %d')%(tag%3+2) if kind=='hq' else '').get(kind) or names[h]+' Family Home'); h+=kind in('home','item')
    json.dump(dict(sol=[''.join(c for l in s for c in l) for s in S],spots=spots,warps=warps,people=people,open=OPEN,reg=reg,doors=[[a,list(t),y] for a,t,y,k,_ in DOORS if k!='own'],own=[[tag-3,a,t[0]-2,y,AREA(r),(r%4)*16+7,(r%16//4)*12+10] for r,(a,t,y,k,tag) in enumerate(DOORS) if k=='own'],items=[[a,t[0],y] for a,t,y,k,_ in DOORS if k=='item']),open(D+'rooms.json','w'))
    print(n,'sheets',len(people),'people',max(len(p[4]) for p in people),use)
    import subprocess,sys; subprocess.run([sys.executable,'pocket_magic.py'],check=True) # the magic shop replaces room 8
    subprocess.run([sys.executable,'pocket_corner.py'],check=True) # the corner shops replace rooms 1 and 96
