# every integer switch must number its cases one after another
import re
for f in('BP_PocketPawn','BP_PocketHUD'):
    s=open(f+'.dsl').read(); n=0
    for m in re.finditer(r'\(switch `?int`? ',s):
        d=0; i=m.start(); c=[]; q=False
        while True:
            ch=s[i]
            if ch=='"' and s[i-1]!='\\': q=not q
            if not q:
                if ch=='(':
                    d+=1
                    k=re.match(r'\(:`?(\d+)`?',s[i:i+9])
                    if d==2 and k: c.append(int(k[1]))
                elif ch==')':
                    d-=1
                    if d==0: break
            i+=1
        n+=1
        if c and sorted(c)!=list(range(len(c))): print('GAP',f,s.count('\n',0,m.start())+1,c)
    print(f,'switches',n)
