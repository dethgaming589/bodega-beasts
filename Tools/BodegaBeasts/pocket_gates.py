"""Opens the main street of each town to the east and west, in all four seasons, and installs the new art."""
import subprocess,json,shutil
from concurrent.futures import ProcessPoolExecutor
from pocket_seasons import png,rgba,glow
SOL=json.load(open('pocket/tables_before_routes.json'))['SolT']; B='pocket/before_routes/'; O='pocket/'
def gate(j):
    i,q=j; b=bytearray(rgba(B+'T_PocketTown%d%s.png'%(i,q))); o=bytearray(rgba(B+'T_PocketTownOver%d%s.png'%(i,q))); s=SOL[5+i]; W=1024
    ok=lambda y,x:all(s[y*64+x+m]=='.' and s[(y-1)*64+x+m]=='.' for m in range(-1,5))
    src=next(x for x in range(6,54) if ok(22,x)); road=next(x for x in range(6,54) if all(s[y*64+x+m]=='.' for y in (22,23,24,25,26) for m in range(4)) )
    for side in ((0,) if i==9 else (0,60)):
        for y in range(22*16,26*16):
            f=src if y<23*16-8 else road
            sd,n=(side,4) if y>=368 else (side and 61,3)
            a=(y*W+f*16)*4; d=(y*W+sd*16)*4; b[d:d+n*64]=b[a:a+n*64]
        for y in range(340,401):
            d=(y*W+side*16)*4; o[d:d+256]=bytes(256)
        # the hedge below keeps its leafy top
        for y in range(401,424):
            for x in range(side*16,side*16+64):
                k=(y*W+x)*4
                if o[k+3]: b[k:k+4]=o[k:k+4]
    png(O+'T_PocketTown%d%s.png'%(i,q),1024,768,b); png(O+'T_PocketTownOver%d%s.png'%(i,q),1024,768,o); return i
if __name__=='__main__':
    for n,q in ((0,'_Sp'),(1,''),(2,'_Au'),(3,'_Wi')):
        for t in ['Map','Over']+['Route%d'%f for f in range(5)]+['RouteOver%d'%f for f in range(5)]: shutil.copyfile('/tmp/wsp/r%d/pocket/T_Pocket%s.png'%(n,t),O+'T_Pocket%s%s.png'%(t,q))
    shutil.copyfile('/tmp/wsp/r1/pocket/solid.json',O+'solid.json')
    with ProcessPoolExecutor(8) as e: r=e.submit(glow,('Map','Over','0')); list(e.map(gate,[(i,q) for i in range(10) for q in('_Sp','','_Au','_Wi')])); print(r.result())
    shutil.copyfile('pocket/new_battlers.png',O+'T_PocketBattlers.png'); shutil.copyfile('pocket/new_minis.png',O+'T_PocketMinis.png')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',B+'T_PocketWalkers.png','-i','pocket/more_walkers.png','-filter_complex','vstack',O+'T_PocketWalkers.png'],check=True)
