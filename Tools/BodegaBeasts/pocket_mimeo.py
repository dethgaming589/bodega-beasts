"""Mimeo, Beastkin no. 257: a little walking copy machine that pairs with anyone at the daycare.  Safe to run again; run after pocket_dex.py and pocket_extras.py."""
import json
N='Mimeo'; T=json.load(open('pocket/dex.json')); X=json.load(open('pocket/extras.json'))
if N in T['Names']: assert T['Names'].index(N)==256
else: assert len(T['Names'])==256; T['Names'].append(N)
def put(d,k,v,at=256): d[k]=d[k][:at]+(v if isinstance(v,list) else [v])
for k,v in dict(Elem=2,HPB=6,HPG=3,Spd=4,Atk=100,Rate=70,Evo=0,EvoLv=0,MSet=10,Home=8,Spec=-1).items(): put(T,k,v)
put(T,'SkillT',[30,31,32,84,87,88,89,90,93],256*9)
for k,v in dict(NeedT=0,WhereT='Cozy Nest Daycare',Size='0.5 m, 14 kg',CPow=3,Lore='It hums, flashes and hands you a picture of yourself. At the daycare it copies whoever shares the nest, so the egg always takes after its friend.').items(): put(X,k,v)
assert len(X['Lore'][256])<150 and len(T['SkillT'])==257*9
json.dump(T,open('pocket/dex.json','w')); json.dump(X,open('pocket/extras.json','w'))
l=open('pocket/dex.txt').read().split('\n')[:256]+['Mimeo mimeo 2 40 0 1400 -']; open('pocket/dex.txt','w').write('\n'.join(l)+'\n'); print('mimeo',len(l))
