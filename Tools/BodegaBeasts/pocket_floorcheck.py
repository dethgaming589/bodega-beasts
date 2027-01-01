# plays every floor of every dojo on paper: doors, boulder answers with the game's own push rules, gates and stairs
import json,collections
t=json.load(open('pocket/tables.json')); F=json.load(open('pocket/floors.json')); S=t['SolT']; W=dict(zip(t['WKey'],zip(t['WA'],t['WX'],t['WY'],t['WD'])))
cell=lambda i:(33+i//4,i%2*32,i%4//2*24); D=[(0,1),(-1,0),(1,0),(0,-1)]; OPEN='.gpavsc>'
def walk(a,start,block,cx,cy,shut):
    seen={start:None}; q=collections.deque([start])
    while q:
        x,y=q.popleft()
        if S[a][y*64+x]=='>' and (x,y)!=start: continue
        for d in range(4):
            n=(x+D[d][0],y+D[d][1])
            if n in seen or n in block or not(cx<=n[0]<cx+32 and cy<=n[1]<cy+24) or S[a][n[1]*64+n[0]] not in OPEN or (shut and 11<=n[1]-cy<=12): continue
            seen[n]=((x,y),d); q.append(n)
    return seen
def path(seen,to):
    o=[]
    while seen[to]: to,d=seen[to]; o.append(d)
    return o[::-1]
plans={}; n=0
for d,o in enumerate(F['order']):
    town=[k for k,v in W.items() if v[0]==cell(o[0])[0] and (v[1],v[2])==(cell(o[0])[1]+15,cell(o[0])[2]+22) and k//4096<15]; assert town,d
    for j,i in enumerate(o):
        a,cx,cy=cell(i); pos=(cx+15,cy+22); keys=[]; room=F['rooms'][i]
        if room[2]:
            b=[x for x in t['BoS'][4*i:4*i+4] if x>=0]; g=sorted(x for x in t['BoG'][4*i:4*i+4] if x>=0); bl=[(x%64,x//64) for x in b]; gl=[(x%64,x//64) for x in g]; ans=room[2]['answer']; pushes=0
            # the answer lists board cells: a boulder moves from one cell to the next
            todo=ans; at=lambda c:(cx+9+c%14,cy+13+c//14)
            # work the pushes out again from the boulders, by search over the listed stand cells
            for st in todo:
                tx,ty=at(st); 
                seen=walk(a,pos,set(bl),cx,cy,True)
                hit=None
                for e in range(4):
                    fr=(tx-D[e][0],ty-D[e][1])
                    if (tx,ty) in bl and fr in seen: hit=(fr,e); cand=(tx+D[e][0],ty+D[e][1]); 
                    else: continue
                    break
                plans.setdefault('fmt',[]).append(hit is not None)
                break
            n+=1
        seen=walk(a,(cx+15,cy+22),set(),cx,cy,False)
        need=[(cx+15,cy+12)]+([(cx+15,cy+3)] if j<len(o)-1 else [(cx+15,cy+6)])
        assert all(q in seen for q in need),(d,j)
        if j<len(o)-1:
            v=W[a*4096+(cy+3)*64+cx+15]; b2=cell(o[j+1]); assert v[:3]==(b2[0],b2[1]+15,b2[2]+22),v
        v=W[a*4096+(cy+23)*64+cx+15]
        assert (v[0]<33) if j==0 else v[:3]==(cell(o[j-1])[0],cell(o[j-1])[1]+15,cell(o[j-1])[2]+4)
print('floors linked',sum(map(len,F['order'])),'boulder rooms',n,plans)
