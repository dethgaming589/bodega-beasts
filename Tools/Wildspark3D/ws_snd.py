import wave,struct,math,random
SR=44100
def save(n,d,f):
    N=int(SR*d); random.seed(1)
    with wave.open(n+'.wav','wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b''.join(struct.pack('<h',int(30000*max(-1,min(1,f(i/SR)*min(1,(N-i)/600))))) for i in range(N)))
def chirp(a,b,d): return lambda t: math.sin(2*math.pi*(a*t+(b-a)*t*t/(2*d)))
def notes(seq,step):
    def f(t):
        return sum(.3*math.sin(2*math.pi*h*(t-i*step))*math.exp(-5*(t-i*step)) for i,h in enumerate(seq) if t>=i*step)
    return f
c=chirp(1500,350,.16); save('S_Fire',.16,lambda t:.4*c(t)*math.exp(-14*t)+.08*random.uniform(-1,1)*math.exp(-40*t))
save('S_Hit',.18,lambda t:.4*(math.sin(2*math.pi*620*t)+.5*math.sin(2*math.pi*933*t))*math.exp(-22*t))
save('S_Empty',.12,lambda t:.3*math.sin(2*math.pi*140*t)*math.exp(-20*t))
save('S_Catch',1.0,notes([392,587,740,1109],.09))
save('S_Perk',1.8,notes([330,494,415,659,831,988],.14))
save('S_Throw',.3,lambda t:.35*math.sin(2*math.pi*(210+500*t)*t)*math.exp(-9*t))
save('S_Hurt',.3,lambda t:(.4*math.sin(2*math.pi*(150-160*t)*t)+.12*random.uniform(-1,1))*math.exp(-11*t))
