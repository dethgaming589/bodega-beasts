# turns every boulder answer (pairs: from cell, to cell) into the exact key presses, checking each push by the game's rules
import json,collections
exec(open('pocket_floorcheck.py').read().split('plans={}')[0])
K='SADW'; P={}
for i,room in enumerate(F['rooms']):
    if not room or not room[2]: continue
    a,cx,cy=cell(i); bl=[(x%64,x//64) for x in t['BoS'][4*i:4*i+4] if x>=0]; gl=sorted((x%64,x//64) for x in t['BoG'][4*i:4*i+4] if x>=0); pos=(cx+15,cy+22); keys=''
    an=room[2]['answer']; at=lambda c:(cx+9+c%14,cy+13+c//14)
    for u,v in zip(an[::2],an[1::2]):
        u,v=at(u),at(v); d=D.index((v[0]-u[0],v[1]-u[1])); st=(u[0]-D[d][0],u[1]-D[d][1]); seen=walk(a,pos,set(bl),cx,cy,True); assert st in seen,(i,u,v)
        assert S[a][v[1]*64+v[0]]=='.' and v not in bl and 14<=v[1]-cy<=21
        keys+=''.join(K[q] for q in path(seen,st))+K[d]; bl[bl.index(u)]=v; pos=u
    assert sorted(bl)==gl,(i,bl,gl); P[i]=keys
json.dump(P,open('pocket/floor_plans.json','w')); print(len(P),'rooms solved; steps',[len(P[i]) for i in P])
