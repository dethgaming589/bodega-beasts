exec(open(src_+'pocket_listtest.py').read())
async def tap(g,x,y,d=.08):
    q=g('TTest'); q.resize(2); q[0]=x; q[1]=y; await asyncio.sleep(d); q.resize(0); await asyncio.sleep(.12)
def at(g,k):
    S,W,H=g('TS'),g('TW'),g('TH')
    return {'U':(28,H-78),'D':(28,H-38),'L':(8,H-58),'R':(48,H-58),'E':(W-19,H-74),'X':(W-38,H-36),'T':(W-28,20),'N':(W-19,H-112),'M':(W/2,H/2)}[k][0]*S,{'U':(28,H-78),'D':(28,H-38),'L':(8,H-58),'R':(48,H-58),'E':(W-19,H-74),'X':(W-38,H-36),'T':(W-28,20),'N':(W-19,H-112),'M':(W/2,H/2)}[k][1]*S
async def m1(unreal,call_tool,src,out):
    b,g,p,D,T=setup(unreal,call_tool,src); S=asyncio.sleep
    p.load_game(); await S(.3); await ready(b,g,p); p.go(1,30,30,2); await S(.7)
    await menu(b,g,14); await S(.2); out['on']=(g('TouchM'),g('TOn'),g('TS'),g('TW'),g('TH')); await b.shot('mb_menu')
    t=lambda k,d=.08: tap(g,*at(g,k),d)
    await t('U'); await S(.05); out['up']=g('Cursor'); await t('X'); await S(.2); out['close']=g('Mode')
    a=(g('PX'),g('PY')); await b.shot('mb_walk'); await t('R',.8); await S(.3); out['walk']=(a,(g('PX'),g('PY')))
    await t('T'); await S(.2); out['tab']=(g('Mode'),g('Cursor')); await nav(b,g,0); await t('E'); await S(.15); out['team']=g('Sub'); await t('D',.02); out['down']=g('Cursor'); await b.shot('mb_team'); await t('X'); await S(.1); await t('X'); await S(.3)
    p.spot(652); await S(1.6); l=g('Line'); await t('M'); await S(.2); out['taptalk']=(l[:30],g('Mode')); await ready(b,g,p)
    p.start_battle(5,12,0); await until(lambda:g('Phase')==1,14); await S(.2); await b.shot('mb_battle'); await t('R',.03); out['bcur']=g('Cursor')
    f=unreal.SystemLibrary.get_frame_count(); q=time.time(); await S(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-q))
