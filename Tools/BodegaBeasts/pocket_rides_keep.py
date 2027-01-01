# After pocket_rides.cpp: the boat and plane have no turning wheels, so they keep their earlier pixels exactly.
import subprocess
def L(n): return bytearray(subprocess.run(['ffmpeg','-loglevel','error','-i',n,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True,check=True).stdout)
R=2880*4*240
a=L('pocket/T_PocketRides.png'); b=L('pocket/T_PocketRides_before_spin.png'); assert len(a)==len(b)==R*10
for k in range(10):
    p,q=a[k*R:(k+1)*R],b[k*R:(k+1)*R]; d=[abs(x-y) for x,y in zip(p[::7],q[::7])]; print(k,'max',max(d),'big',sum(x>8 for x in d),end='; ')
for k in(3,4,8,9): a[k*R:(k+1)*R]=b[k*R:(k+1)*R]
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','2880x2400','-i','-','pocket/T_PocketRides.png'],input=bytes(a),check=True)
