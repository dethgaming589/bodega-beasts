import json
B='/Game/WildsparkPocket/Blueprints/'; T='BlueprintToolsets.BlueprintToolset.'; U='UMGEditor.WidgetBlueprintEditorSubsystem.'
async def sounds(unreal,src):
    out={}
    for n in ('Ribbon','Quake','Net','Bubble','Vine','Notes'):
        t=unreal.AssetImportTask(); t.filename=src+'pocket/FX_'+n+'.wav'; t.destination_path='/Game/WildsparkPocket/Audio'; t.automated=True; t.replace_existing=True
        unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]); x=unreal.load_asset('/Game/WildsparkPocket/Audio/FX_'+n)
        x.set_editor_property('sound_class_object',unreal.load_asset('/Game/WildsparkPocket/Audio/FX_Bow').get_editor_property('sound_class_object')); out[n]=round(x.get_editor_property('duration'),2)
    return out
async def widget(call_tool,unreal):
    out={}; W=B+'WBP_BodegaLink'
    if unreal.EditorAssetLibrary.does_asset_exist(W): return 'exists'
    await call_tool(U+'CreateWidgetBlueprint',folderPath=B.rstrip('/'),assetName='WBP_BodegaLink',parentClass=unreal.UserWidget)
    wb=unreal.load_asset(W); C=unreal.LinearColor; sc=lambda *a: unreal.SlateColor(specified_color=C(*a)); font=unreal.load_asset('/Engine/EngineFonts/Roboto')
    async def add(c,n,p=None):
        await call_tool(U+'CreateAndAddWidget',widgetBlueprint=wb,widgetClass=c,widgetDisplayName=n,**({'parentWidget':p} if p else {}))
        return unreal.find_object(None,wb.get_path_name()+':WidgetTree.'+n)
    root=await add(unreal.CanvasPanel,'Root'); panel=await add(unreal.Border,'Panel',root)
    panel.set_editor_property('brush_color',C(.004,.003,.005,.97)); panel.set_editor_property('padding',unreal.Margin(36,28,36,28))
    s=panel.slot; s.set_anchors(unreal.Anchors(unreal.Vector2D(.5,.5),unreal.Vector2D(.5,.5))); s.set_alignment(unreal.Vector2D(.5,.5)); s.set_position(unreal.Vector2D(0,0)); s.set_size(unreal.Vector2D(860,330))
    box=await add(unreal.VerticalBox,'Stack',panel)
    async def text(n,t,size,col,top,parent=None):
        o=await add(unreal.TextBlock,n,parent or box); o.set_editor_property('text',t); o.set_editor_property('font',unreal.SlateFontInfo(font_object=font,size=size,typeface_font_name='Bold')); o.set_editor_property('color_and_opacity',sc(*col))
        if not parent: o.slot.set_padding(unreal.Margin(0,top,0,0))
    await text('Title','YOUR PLAYLIST LINK',26,(.07,.87,.19,1),0)
    await text('Help','Paste a web link (Ctrl+V) and press Save. It opens in your web browser.',15,(.9,.9,.95,1),8)
    e=await add(unreal.EditableTextBox,'LinkBox',box); e.set_editor_property('hint_text','https://'); e.slot.set_padding(unreal.Margin(0,18,0,0))
    for n,t,col,top in (('SaveButton','SAVE',(1,.1,.45),18),('CancelButton','CANCEL',(.12,.1,.14),10)):
        b=await add(unreal.Button,n,box); b.slot.set_padding(unreal.Margin(0,top,0,0)); b.set_editor_property('background_color',C(*col,1)); await text(n+'Text',t,18,(1,1,1,1),0,b)
    for n in ('LinkBox','SaveButton','CancelButton'):
        try: await call_tool(U+'ToggleWidgetAsVariable',widgetBlueprint=wb,widget=unreal.find_object(None,wb.get_path_name()+':WidgetTree.'+n),bIsVariable=True)
        except Exception as x: out['var '+n]=str(x)[:400]
    await call_tool(T+'CompileBlueprint',blueprint=wb); return out
PW='`/Game/WildsparkPocket/Blueprints/BP_PocketPawn.BP_PocketPawn_C`'; F=lambda n:'`/Game/WildsparkPocket/Blueprints/BP_PocketPawn.%s`'%n
cast=f'(bind (_h _ok) (cast {PW} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))'
TXT='(`KismetTextLibrary.Conv_TextToString` (`EditableTextBox.GetText` :`self` (`self.LinkBox`)))'
DSL=f'''(event `self.Construct`
  {cast}
  (if _ok (`EditableTextBox.SetText` (`KismetTextLibrary.Conv_StringToText` ({F('Link')} _h)) :`self` (`self.LinkBox`)))
  (`Widget.SetKeyboardFocus` :`self` (`self.LinkBox`)))
(event `self.SaveButton.OnClicked`
  {cast}
  (if _ok ({F('CloseLink')} {TXT} true :`self` _h)))
(event `self.CancelButton.OnClicked`
  {cast}
  (if _ok ({F('CloseLink')} "" false :`self` _h)))
'''
async def logic(call_tool,unreal):
    wb=unreal.load_asset(B+'WBP_BodegaLink')
    for n in ('LinkBox','SaveButton','CancelButton'): await call_tool(U+'ToggleWidgetAsVariable',widgetBlueprint=wb,widget=unreal.find_object(None,wb.get_path_name()+':WidgetTree.'+n),bIsVariable=True)
    await call_tool(T+'CompileBlueprint',blueprint=wb)
    r=str(await call_tool('BlueprintToolsets.BlueprintDslToolset.Write',assetPath=B+'WBP_BodegaLink.WBP_BodegaLink',dsl=DSL))[:900]
    return r,str(await call_tool(T+'CompileBlueprint',blueprint=unreal.load_asset(B+'WBP_BodegaLink')))[:900]
SE=('','_Sp','_Au','_Wi')
TEX=['T_PocketGlow0','T_PocketBattlers','T_PocketMinis','T_PocketWalkers']+['T_PocketRooms%d'%i for i in range(6)]+[a+q for a in ['T_PocketMap','T_PocketOver']+[f'T_Pocket{k}{i}' for k,n in (('Town',10),('TownOver',10),('Route',5),('RouteOver',5)) for i in range(n)] for q in SE]
