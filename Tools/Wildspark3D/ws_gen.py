"""Generates Wildspark's original low-poly meshes as OBJ (cm, Z up)."""
import math, random, os
def ss(t):
    t=max(0.0,min(1.0,t)); return t*t*(3-2*t)
def bump(x,y,cx,cy,r): return ss(1-math.hypot(x-cx,y-cy)/r)
def height(x,y):
    h=170*math.sin(x/2300)*math.cos(y/1900)+90*math.sin(x/900+1.3)*math.sin(y/1100)
    h*=1-bump(x,y,0,0,2200)
    for cx,cy,r,z in ((-4200,3800,2600,-520),(4700,-3800,3000,520),(5000,5000,3400,950)):
        b=bump(x,y,cx,cy,r); h=h*(1-b*.8)+z*b
    r=math.hypot(x,y)
    if r>8300: h+=((min(r,10800)-8300)/1500)**2*1500
    return h
class M:
    def __init__(s): s.v=[]; s.f=[]
    def tri(s,a,b,c):
        i=len(s.v); s.v+=[a,b,c]; s.f.append((i,i+1,i+2))
    def quad(s,a,b,c,d): s.tri(a,b,c); s.tri(a,c,d)
    def save(s,p):
        # Unreal's OBJ import mirrors Y, so write mirrored vertices with reversed winding.
        s=type('Mirrored',(),{'v':[(x,-y,z) for x,y,z in s.v],'f':[(a,c,b) for a,b,c in s.f]})
        with open(p,'w') as o:
            for v in s.v: o.write('v %.3f %.3f %.3f\n'%v)
            n=[]
            for a,b,c in s.f:
                A,B,C=s.v[a],s.v[b],s.v[c]
                u=[B[i]-A[i] for i in range(3)]; w=[C[i]-A[i] for i in range(3)]
                q=(u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]); l=math.sqrt(sum(k*k for k in q)) or 1
                o.write('vn %.4f %.4f %.4f\n'%tuple(k/l for k in q))
            for v in s.v: o.write('vt %.4f %.4f\n'%(v[0]/200,v[1]/200))
            for i,(a,b,c) in enumerate(s.f): o.write('f '+' '.join('%d/%d/%d'%(k+1,k+1,i+1) for k in (a,b,c))+'\n')
def lathe(prof,n,jit=0,seed=1):
    m=M(); R=random.Random(seed)
    rings=[[(r*math.cos(2*math.pi*k/n)*(1+R.uniform(-jit,jit)),r*math.sin(2*math.pi*k/n)*(1+R.uniform(-jit,jit)),z) for k in range(n)] for r,z in prof]
    for A,B in zip(rings,rings[1:]):
        for k in range(n):
            j=(k+1)%n
            m.quad(A[k],A[j],B[j],B[k])
    return m
def terrain():
    m=M(); S=22000; N=100
    P=lambda i,j:(lambda x,y:(x,y,height(x,y)))(-S/2+S*i/N,-S/2+S*j/N)
    for i in range(N):
        for j in range(N):
            m.quad(P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1))
    return m
def torus(R,r,n=20,k=8,arc=2*math.pi,taper=False):
    m=M()
    def p(i,j):
        a=arc*i/n; q=r*(math.sin(math.pi*i/n) if taper else 1); b=2*math.pi*j/k
        return ((R+q*math.cos(b))*math.cos(a),(R+q*math.cos(b))*math.sin(a),q*math.sin(b))
    for i in range(n):
        for j in range(k): m.quad(p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1))
    return m
def grass():
    m=M(); R=random.Random(4)
    for _ in range(9):
        a=R.uniform(0,6.28); x,y=R.uniform(-28,28),R.uniform(-28,28); h=R.uniform(28,60); w=5
        dx,dy=math.cos(a)*w,math.sin(a)*w; lx,ly=R.uniform(-14,14),R.uniform(-14,14)
        A,B,C=(x-dx,y-dy,-6),(x+dx,y+dy,-6),(x+lx,y+ly,h); m.tri(A,B,C); m.tri(B,A,C)
    return m
def all_meshes():
    return {'SM_Terrain':terrain(),
     'SM_TreeTrunk':lathe([(0,-40),(42,-40),(26,60),(20,330),(0,340)],7,.12,2),
     'SM_TreeCanopy':lathe([(0,-90),(150,-60),(215,30),(175,120),(90,190),(0,215)],9,.14,3),
     'SM_Rock':lathe([(0,-40),(110,-30),(125,30),(75,85),(0,100)],7,.2,5),
     'SM_Crystal':lathe([(0,-30),(34,-30),(46,150),(0,240)],6,.06,6),
     'SM_Cap':lathe([(0,0),(120,-14),(135,10),(95,62),(40,88),(0,94)],10,.04,8),
     'SM_Barrel':lathe([(0,-50),(34,-50),(50,-22),(50,22),(34,50),(0,50)],12),
     'SM_Spindle':lathe([(0,-50),(26,-20),(50,8),(30,34),(0,50)],8),
     'SM_Ring':torus(42,8),'SM_Crescent':torus(40,16,18,8,math.pi*1.35,True),
     'SM_Grass':grass()}
if __name__=='__main__':
    d=os.path.dirname(os.path.abspath(__file__))
    for n,m in all_meshes().items(): m.save(os.path.join(d,n+'.obj')); print(n,len(m.f))
