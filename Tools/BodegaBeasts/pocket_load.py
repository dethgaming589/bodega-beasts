import json
B='/Game/WildsparkPocket/Blueprints/'; T='BlueprintToolsets.BlueprintToolset.'
async def load(call_tool,unreal,src,textures=(),only=('BP_PocketPawn','BP_PocketHUD')):
    out={}
    for n in textures:
        t=unreal.AssetImportTask(); t.filename=src+'pocket/'+n+'.png'; t.destination_path='/Game/WildsparkPocket/Sprites'; t.automated=True; t.replace_existing=True
        unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]); x=unreal.load_asset(t.destination_path+'/'+n)
        for k,v in dict(filter=unreal.TextureFilter.TF_NEAREST,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS,compression_settings=unreal.TextureCompressionSettings.TC_BC7,compression_quality=unreal.TextureCompressionQuality.TCQ_HIGHEST,lod_group=unreal.TextureGroup.TEXTUREGROUP_PIXELS2D,never_stream=True,srgb=True).items(): x.set_editor_property(k,v)
        out[n]=(x.blueprint_get_size_x(),x.blueprint_get_size_y())
    meta=json.load(open(src+'pocket/meta.json'))
    for n in ('BP_PocketSave','BP_PocketPawn','BP_PocketHUD'):
        bp=unreal.load_asset(B+n); d=unreal.get_default_object(bp.generated_class())
        for v,t in meta[n]['vars'].items():
            try: d.get_editor_property(v)
            except Exception:
                try: await call_tool(T+'AddVariable',blueprint=bp,variableName=v,typeName=t)
                except Exception as e: out[n+'.'+v]=str(e)[:150]
        have=[g.get_name() for g in unreal.BlueprintEditorLibrary.list_graphs(bp)] if hasattr(unreal.BlueprintEditorLibrary,'list_graphs') else []
        for f in meta[n].get('fns',[]):
            if f in have or unreal.BlueprintEditorLibrary.find_graph(bp,f): continue
            try: await call_tool(T+'AddFunctionGraph',blueprint=bp,graphName=f)
            except Exception as e: out[n+'.'+f]=str(e)[:150]
        try: await call_tool(T+'CompileBlueprint',blueprint=bp)
        except Exception as e: out[n+'.before']=str(e)[:200]   # the old logic may name things that are gone; the compile after Write is the one that counts
    for n in only:
        for k,f in (('w',lambda:call_tool('BlueprintToolsets.BlueprintDslToolset.Write',assetPath=B+n+'.'+n,dsl=open(src+n+'.dsl').read())),('c',lambda:call_tool(T+'CompileBlueprint',blueprint=unreal.load_asset(B+n)))):
            try: r=str(await f()); out[n+k]='ok' if r.startswith("{'dsl'") or r=='[]' else r[:1500]
            except Exception as e: out[n+k]=str(e)[:3000]
    d=unreal.get_default_object(unreal.load_asset(B+'BP_PocketPawn').generated_class())
    for k,x in json.load(open(src+'pocket/dex.json')).items(): d.set_editor_property(k,x)
    for k,x in json.load(open(src+'pocket/tables.json')).items(): d.set_editor_property(k,x)
    out['names']=len(d.get_editor_property('Names'))
    return out
