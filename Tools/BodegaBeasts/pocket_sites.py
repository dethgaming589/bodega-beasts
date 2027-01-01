"""Finds room for new buildings: a home for sale and a Key Realty office in every town, and extra family homes.
Writes pocket/estates.json as [area, x, bottom row, kind, tag].  Reads the maps as they were before any estate was added."""
import json,subprocess,os,collections
if not os.path.exists('pocket/tables_before_estates.json'): open('pocket/tables_before_estates.json','w').write(open('pocket/tables.json').read())
t=json.load(open('pocket/tables_before_estates.json')); S=[list(s) for s in t['SolT']]; WALK='.pgavsc'
def px(f):
    b='pocket/before_estates/%s.png'%f; b=b if os.path.exists(b) else 'pocket/%s.png'%f
    return subprocess.run(['ffmpeg','-loglevel','error','-i',b,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout
BIO=['a0dc98 b0e6a4 8ccc88','a4e8b8 b4f0c4 90d8a8','bccab8 ccd8c6 a6b8a4','f8e6b4 fff0c8 e8d098','f4cc8c fcd8a0 e0b474','8898d0 98a8dc 7484c0','b8e4d4 c8f0e0 a0d4c4','f0b088 f8c09c dc9874','80d09c 90dcaa 6cc08c','e8f4fc f8fcff ccdff0']
LAWN='8cdcae 9ce6ba 78cc9c c8f6d2 b4f0c6 94deb0 a4e8bc 80d0a0 e0f8e8 bcf4cc'
NPC=collections.defaultdict(set)
for a,x,y,w in zip(t['NA'],t['HX'],t['HY'],t['Wan']): NPC[a].add((x,y))
def reach(a,st):
    seen={st}; todo=[st]
    while todo:
        x,y=todo.pop()
        for u,w in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0<=u<64 and 0<=w<48 and (u,w) not in seen and S[a][w*64+u] in WALK: seen.add((u,w)); todo.append((u,w))
    return seen
OUT=[]
def sites(a,st,pic,cols,jobs):
    P=px(pic); g={bytes.fromhex(c) for c in cols.split()}
    def ground(x,y): return sum(P[((y*16+b)*1024+x*16+c)*4:((y*16+b)*1024+x*16+c)*4+3] in g for b in range(1,16,3) for c in range(1,16,3))>=16
    G=[[S[a][y*64+x]=='.' and ground(x,y) for x in range(64)] for y in range(48)]; used=[]
    for kind,tag in jobs:
        best=None
        for yb in range(5,45):
            for x in range(2,56):
                if not all(G[yb-n][x+m] for m in range(6) for n in range(4)): continue
                if any(x-7<u<x+7 and yb-6<w<yb+6 for u,w in used): continue
                if not all(S[a][(yb+1)*64+x+m] in WALK for m in range(6)) or any((x+m,yb+1) in NPC[a] for m in range(6)): continue
                z0=reach(a,st)
                if (x+2,yb+1) not in z0: continue
                cells={(x+m,yb-n) for m in range(6) for n in range(4)}; keep={c:S[a][c[1]*64+c[0]] for c in cells}
                for c in cells: S[a][c[1]*64+c[0]]='#'
                z1=reach(a,st); ok=z0-cells==z1
                for c,k in keep.items(): S[a][c[1]*64+c[0]]=k
                if not ok: continue
                # near a street, and level with the other buildings when it can be
                road=min([abs(w-yb) for w in (11,23,37) if w>yb]+[20]); d=road*3+abs(x-30)*.1+(0 if yb in(10,22,36) else 2)+sum(6/max(1,abs(u-x)) for u,w in used)
                if best is None or d<best[0]: best=(d,x,yb)
        if best is None: print('NO ROOM',a,kind); continue
        _,x,yb=best; used.append((x,yb)); OUT.append([a,x,yb,kind,tag])
        for m in range(6):
            for n in range(4): S[a][(yb-n)*64+x+m]='#'; G[yb-n][x+m]=False
for i in range(10): sites(5+i,(1,24),'T_PocketTown%d'%i,BIO[i],[('keys',5+i),('own',3+i),('home','New')])
sites(0,(31,40),'T_PocketMap',LAWN,[('keys',0),('home','New')]); sites(1,(31,2),'T_PocketCity',LAWN,[('keys',1)])
json.dump(OUT,open('pocket/estates.json','w')); c=collections.Counter(o[3] for o in OUT); print(c); [print(o) for o in OUT]
