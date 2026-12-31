import asyncio
async def run(unreal,call_tool,src):
    ns={}; exec(open(src+'pocket_bot.py').read(),ns); b=ns['Bot'](unreal,call_tool,src); g=b.g; out={}
    st=lambda:(g('PadIn'),g('PadK'),g('PadName'),g('TOn'))
    await b.press('X'); await asyncio.sleep(.6)
    b.g('TTest').extend([200.0,3.0,0.0]); out['len']=len(g('TTest'))
    await asyncio.sleep(.4); out['finger']=st(); await b.shot('ph_touch')
    t=g('TTest'); t[0]=-1.0; t[1]=-1.0
    await asyncio.sleep(.2); out['lifted']=st()
    await b.press('Gamepad_DPad_Down'); await b.press('Gamepad_DPad_Up'); await asyncio.sleep(.3); out['pad']=st(); await b.shot('ph_pad')
    t[0]=600.0; t[1]=3.0; await asyncio.sleep(.3); out['finger again']=st()
    return out
