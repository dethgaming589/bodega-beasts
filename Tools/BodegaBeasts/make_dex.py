#!/usr/bin/env python3
"""Writes the public Beastkin dex (Docs/DEX.md and Docs/dex/) from the tables the game itself uses.
make_dex.py                       writes the pages
make_dex.py --check               says whether the pages still match the tables
make_dex.py --pictures SHEET.png  also cuts the pictures out of the front sheet (needs ffmpeg)"""
import json,os,re,subprocess,sys
HERE=os.path.dirname(os.path.abspath(__file__)); DOCS=os.path.join(HERE,'..','..','Docs')
T=json.load(open(os.path.join(HERE,'pocket','tables.json'))); D=json.load(open(os.path.join(HERE,'pocket','dex.json')))
EL=['Rhythm','Stone','Shard','Moon','Thorn','Tide','Ember','Gale','Frost','Neon']; LV=[1,1,1,8,13,18,24,30,38]
N=D['Names']; ALL=len(N); assert ALL==257
el=lambda i: EL[D['Elem'][i]]
slug=lambda i: re.sub(r'[^a-z0-9]+','-',N[i].lower()).strip('-')
pic=lambda i,up,w: f'<img src="{up}{i+1:03d}.png" width="{w}" alt="{N[i]}">'
link=lambda i,up: f'[{N[i]}]({up}{el(i).lower()}.md#{slug(i)})'
def cell(i,up='dex/'): return f'{pic(i,up,96)}<br>**{link(i,up)}**<br>No. {i+1}'
FAMS=[(a,D['Evo'][a],D['Evo'][D['Evo'][a]]) for a in range(5,224,3)]
assert all(b==a+1 and c==a+2 and not D['Evo'][c] for a,b,c in FAMS)
COMBO=[(a,b,244+k) for k,(a,b) in enumerate(zip(D['CmbA'],D['CmbB']))]; assert len(COMBO)==7
def strong(e): return ' and '.join(EL[x] for x in range(10) if D['Chart'][10*e+x]==1)
def weak(e): return ' and '.join(EL[x] for x in range(10) if D['Chart'][10*x+e]==1)
def grows(i):
    """How a Beastkin is reached and what it becomes, in plain sentences."""
    up=''; o=[]
    if i<5: o.append(f'Becomes {link(251+i,up)} by **Holo growth**.')
    elif i<224:
        f=(i-5)%3
        if f: o.append(f"Grows from {link(i-1,up)} at level {D['EvoLv'][i-1]}.")
        o.append(f"Grows into {link(i+1,up)} at **level {D['EvoLv'][i]}**." if f<2 else 'This is its last form.')
        o+=[f'Its family and the {link(y,up)} family can **fuse** into {link(c,up)}.' for a,b,c in COMBO for x,y in((a,b),(b,a)) if x==i-f]
    elif i<244: o.append('A legend. It does not evolve.')
    elif i<251: a,b,_=COMBO[i-244]; o.append(f'A **fusion** of the {link(a,up)} and {link(b,up)} families.')
    elif i<256: o.append(f'{link(i-251,up)} becomes this by **Holo growth**.')
    else: o.append('It does not evolve. At the daycare it pairs with any Beastkin, so you only need one of the kind you want to hatch.')
    return ' '.join(o)
def when(i): n=T['NeedT'][i]; return f" (after {n} dojo troph{'y' if n==1 else 'ies'})" if n else ''
def pages():
    out={}; anchor=lambda e: EL[e].lower()
    o=['# The Beastkin dex','',f'All {ALL} Beastkins in Bodega Beasts, and how each one evolves. **Spoilers ahead**, including the legends.','',
       'Pick a name to see its story, home, stats and moves.','',
       '**Jump to:** '+' · '.join(['[The first five](#the-first-five)']+[f'[{EL[e]}](#{anchor(e)})' for e in range(10)]+['[Fusions](#fusions)','[Legends](#legends)','[Mimeo](#mimeo)']),'',
       '## How they evolve','',
       '- **Level up:** most families have three forms. They grow in battle when they reach the level shown.',
       '- **Holo growth:** once you have five trophies, Drumlo, Quillop, Skelter, Vesperoo and Monolo can take your light at level 20 or higher. Choose **Holo growth** in the Holo cast. It cannot be undone.',
       '- **Fusion:** two grown partners (second or third form), both level 20 or higher, can become one new Beastkin. Choose **Combo growth** in the Holo cast. It cannot be undone.',
       '- **Eggs:** leave two of one family at the Cozy Nest Daycare in Lanternport, or any Beastkin with a Mimeo.','',
       '## Elements','','| Element | Strong on | Weak to |','|---|---|---|']
    o+=[f'| [{EL[e]}](dex/{anchor(e)}.md) | {strong(e)} | {weak(e)} |' for e in range(10)]
    o+=['','## The first five','','| First form | | Holo growth |','|:---:|:---:|:---:|']+[f'| {cell(i)} | → | {cell(251+i)} |' for i in range(5)]
    for e in range(10):
        o+=['',f'## {EL[e]}','','| First form | | Second form | | Last form |','|:---:|:---:|:---:|:---:|:---:|']
        o+=[f"| {cell(a)} | Lv {D['EvoLv'][a]} → | {cell(b)} | Lv {D['EvoLv'][b]} → | {cell(c)} |" for a,b,c in FAMS if D['Elem'][a]==e]
    o+=['','## Fusions','','Any grown member of each family will do.','','| One family | | The other family | | Together |','|:---:|:---:|:---:|:---:|:---:|']+[f'| {cell(a)} | + | {cell(b)} | = | {cell(c)} |' for a,b,c in COMBO]
    o+=['','## Legends','','They sleep in the 20 ancient ruins and do not evolve.','','| | | | |','|:---:|:---:|:---:|:---:|']+['| '+' | '.join(cell(i) for i in range(k,k+4))+' |' for k in range(224,244,4)]
    o+=['','## Mimeo','','| |','|:---:|',f'| {cell(256)} |','','A walking copy machine. '+grows(256),'','---','','Made from the game\'s own tables by [`make_dex.py`](../Tools/BodegaBeasts/make_dex.py).']
    out['DEX.md']='\n'.join(o)+'\n'
    for e in range(10):
        k=[i for i in range(ALL) if D['Elem'][i]==e]
        o=[f'# {EL[e]} Beastkins','',f'[Back to the dex](../DEX.md)','',f'Strong on {strong(e)}. Weak to {weak(e)}.','',' · '.join(f'[{N[i]}](#{slug(i)})' for i in k)]
        for i in k:
            r=D['Rate'][i]; mv=[T['MoveN'][D['SkillT'][9*i+m]] if 'MoveN' in T else D['MoveN'][D['SkillT'][9*i+m]] for m in range(9)]
            o+=['',f'## {N[i]}','',pic(i,'',160),'',f"*{T['Lore'][i]}*",'',grows(i),'','| | |','|---|---|',f'| Number | {i+1} |',f"| Size | {T['Size'][i]} |",f"| Home | {T['WhereT'][i]}{when(i)} |"]
            o+=[f"| Catching | {'Easy' if r>=95 else 'Takes some care' if r>=70 else 'Hard. Tire it out first'} |"] if 'Only from' not in T['WhereT'][i] else []
            o+=[f"| At level 50 | Health {14+D['HPB'][i]+50*D['HPG'][i]}, attack {D['Atk'][i]}, speed {D['Spd'][i]} |",'| Moves | '+', '.join(m if l==1 else f'{m} (Lv {l})' for m,l in zip(mv,LV))+' |']
        out[f'dex/{EL[e].lower()}.md']='\n'.join(o)+'\n'
    return out
if __name__=='__main__':
    P=pages()
    if '--pictures' in sys.argv:
        os.makedirs(os.path.join(DOCS,'dex'),exist_ok=True); sheet=sys.argv[sys.argv.index('--pictures')+1]
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',sheet,'-vf','untile=16x17,scale=160:160:flags=neighbor','-frames:v',str(ALL),'-pix_fmt','rgba','-start_number','1',os.path.join(DOCS,'dex','%03d.png')],check=True)
    bad=[f for f,t in P.items() if '--check' in sys.argv and (not os.path.exists(os.path.join(DOCS,f)) or open(os.path.join(DOCS,f),encoding='utf-8').read()!=t)]
    bad+=[f'picture {i+1}' for i in range(ALL) if not os.path.exists(os.path.join(DOCS,'dex',f'{i+1:03d}.png'))]
    have={(f,a) for f,t in P.items() for a in re.findall(r'^## (.+)$',t,re.M)}
    for f,t in P.items():
        for to,a in re.findall(r'\]\(([\w/.]*)#([\w-]+)\)',t):
            g=os.path.normpath(os.path.join(os.path.dirname(f),to)) if to else f
            if not any(h==g and re.sub(r'[^a-z0-9]+','-',x.lower()).strip('-')==a for h,x in have): bad.append(f'{f} -> {to}#{a}')
    if bad: sys.exit('dex problems: '+', '.join(bad[:8]))
    if '--check' not in sys.argv:
        for f,t in P.items(): open(os.path.join(DOCS,f),'w',encoding='utf-8',newline='\n').write(t)
    print('dex ok:',ALL,'Beastkins,',len(P),'pages')
