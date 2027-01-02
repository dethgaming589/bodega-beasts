"""Checks that need no Unreal Engine.  Run from any folder:  python3 Tools/BodegaBeasts/ci_check.py
Prints one line for each check.  The exit code is 1 if anything failed."""
import ast,json,os,re,subprocess,sys
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(os.path.dirname(here)); os.chdir(here)
fails=0
def check(name,bad):
    global fails
    print('ok  ' if not bad else 'FAIL',name); [print('      ',b) for b in bad[:20]]; fails+=bool(bad)
def files(ext): return sorted(os.path.join(d,f) for d,_,fs in os.walk('.') for f in fs if f.endswith(ext))

bad=[]
for f in files('.py'):
    # the tests run inside the editor, which allows await outside a function
    try: compile(open(f,encoding='utf-8').read(),f,'exec',ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
    except SyntaxError as e: bad.append(f'{f}:{e.lineno}: {e.msg}')
check('Python scripts have no syntax errors',bad)

bad=[]
for f in files('.json'):
    text=open(f,encoding='utf-8').read()
    if not text.strip(): continue   # a boulder room the solver gave up on
    try: json.loads(text)
    except ValueError as e: bad.append(f'{f}: {e}')
check('Data files are valid JSON',bad)

bad=[]
for f in ('BP_PocketPawn.dsl','BP_PocketHUD.dsl'):
    text=re.sub(r'"[^"\n]*"','""',open(f,encoding='utf-8').read())
    for part in re.split(r'\n(?=\((?:fn|event) )',text):
        part=re.sub(r';[^\n]*','',part); d=part.count('(')-part.count(')')
        if d: bad.append(f'{f}: {part[:40].splitlines()[0]} is off by {d}')
check('Blueprint scripts have matching brackets',bad)

out=subprocess.run([sys.executable,'chk_names.py'],capture_output=True,text=True)
check('No two names differ only by capital letters',[] if out.returncode==0 and 'SAME NAME []' in out.stdout else (out.stdout+out.stderr).splitlines()[-5:])

E=json.load(open('pocket/estates.json')); R=json.load(open('pocket/rooms.json'))
doors={(a,t[0]-2,y) for a,t,y in R['doors'] if t}|{(o[1],o[2],o[3]) for o in R['own']}
bad=[str(e) for e in E if tuple(e[:3]) not in doors]
check('Painted homes have a door (one shut house is expected)',bad if len(bad)>1 else [])

D=json.load(open('pocket/dex.json')); n=len(D['Names']); bad=[f'{k} has {len(v)} entries' for k,v in D.items() if k in ('Elem','Rate') and len(v)!=n]
m=re.search(r'raise (\d+) Beastkins',open(os.path.join(root,'README.md'),encoding='utf-8').read())
if not m or int(m[1])!=n: bad.append(f'README.md says {m and m[1]}, the game has {n}')
check(f'The README and the game agree on {n} Beastkins',bad)

# Hokage San: the stairs (spots 20 and 21) stand in the middle of the back wall, on tiles you cannot walk over
H=json.load(open('pocket/heights.json')); S={}
for k,i in zip(H['D']['SKey'],H['D']['SId']):
    if i in (20,21): S.setdefault(i,set()).add((k%64,k%4096//64))
bad=[f'stairs {i} are at {sorted(S.get(i,()))}' for i,x in ((20,39),(21,55)) if S.get(i)!={(x,27),(x+1,27)}]
bad+=[f'tile {x},{y} is open' for v in S.values() for x,y in v if H['s3'][y*64+x]!='@']
check('The pagoda stairs are behind their gates',bad)

# ids from 650 up belong to people in the houses; the daycare desk once shared one and stopped working
bad=[] if any(q[3]==648 for q in R['spots']) else ['no spot has id 648']
check('The daycare has its own desk',bad)

out=subprocess.run([sys.executable,'make_dex.py','--check'],capture_output=True,text=True)
check('The public dex matches the game and has no broken links',[] if out.returncode==0 else (out.stdout+out.stderr).splitlines()[-5:])

def ini(path,key):
    m=re.search(rf'^{key}=(.*)$',open(os.path.join(root,path),encoding='utf-8').read(),re.M); return m and m[1].strip()
a,b=ini('Config/DefaultGame.ini','ProjectVersion'),ini('Config/DefaultEngine.ini','VersionDisplayName')
check(f'Version numbers match ({a})',[] if a and a==b else [f'DefaultGame.ini says {a}, DefaultEngine.ini says {b}'])
check('No editor security token in the settings',['Config/DefaultEngine.ini has a SecurityToken line'] if ini('Config/DefaultEngine.ini','SecurityToken') is not None else [])
sys.exit(1 if fails else 0)
