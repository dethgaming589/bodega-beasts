# makes the upscaler's material and the one shared number (how dark it is outside)
import unreal
R='/Game/WildsparkPocket/Materials/'; T=unreal.AssetToolsHelpers.get_asset_tools(); E=unreal.EditorAssetLibrary; ML=unreal.MaterialEditingLibrary
src=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())+'WildsparkSource/'
if not E.does_asset_exist(R+'MPC_PocketSky'):
    c=T.create_asset('MPC_PocketSky',R[:-1],unreal.MaterialParameterCollection,unreal.MaterialParameterCollectionFactoryNew())
    q=unreal.CollectionScalarParameter(); q.set_editor_property('parameter_name','Shade'); q.set_editor_property('default_value',0.0); c.set_editor_property('scalar_parameters',[q]); E.save_loaded_asset(c)
c=unreal.load_asset(R+'MPC_PocketSky')
ok=[]
for NAME,FILE,LABEL in (('M_PocketUp','pocket_upscale.hlsl','Pixel upscaler'),('M_PocketFsr','pocket_fsr.hlsl','AMD FSR 1'),('M_PocketNis','pocket_nis.hlsl','NVIDIA Image Scaling')):
    if not E.does_asset_exist(R+NAME): T.create_asset(NAME,R[:-1],unreal.Material,unreal.MaterialFactoryNew())
    m=unreal.load_asset(R+NAME); ML.delete_all_material_expressions(m)
    m.set_editor_property('blend_mode',unreal.BlendMode.BLEND_TRANSLUCENT); m.set_editor_property('shading_model',unreal.MaterialShadingModel.MSM_UNLIT)
    try: m.set_editor_property('float_precision_mode',unreal.MaterialFloatPrecisionMode.MFPM_FULL_MATERIAL_EXPRESSION_ONLY)
    except Exception as x: print(x)
    n=lambda c_,x,y: ML.create_material_expression(m,c_,x,y)
    t=n(unreal.MaterialExpressionTextureObjectParameter,-900,0); t.set_editor_property('parameter_name','Tex'); t.set_editor_property('texture',unreal.load_asset('/Game/WildsparkPocket/Sprites/T_PocketStyle'))
    u=n(unreal.MaterialExpressionTextureCoordinate,-900,200)
    x=n(unreal.MaterialExpressionCustom,-600,0); x.set_editor_property('code',open(src+FILE).read()); x.set_editor_property('output_type',unreal.CustomMaterialOutputType.CMOT_FLOAT4); x.set_editor_property('description',LABEL)
    ins=[]
    for k in ('Tex','UV'): i=unreal.CustomInput(); i.set_editor_property('input_name',k); ins.append(i)
    x.set_editor_property('inputs',ins)
    ok+=[ML.connect_material_expressions(t,'',x,'Tex'),ML.connect_material_expressions(u,'',x,'UV')]
    rgb=n(unreal.MaterialExpressionComponentMask,-350,-60); al=n(unreal.MaterialExpressionComponentMask,-350,120)
    for e_,on in ((rgb,'rgb'),(al,'a')):
        for ch in 'rgba': e_.set_editor_property(ch,ch in on)
        ok.append(ML.connect_material_expressions(x,'',e_,''))
    ti=n(unreal.MaterialExpressionVectorParameter,-600,300); ti.set_editor_property('parameter_name','Tint'); ti.set_editor_property('default_value',unreal.LinearColor(1,1,1,1))
    sh=n(unreal.MaterialExpressionScalarParameter,-600,520); sh.set_editor_property('parameter_name','Dark'); sh.set_editor_property('default_value',0.0)
    cp=n(unreal.MaterialExpressionCollectionParameter,-600,620); cp.set_editor_property('collection',c); cp.set_editor_property('parameter_name','Shade')
    mu=n(unreal.MaterialExpressionMultiply,-400,540); om=n(unreal.MaterialExpressionOneMinus,-250,540); a=n(unreal.MaterialExpressionMultiply,-200,0); b=n(unreal.MaterialExpressionMultiply,-60,0)
    enc=n(unreal.MaterialExpressionCustom,60,0); enc.set_editor_property('code','C = saturate(C); return lerp(12.92 * C, 1.055 * pow(max(C, 1e-5), 1.0 / 2.4) - 0.055, step(0.0031308, C));'); enc.set_editor_property('output_type',unreal.CustomMaterialOutputType.CMOT_FLOAT3); enc.set_editor_property('description','Screen colors')   # the canvas does this for plain sheets but not for materials
    i=unreal.CustomInput(); i.set_editor_property('input_name','C'); enc.set_editor_property('inputs',[i])
    ok+=[ML.connect_material_expressions(sh,'',mu,'A'),ML.connect_material_expressions(cp,'',mu,'B'),ML.connect_material_expressions(mu,'',om,''),ML.connect_material_expressions(rgb,'',a,'A'),ML.connect_material_expressions(ti,'',a,'B'),ML.connect_material_expressions(a,'',b,'A'),ML.connect_material_expressions(om,'',b,'B'),
      ML.connect_material_expressions(b,'',enc,'C'),ML.connect_material_property(enc,'',unreal.MaterialProperty.MP_EMISSIVE_COLOR),ML.connect_material_property(al,'',unreal.MaterialProperty.MP_OPACITY)]
    ML.layout_material_expressions(m); ML.recompile_material(m); E.save_loaded_asset(m)
ok
