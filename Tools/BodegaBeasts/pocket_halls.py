"""Bodega Beasts: ten big dojo halls (areas 33-35), each with its own boulder room below the leader's arena."""
import json,math,re,zlib,struct
src=open('pocket_world.py').read(); hsrc=open('pocket_heights.py').read(); cut=lambda a,b,s=src:s[s.index(a):s.index(b)]
D='pocket/'; W,H=64,48
exec(cut('def png(','# -----')); exec(cut("F='''","fo=Im(")); exec(cut('def paint(t)','# ======',hsrc)); exec(re.search(r'(?m)^FL=.*$',hsrc).group(0))
FLR=json.load(open(D+'floors.json')); ROOMS=FLR['rooms']; EMPTY=dict(walls='.'*140,boulders=[],plates=[])
LOOK=[('7a5ac0','mat','a890d0'),('d8609c','mat','f4c0d8'),('b8503c','mat','d8a890'),('3a8ac8','tile','a0d0e8'),('d8803c','wood','f0c890'),('5a5ac8','plush','8088c8'),('40a0b8','tile','c8ecf0'),('d8a030','wood','f0dc98'),('5a8a34','mat','b0cc88'),('6a5a80','dark','9a8cac')]
mixh=lambda a,b,u:'%02x%02x%02x'%tuple(int(int(a[i:i+2],16)*(1-u)+int(b[i:i+2],16)*u) for i in(0,2,4))
sols=[[['#']*W for _ in range(H)] for _ in range(10)]; ims=[Im(W*16,H*16) for _ in range(10)]; start=[]; goal=[]
for i_,q_ in enumerate(ROOMS):
    if not q_: start+=[-1]*4; goal+=[-1]*4; continue
    d,kind,l=q_; l=l or EMPTY; low=kind!=9; ar,cx,cy=i_//4,i_%2*32,i_%4//2*24; g=sols[ar]; im=ims[ar]; X,Y=cx*16,cy*16; box0,frame0,text0=paint(im)
    box=lambda x0,y0,x1,y1,c:box0(X+x0,Y+y0,X+x1,Y+y1,c); frame=lambda x0,y0,x1,y1,c,l=None:frame0(X+x0,Y+y0,X+x1,Y+y1,c,l)
    c,fl,wl=LOOK[d]; a,b,e=FL[fl]; ink='241c3c'; dk='1a1433'
    def floor(x0,y0,x1,y1,tint=0):
        for y in range(y0,y1):
            for x in range(x0,x1):
                k=a if ((x//(16 if fl!='wood' else 48)+y//(16 if fl!='wood' else 8))%2) else b
                if fl=='wood' and y%8==7 or fl=='mat' and (x%64==0 or y%32==0): k=e
                im.set(X+x,Y+y,hx(mixh(k,c,tint) if tint else k))
    def fan(x,y,s):
        k=('5a3426','7a4a32','9a6844','c08a5e')[(s*3+d)%4]; frame(x+3,y+5,x+13,y+15,('c04a5c','3a6aa8','e0b040','3a8a6a','8a5ac0')[(s*2+d)%5]); frame(x+4,y-4,x+12,y+6,k); box(x+4,y-5,x+12,y-1,('241c2c','3c2418','5a4030')[s%3]); box(x+6,y+1,x+7,y+3,ink); box(x+9,y+1,x+10,y+3,ink)
    def wall(x0,x1,y0,y1):
        box(x0,y0,x1,y1,wl); box(x0,y0,x1,y0+1,ink); box(x0,y0+1,x1,y0+3,mixh(wl,'ffffff',.45)); box(x0,y1-8,x1,y1-1,'f4ecdc'); box(x0,y1-1,x1,y1,ink)
    box(0,0,512,384,dk); floor(16,48,496,176)
    for y in range(3,11):
        for x in range(1,31): g[cy+y][cx+x]='.'
    wall(16,496,0,48)
    for i in range(9):                                      # banners, with a diamond on each
        x=34+i*52; frame(x,6,x+28,34,c,mixh(c,'ffffff',.4)); [box(x+14-w,20-7+w,x+14+w,21-7+w,'fff4d8') for w in range(7)]; [box(x+14-w,28-w,x+14+w,29-w,'fff4d8') for w in range(7)]
    for y in range(52,172) if not low else ():              # the arena ring
        for x in range(120,392):
            q=math.hypot((x-256)/130,(y-114)/56)
            if .95<q<1 or .44<q<.48: im.set(X+x,Y+y,hx('fff4d8' if q>.9 else c))
    for x in (1,2,29,30) if not low else ():                # the crowd
        for y in range(3,11):
            box(x*16,y*16,x*16+16,y*16+16,mixh(e,c,.35)); box(x*16,y*16+14,x*16+16,y*16+16,ink); g[cy+y][cx+x]='#'
            fan(x*16,y*16,x*3+y*5)
    for x in (4,27): frame(x*16+1,60,x*16+15,78,'5e3a28','b8733a'); frame(x*16+3,44,x*16+13,64,'3aa060','8ce090'); g[cy+4][cx+x]='#'
    if not low: box(240,96,272,98,c)
    else:                                                   # a landing with mats, a stair to the next floor and a card table
        floor(232,16,280,64); box(232,14,234,64,ink); box(278,14,280,64,ink)
        for k in range(6): t_=mixh('f4ecdc',ink,.08+.11*(5-k)); box(234,16+k*8,278,24+k*8,t_); box(234,23+k*8,278,24+k*8,mixh(t_,ink,.5))
        box(244,16,268,64,mixh(c,'ffffff',.12)); [box(244,23+k*8,268,24+k*8,mixh(c,ink,.35)) for k in range(6)]
        for x_ in (48,368):
            for k in range(2): frame(x_,72+k*40,x_+64,100+k*40,mixh(e,c,.55),mixh(e,'ffffff',.3)); box(x_+4,84+k*40,x_+60,86+k*40,mixh(c,'ffffff',.35))
        for x in (14,17): frame(x*16+1,40,x*16+15,62,'9894a8','dcd8e8'); g[cy+3][cx+x]='#'
        for x in (15,16): g[cy+3][cx+x]='>'
        for x in (20,21): g[cy+6][cx+x]='#'
        frame(320,96,352,113,'8a5a3c','c08a5e'); box(322,98,350,108,'2c7868'); [frame(325+k*9,99,332+k*9,108,('f4ecdc','ffe08a','e87a72')[k]) for k in range(3)]; box(322,113,325,117,ink); box(347,113,350,117,ink)
    # the wall between the two halves; the way through stays bare floor, the stone gate is drawn by the game
    wall(16,496,176,208); floor(240,176,272,208); box(238,176,240,208,ink); box(272,176,274,208,ink)
    for x in (15,16):
        for y in (11,12): g[cy+y][cx+x]='.'
    for x in (232,274): frame(x,170,x+8,208,'8a8498','c8c4d8')
    # boulder floor, 14 x 10
    floor(144,208,368,368,.28)
    for y in range(208,368,16):
        for x in range(144,368,16): box(x,y,x+1,y+1,mixh(e,ink,.35))
    for r in range(10):
        for q in range(14):
            x,y=144+q*16,208+r*16; w=l['walls'][r*14+q]=='#'; g[cy+13+r][cx+9+q]='#' if w else '.'
            if w:
                n=lambda p,o:0<=q+p<14 and 0<=r+o<10 and l['walls'][(r+o)*14+q+p]=='#'
                t1,t2,t3=mixh(wl,'ffffff',.25),mixh(wl,ink,.35),mixh(wl,ink,.6); box(x,y,x+16,y+16,t1)
                if not n(0,1): box(x,y+7,x+16,y+16,t2); box(x,y+7,x+16,y+8,t3); box(x+5,y+9,x+6,y+15,t3); box(x+11,y+8,x+12,y+13,t3); box(x,y+15,x+16,y+16,ink)
                if not n(0,-1): box(x,y,x+16,y+1,ink); box(x,y+1,x+16,y+2,'ffffff')
                if not n(-1,0): box(x,y,x+1,y+16,ink)
                if not n(1,0): box(x+15,y,x+16,y+16,ink)
                if (q*7+r*5+d)%3==0 and n(0,1): box(x+5,y+6,x+8,y+7,t3)
    for y in range(13,23):                                  # raised stands on both sides, out of reach
        for x in (*range(1,9),*range(23,31)):
            i=8-x if x<9 else x-23; t=mixh(mixh(wl,c,.45),ink,.12+.07*(i//2)); box(x*16,y*16,x*16+16,y*16+16,t); box(x*16,y*16+13,x*16+16,y*16+16,mixh(t,ink,.4))
            if i in(2,4,6) and (x*5+y*3+d)%4: fan(x*16,y*16,x*3+y*7)
    for x in (142,368): box(x,208,x+2,368,ink)
    # way out, a carpet, the reset bell on the right and the notice on the left
    floor(240,368,272,384); box(240,368,272,384,'b83c48'); box(242,370,270,382,'e87a72')
    for x in (15,16): g[cy+23][cx+x]='>'
    frame(371,350,383,367,'5e3a28','b8733a'); frame(370,338,384,353,'f0b840','fff0a0'); box(368,351,386,354,ink); box(369,351,385,353,'d89020'); box(375,354,379,357,ink); g[cy+22][cx+23]='@'
    frame(134,356,137,367,'9c6440'); frame(127,342,143,358,'e8c890','fff0c8'); [box(130,347+k*3,140,348+k*3,'8a5a3c') for k in range(3)]; g[cy+22][cx+8]='@'
    if not low: g[cy+5][cx+15]='.'
    if kind==1:                                             # the tray a floor jigsaw lies in
        box(188,236,324,340,ink); box(190,238,322,338,mixh(c,ink,.25)); box(192,240,320,336,mixh(wl,ink,.7))
        for k in range(12): x_,y_=192+k%4*32,240+k//4*32; box(x_+15,y_+15,x_+17,y_+17,mixh(wl,ink,.5))
        for x_,y_ in ((186,234),(318,234),(186,334),(318,334)): frame(x_,y_,x_+8,y_+8,'f0b840','fff0a0')
    at=lambda n:(cy+13+n//14)*64+cx+9+n%14
    start+=[at(n) for n in l['boulders']]+[-1]*(4-len(l['boulders'])); goal+=[at(n) for n in l['plates']]+[-1]*(4-len(l['plates']))
for i,im in enumerate(ims): im.save('T_PocketHalls%d'%i)
json.dump(dict(sol=[''.join(c for r in g for c in r) for g in sols],start=start,goal=goal),open(D+'halls.json','w'))
# boulder sheet, 128 x 64: boulder, boulder on its plate, plate, sunken boulder (24 x 24 each); below, the gate (32 x 40)
im=Im(128,64); box,frame,text=paint(im)
for k in range(2):
    for y in range(24):
        for x in range(24):
            u,v=(x-11.5)/10.2,(y-11.8)/10.2; r=math.hypot(u,v)*(1+.05*math.sin(math.atan2(v,u)*5+1))
            if r>1: continue
            s=.62-.34*u*.7-.5*v*.75+(.06 if (x*7+y*13)%11==0 else 0); q=int(max(0,min(3.99,s*4)))
            col=('6c6880','94909c','c0bcc4','ecE8ee'.lower())[q] if r<.89 else '241c3c'
            if r<.89 and (abs(x-8-(y-6)*.5)<.7 and 6<y<13 or abs(x-15+(y-13)*.6)<.7 and 12<y<18): col='5a566c'
            if k and .74<r<.89: col='ffd65a'
            im.set(k*24+x,y,hx(col))
for y in range(16):                                         # plate
    for x in range(16):
        r=math.hypot(x-7.5,y-7.5)
        if r<7.6: im.set(52+x,4+y,hx('241c3c' if r>6.6 else 'ffd65a' if r>4.9 else '8a5a2c' if r>3.6 else 'f0b040'))
        if r<7.6: im.set(76+x,4+y,hx('241c3c' if r>6.6 else 'ffd65a' if r>4.9 else 'b4b0bc' if (x-7.5)+(y-7.5)<0 else '94909c'))
frame(0,24,32,64,'9894a8','dcd8e8'); box(15,26,17,63,'241c3c')
for y in (34,44,54): box(1,y,31,y+1,'6c6880')
for x in (6,22): frame(x,38,x+5,49,'f0b840','fff0a0')
im.save('T_PocketBoulder')
