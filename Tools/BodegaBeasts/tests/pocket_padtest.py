import asyncio,time
async def run(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; out={}
    st=lambda:(g('PadIn'),g('PadK'),g('PadBrand'),g('PadName'),g('Mode'))
    out['start']=st()
    await b.press('X'); await asyncio.sleep(.5); await b.press('S'); await b.press('W'); await asyncio.sleep(.2)
    out['kb']=st(); await b.shot('pd_kb')
    await b.press('Gamepad_DPad_Down'); await asyncio.sleep(.2); out['pad']=st(); await b.shot('pd_pad')
    await b.press('Gamepad_DPad_Up'); await b.press('Gamepad_FaceButton_Bottom'); await asyncio.sleep(1.5); out['continue']=st()
    await b.press('Gamepad_Special_Right'); await asyncio.sleep(.3); out['menu']=st()
    for _ in range(2): await b.press('Gamepad_LeftStick_Up')
    out['row']=g('Cursor'); await asyncio.sleep(.2); await b.shot('pd_menu')
    ks=[]
    for n in range(5):
        await b.press('Gamepad_FaceButton_Bottom'); await asyncio.sleep(.15); ks.append((g('PadSet'),g('PadK')))
    out['set']=ks
    async def go(n):
        for _ in range(20):
            if g('PadSet')==n: break
            await b.press('Gamepad_FaceButton_Bottom'); await asyncio.sleep(.05)
    for n in (3,4):
        await go(n); await b.press('Gamepad_FaceButton_Right'); await asyncio.sleep(.2); await b.press('Gamepad_Special_Right'); await asyncio.sleep(.2)
        await b.press('Gamepad_FaceButton_Bottom'); await asyncio.sleep(3.0); await b.shot('pd_team%d'%n)
        await b.press('Gamepad_FaceButton_Right'); await asyncio.sleep(.2)
        for _ in range(20):
            if g('Cursor')==15: break
            await b.press('Gamepad_DPad_Up'); await asyncio.sleep(.03)
    await go(0); await b.press('S'); await b.press('W'); await asyncio.sleep(.2); out['back to keys']=st(); await b.shot('pd_keys')
    f=unreal.SystemLibrary.get_frame_count(); t=time.time(); await asyncio.sleep(1.5); out['fps']=round((unreal.SystemLibrary.get_frame_count()-f)/(time.time()-t))
    return out
