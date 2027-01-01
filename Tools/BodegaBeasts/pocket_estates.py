"""Paints the estates (pocket/estates.json) onto every season's town maps, adds the Key Realty stand in Springhollow and the
Lanternport office front, then redoes the night glow.  Always starts from pocket/before_estates, so it is safe to run again."""
import ast,json,os,sys,subprocess,math,random,struct,zlib
from concurrent.futures import ProcessPoolExecutor
B='pocket/before_estates/'; D='pocket/'; EST=json.load(open(D+'estates.json')); STAND=(35,41); OFFICE=(13,31)
def tools(season):
    """The painters from pocket_world.py and pocket_heights.py, without running the map building around them."""
    os.environ['SEASON']=str(season); ns={'__name__':'paint'}
    for f in ('pocket_world.py','pocket_heights.py'):
        for n in ast.parse(open(f).read()).body:
            names=[t.id for a in ast.walk(n) if isinstance(a,(ast.Assign,ast.AugAssign)) for t in (a.targets if isinstance(a,ast.Assign) else [a.target]) if isinstance(t,ast.Name)]
            keep=isinstance(n,(ast.Import,ast.ImportFrom,ast.FunctionDef,ast.ClassDef)) or isinstance(n,ast.Assign) and not any(isinstance(c,ast.Call) and isinstance(c.func,ast.Name) and c.func.id in('open','Im','layout') for c in ast.walk(n)) or isinstance(n,ast.If) and 'SEASON' in ast.unparse(n.test)
            if keep:
                try: exec(compile(ast.Module([n],[]),f,'exec'),ns)
                except Exception as e: ns.setdefault('skipped',[]).append((f,n.lineno,str(e)[:60]))
    return ns
def px(f): return bytearray(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout)
def png(fn,w,h,p):
    raw=b''.join(b'\0'+bytes(p[y*w*4:(y+1)*w*4]) for y in range(h)); c=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+c(b'IDAT',zlib.compress(raw,9))+c(b'IEND',b''))
def one(job):
    base,over,sfx,season,area=job; ns=tools(season); Im=ns['Im']; im=Im(1024,768); ov=Im(1024,768); im.p[:]=px(B+base+sfx+'.png'); ov.p[:]=px(B+over+sfx+'.png')
    ns['im'],ns['ov']=im,ov; ns['box'],ns['frame'],ns['text']=ns['paint'](im); box,frame,text=ns['box'],ns['frame'],ns['text']
    gone=set()
    if area>=5:                                                  # trees that make way for a building
        import pocket_depth as pd
        for tx,ty in pd.towns()[area-5]['trees']:
            if any(a==area and x<=tx<x+6 and yb-3<=ty<=yb for a,x,yb,_,_ in EST):
                gone.add((tx,ty))
                for v in range(ty*16-6,ty*16+34): i=(v*1024+tx*16-5)*4; ov.p[i:i+42*4]=bytes(42*4)
    for a,x,yb,kind,tag in sorted(EST,key=lambda e:e[2]):
        if a==area: ns['building'](x,yb-3,6,'keys' if kind=='keys' else 'home',0 if kind=='keys' else (a*3+(2 if kind=='own' else 5)))
    if area==0:                                                  # an open-air listings stand beside the path
        X,Y=STAND[0]*16,STAND[1]*16; ns['shadow'](X+16,Y+15,17,4); box(X+3,Y-4,X+6,Y+15,'5a3a34'); box(X+26,Y-4,X+29,Y+15,'5a3a34')
        frame(X,Y-9,X+31,Y+8,'3a2438','fff4dc'); [(box(X+4+n*9,Y-1,X+10+n*9,Y+4,c),[box(X+4+n*9+u,Y-2-u,X+10+n*9-u,Y-1-u,d) for u in range(3)]) for n,(c,d) in enumerate((('ffa8b0','b83c5c'),('a0e0f8','2c78a8'),('ffe08c','a86c1c')))]
        frame(X-3,Y-19,X+34,Y-8,'2a2248'); text('REALTY',X-2,Y-17,'ffe08a')
    if area==1:                                                  # the sign over the converted rowhouse door
        X,Y=OFFICE[0]*16,OFFICE[1]*16; frame(X-12,Y+28,X+27,Y+39,'2a2248'); text("REALTY",X-10,Y+30,'ffe08a')
    import pocket_depth as pd
    tr=[(x*16+16,y*16,y*16+32) for x,y in pd.towns()[area-5]['trees'] if (x,y) not in gone] if area>=5 else []
    pd.depth(im,ov,pd.masks(area,EST,ns),tr)
    if area==1: pd.city(im,ov,ns,pd.LAMPS)
    png(D+base+sfx+'.png',1024,768,im.p); png(D+over+sfx+'.png',1024,768,ov.p); return base+sfx,ns.get('skipped',[])[:0]
if __name__=='__main__':
    J=[(b,o,s,n,a) for s,n in (('',1),('_Sp',0),('_Au',2),('_Wi',3)) for b,o,a in [('T_PocketMap','T_PocketOver',0),('T_PocketCity','T_PocketCityOver',1),('T_PocketHeights','T_PocketHeightsOver',2)]+[('T_PocketTown%d'%i,'T_PocketTownOver%d'%i,5+i) for i in range(10)]]
    from pocket_seasons import glow
    if 'look' in sys.argv: J=[j for j in J if not j[2] and j[4] in (0,1,2,7,10,12)]
    with ProcessPoolExecutor(8) as e:
        print(len(list(e.map(one,J))),'maps painted');
        if "look" in sys.argv: sys.exit()
        print(list(e.map(glow,[('Map','Over','0'),('City','CityOver','1'),('Heights','HeightsOver','2')]+[('Town%d'%i,'TownOver%d'%i,str(5+i)) for i in range(10)])))
