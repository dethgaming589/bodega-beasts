"""Adds the white of the eye to the player's side views.  Usage: side_eyes.py in.png out.png"""
import subprocess,sys
a,b=sys.argv[1:3]; W,H=384,4224
p=bytearray(subprocess.run(['ffmpeg','-v','error','-i',a,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout)
lum=lambda x,y:sum(p[(y*W+x)*4:(y*W+x)*4+3]) if p[(y*W+x)*4+3]>200 else -1
n=0
for row in range(12):
    for k in range(3,9):
        ox,oy=k*32,row*32; left=k<6; best=None
        for y in range(10,17):
            for x in (range(10,17) if left else range(14,22)):
                c=lum(ox+x,oy+y); nb=[lum(ox+x-1,oy+y),lum(ox+x+1,oy+y)]
                if c<0 or min(nb)<0: continue
                d=min(nb)-c
                if best is None or d>best[0]: best=(d,x,y)
        d,x,y=best
        if row==5: print(k,best)
        for yy in (y-1,y,y+1):
            if lum(ox+x,oy+yy)<=lum(ox+x,oy+y)+40:
                i=((oy+yy)*W+ox+x+(-1 if left else 1))*4
                if p[i+3]>200: p[i:i+3]=bytes((244,240,236)); n+=1
print('pixels',n)
subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-i','-',b],input=bytes(p),check=True)
