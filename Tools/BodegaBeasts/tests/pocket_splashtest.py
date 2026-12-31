import asyncio,time
async def run(unreal,call_tool,src,part):
    W=lambda:unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world(); GS=unreal.GameplayStatics
    old=GS.get_player_pawn(W(),0).get_editor_property('SplT'); GS.open_level(W(),'L_Pocket'); t=time.time()
    while time.time()-t<15:
        await asyncio.sleep(.01)
        try:
            q=GS.get_player_pawn(W(),0)
            if q and q.get_editor_property('Mode')==11 and q.get_editor_property('SplT')<old: break
        except Exception: pass
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; out={}; D=lambda x:b.G.set_global_time_dilation(b.w,x); fc=unreal.SystemLibrary.get_frame_count
    out['start']=(g('Mode'),round(g('SplT')),g('SplN'))
    if part=='shots':
        for n,x in enumerate((14,55,72,84,102,125,190,225,300,400)):
            while g('SplT')<x and g('Mode')==11: await asyncio.sleep(.004)
            D(.01); await asyncio.sleep(.05); out[n]=round(g('SplT')); await b.shot('y_sp%d'%n); D(1.0)
        t=time.time()
        while g('Mode')==11 and time.time()-t<5: await asyncio.sleep(.02)
        out['end']=(g('Mode'),g('SplN'),g('Tune'),g('Music') is not None); await asyncio.sleep(.2); await b.shot('y_sp_title')
    if part=='skip':
        while g('SplT')<110: await asyncio.sleep(.01)
        f=fc(); t=time.time(); await asyncio.sleep(1); out['fps_words']=round((fc()-f)/(time.time()-t))
        while g('SplT')<176: await asyncio.sleep(.01)
        f=fc(); t=time.time(); await asyncio.sleep(1); out['fps_shadow']=round((fc()-f)/(time.time()-t))
        await b.press('E'); await asyncio.sleep(.15); out['skip']=(g('Mode'),g('Cursor')); await b.press('E'); await asyncio.sleep(.2); out['continue']=g('Mode')
    return out
