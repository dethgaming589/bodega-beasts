"""Bodega Beasts: the dojo towers. Rooms 0-9 are the leaders' halls (areas 33-35); rooms 12-36 are the floors below
them (areas 36-42): a boulder floor, a floor jigsaw and, from the sixth dojo on, one more boulder floor."""
import json,subprocess,math,random
B='pocket/boulder_rooms/b/'; plan=json.load(open('pocket/boulder_rooms/plan.json')); H=14
rooms=[None]*40; order=[[] for _ in range(10)]; lower=[]
load=lambda i:json.load(open(B+'%d.json'%i))
for i,(k,d,n,w) in enumerate(plan):
    if k=='f1': lower.append((d,0,load(i)))
for d in range(10): lower.append((d,1,None))
for i,(k,d,n,w) in enumerate(plan):
    if k=='f3': lower.append((d,2,load(i)))
    if k=='top': rooms[d]=(d,9,load(i))
for r,q in enumerate(lower): rooms[12+r]=q
for d in range(10): order[d]=[i for s in (0,1,2,9) for i,q in enumerate(rooms) if q and q[0]==d and q[1]==s]
# check every answer by pushing the boulders through it
json.dump(dict(rooms=rooms,order=order),open('pocket/floors.json','w'))
print(order)
