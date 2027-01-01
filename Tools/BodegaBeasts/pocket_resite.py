"""1.11.1: moves the added homes and Key Realty offices so that no building's picture touches another.  Uses what pocket_sites.py knows,
but measures whole pictures (roof, eaves, side wall), not only the solid tiles.  Keeps the order of pocket/estates.json, which the game counts on."""
import json,re,sys
src=open('pocket_sites.py').read(); exec(src[:src.index('OUT=[]')])
import pocket_estates as pe, pocket_depth as pd
ns=pe.tools(1); OLD=json.load(open('pocket/estates_1111.json')); MH,MV=8,24
def rect(s,wall=13): xs=[i%1024 for i in s]; ys=[i//1024 for i in s]; return (min(xs),min(ys),max(xs)+1+wall,max(ys)+2)
def hit(p,q): return p[0]<q[2]+MH and q[0]<p[2]+MH and p[1]<q[3]+MV and q[1]<p[3]+MV
def fixed(a):
    R=[rect(m) for _,m,_ in pd.masks(a,[],ns)]
    for n,x,yb,w,p in pd.towns()[a-5]['items']:
        if n=='cave': R.append((x*16,(yb-5)*16,(x+w)*16,(yb+1)*16))
        if n=='mon': R.append((x*16-2,(yb-4)*16,(x+w)*16+2,(yb+1)*16))
    return R
def shape(kind):                                                      # the picture of one building, relative to its tile
    r=rect(pd.masks(3,[[3,20,20,kind,0]],ns)[0][1]); return (r[0]-320,r[1]-336,r[2]-320,r[3]-336)
SH={k:shape(k) for k in ('keys','home')}; SH['own']=SH['home']
def main(towns):
    res={}
    for i in towns:
        a=5+i; st=(1,24); P=px('T_PocketTown%d'%i); g={bytes.fromhex(c) for c in BIO[i].split()}; F=fixed(a); z0=reach(a,st)
        gr=lambda x,y: sum(P[((y*16+b)*1024+x*16+c)*4:((y*16+b)*1024+x*16+c)*4+3] in g for b in range(1,16,3) for c in range(1,16,3))>=16
        TR=pd.towns()[i]['trees']
        def free(x,yb):                                               # a tree may go when the whole of it would be behind the new walls
            in_={(tx+m,ty+n) for tx,ty in TR if x<tx and tx+1<x+5 and yb-3<=ty and ty+1<=yb for m in (0,1) for n in (0,1)}
            return (len(in_)//4 if all(G[yb-n][x+m] or (x+m,yb-n) in in_ for m in range(6) for n in range(4)) else None)
        G=[[S[a][y*64+x]=='.' and gr(x,y) for x in range(64)] for y in range(48)]; C={}
        for k in ('keys','own','home'):
            C[k]=[]
            for yb in range(5,42):
                for x in range(3,56):
                    cut=free(x,yb)
                    if cut is None: continue
                    s=SH[k]; r=(s[0]+x*16,s[1]+(yb+1)*16,s[2]+x*16,s[3]+(yb+1)*16)
                    if r[1]<30 or r[0]<36 or r[2]>990 or any(hit(r,q) for q in F): continue
                    if not all(S[a][(yb+1)*64+x+m] in WALK for m in range(6)) or any((x+m,yb+1) in NPC[a] for m in range(6)) or (x+2,yb+1) not in z0: continue
                    road=min([abs(w-yb) for w in (11,23,37) if w>yb]+[20]); C[k].append((cut*12+road*3+(0 if yb in(10,22,36) else 2),x,yb,r))
            C[k].sort()
        def okay(L):
            cells={(x+m,yb-n) for _,x,yb,_ in L for m in range(6) for n in range(4)}; keep={c:S[a][c[1]*64+c[0]] for c in cells}
            for c in cells: S[a][c[1]*64+c[0]]='#'
            z=reach(a,st)
            for c,k in keep.items(): S[a][c[1]*64+c[0]]=k
            lost=z0-cells-z                                            # a small dead corner is fine, unless somebody or a door is in it
            return len(lost)<=10 and not lost&NPC[a] and not any(S[a][(y+n)*64+x+m] in '@>' for x,y in lost for m,n in ((1,0),(-1,0),(0,1),(0,-1)))
        best=None
        for A in C['keys']:
            for B in C['own']:
                if hit(A[3],B[3]) or best and A[0]+B[0]>=best[0]: continue
                for D in C['home']:
                    d=A[0]+B[0]+D[0]
                    if best and d>=best[0]: break
                    if hit(A[3],D[3]) or hit(B[3],D[3]): continue
                    if okay((A,B,D)): best=(d,(A,B,D)); break
        print(a,{k:len(v) for k,v in C.items()},best and [(q[1],q[2]) for q in best[1]],flush=True); res[a]=best
    return res
if __name__=='__main__':
    R={}; todo=list(range(10))
    for MH,MV in ((8,24),(3,24),(3,18),(3,12),(3,3)):                 # as much room as each town can give
        print('gap',MH,MV); q=main(todo); R.update({a:v for a,v in q.items() if v}); todo=[i for i in todo if 5+i not in R]
    out=[]
    for e in OLD: k=('keys','own','home').index(e[3]); q=R.get(e[0]) and R[e[0]][1][k]; out.append([e[0],q[1],q[2],e[3],e[4]] if q else e)
    json.dump(out,open('pocket/estates.json','w')); print('kept as they were:',todo)
