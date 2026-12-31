import re
for f in ('BP_PocketPawn','BP_PocketHUD'):
    t=open(f+'.dsl').read(); pos=[m.start() for m in re.finditer(r'^\((?:fn|event) ',t,re.M)]+[len(t)]
    for a,b in zip(pos,pos[1:]):
        q=re.sub(r'"[^"]*"','""',t[a:b]); d=q.count('(')-q.count(')')
        if d: print(d,t[a:a+50].replace('\n',' '))
print('checked')
