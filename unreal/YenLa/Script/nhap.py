"""Nhap FBX, tao vat lieu, dung man choi. Chay: UnrealEditor-Cmd YenLa.uproject -run=pythonscript -script=.../nhap.py"""
import unreal, json, os, glob, time
R = os.path.expanduser('~/Projects/yen-la'); G = '/Game/YenLa'; T0 = time.time()
E = unreal.EditorAssetLibrary; AT = unreal.AssetToolsHelpers.get_asset_tools(); ML = unreal.MaterialEditingLibrary
def log(*a): unreal.log_warning('YENLA %.0fs ' % (time.time()-T0)+' '.join(str(x) for x in a))
def task(f, dst, opt=None):
    t = unreal.AssetImportTask(); t.filename = f; t.destination_path = dst; t.automated = True; t.replace_existing = True; t.save = False
    if opt: t.options = opt
    return t
# texture
AT.import_asset_tasks([task(R+'/build/tex/T_Nhieu.png', G+'/VatLieu')]); tex = E.load_asset(G+'/VatLieu/T_Nhieu'); tex.set_editor_property('srgb', False); tex.set_editor_property('never_stream', True); tex.set_editor_property('compression_settings', unreal.TextureCompressionSettings.TC_MASKS); log('tex', tex)
# vat lieu chung
P = G+'/VatLieu/M_Chung'
if E.does_asset_exist(P): E.delete_asset(P)
m = AT.create_asset('M_Chung', G+'/VatLieu', unreal.Material, unreal.MaterialFactoryNew()); m.set_editor_property('two_sided', True); m.set_editor_property('used_with_nanite', True)
X = lambda c, y, **k: [ex := ML.create_material_expression(m, c, -900, y)] and ([ex.set_editor_property(a, b) for a, b in k.items()], ex)[1]
C1 = X(unreal.MaterialExpressionVectorParameter, 0, parameter_name='C1', default_value=unreal.LinearColor(.5, .5, .5, 1)); C2 = X(unreal.MaterialExpressionVectorParameter, 200, parameter_name='C2', default_value=unreal.LinearColor(.4, .4, .4, 1))
SP = {n: X(unreal.MaterialExpressionScalarParameter, 400+90*i, parameter_name=n, default_value=v) for i, (n, v) in enumerate((('Nham', .8), ('TyLe', 3.), ('Am', 0.), ('Gach', 0.), ('KimLoai', 0.)))}
wp = X(unreal.MaterialExpressionWorldPosition, 900); vn = X(unreal.MaterialExpressionVertexNormalWS, 1000); to = X(unreal.MaterialExpressionTextureObjectParameter, 1100, parameter_name='Nhieu', texture=tex, sampler_type=unreal.MaterialSamplerType.SAMPLERTYPE_MASKS)
cu = ML.create_material_expression(m, unreal.MaterialExpressionCustom, -450, 300); cu.set_editor_property('output_type', unreal.CustomMaterialOutputType.CMOT_FLOAT4)
INP = [('P', wp), ('Nr', vn), ('Tex', to), ('A1', C1), ('A2', C2), ('Nham', SP['Nham']), ('TyLe', SP['TyLe']), ('Am', SP['Am']), ('Gach', SP['Gach'])]; L = []
for n, _ in INP: ci = unreal.CustomInput(); ci.set_editor_property('input_name', n); L.append(ci)
cu.set_editor_property('inputs', L); cu.set_editor_property('code', '''float3 p = P/100.0; float3 n = abs(Nr);
float2 uv = n.z > 0.6 ? p.xy : (n.x > n.y ? p.yz : p.xz);
float t = min(max(TyLe, 0.05), 14.0); float2 ur = float2(uv.x*0.83-uv.y*0.56, uv.x*0.56+uv.y*0.83);
float4 a = Texture2DSample(Tex, TexSampler, uv*t/8.0);
a.r = lerp(a.r, lerp(Texture2DSample(Tex, TexSampler, ur*t*0.37/8.0).r, Texture2DSample(Tex, TexSampler, ur*0.043).r, 0.5), TyLe > 10.0 ? 0.65 : 0.3);
float4 b = 0.5*(Texture2DSample(Tex, TexSampler, uv*1.7)+Texture2DSample(Tex, TexSampler, ur*0.61));
float3 c = lerp(A2.rgb, A1.rgb, smoothstep(0.35, 0.65, a.r));
float2 g = uv/float2(0.22, 0.07); g.x += 0.5*fmod(abs(floor(g.y)), 2.0);
float2 q = frac(g); float2 fw = float2(0.028, 0.09);
float mo = 1.0-step(fw.x, q.x)*step(fw.y, q.y)*step(q.x, 1.0-fw.x)*step(q.y, 1.0-fw.y);
float rn = frac(sin(dot(floor(g), float2(12.99, 78.23)))*43758.5);
c = lerp(c, lerp(lerp(A2.rgb, A1.rgb, rn), float3(0.42, 0.30, 0.26), mo), Gach);
float2 su = n.z > 0.6 ? uv/9.0 : float2(uv.x/3.6, uv.y/20.0);
float st = smoothstep(0.52, 0.78, Texture2DSample(Tex, TexSampler, su).g)*Am;
c = lerp(c, float3(0.12, 0.11, 0.09), st);
c *= lerp(0.88, 1.1, b.b);
return float4(c, saturate(Nham+(b.b-0.5)*0.22*step(0.15, Nham)));''')
for n, ex in INP: ML.connect_material_expressions(ex, '', cu, n) or log('NOI LOI', n)
rgb = ML.create_material_expression(m, unreal.MaterialExpressionComponentMask, -150, 200); [rgb.set_editor_property(k, v) for k, v in dict(r=True, g=True, b=True, a=False).items()]; al = ML.create_material_expression(m, unreal.MaterialExpressionComponentMask, -150, 400); [al.set_editor_property(k, v) for k, v in dict(r=False, g=False, b=False, a=True).items()]
ML.connect_material_expressions(cu, '', rgb, ''); ML.connect_material_expressions(cu, '', al, ''); ML.connect_material_property(rgb, '', unreal.MaterialProperty.MP_BASE_COLOR); ML.connect_material_property(al, '', unreal.MaterialProperty.MP_ROUGHNESS); ML.connect_material_property(SP['KimLoai'], '', unreal.MaterialProperty.MP_METALLIC); ML.recompile_material(m); log('M_Chung')
VL = json.load(open(R+'/build/vat_lieu.json')); MI = {}
for n, v in VL.items():
    p = G+'/VatLieu/'+n; i = E.load_asset(p) if E.does_asset_exist(p) else AT.create_asset(n, G+'/VatLieu', unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(i, m)
    [ML.set_material_instance_vector_parameter_value(i, k, unreal.LinearColor(*v[q], 1)) for k, q in (('C1', 'c'), ('C2', 'c2'))]; [ML.set_material_instance_scalar_parameter_value(i, k, x) for k, x in (('Nham', max(.08, v['r'])), ('TyLe', min(v['s'], 40)), ('Am', v['st']), ('Gach', 1. if v['k'] == 'brick' else 0.), ('KimLoai', v['m']))]; MI[n] = i
    if n.endswith('_NuocAo'): [ML.set_material_instance_vector_parameter_value(i, k, unreal.LinearColor(*q, 1)) for k, q in (('C1', (.012, .062, .048)), ('C2', (.008, .045, .036)))]; ML.set_material_instance_scalar_parameter_value(i, 'Nham', .1); ML.set_material_instance_scalar_parameter_value(i, 'TyLe', .5)
log('vat lieu', len(MI))
E.save_directory(G+'/VatLieu', False, True)
# mesh
pipe = unreal.InterchangeGenericAssetsPipeline(); pipe.material_pipeline.set_editor_property('import_materials', False); pipe.material_pipeline.texture_pipeline.set_editor_property('import_textures', False); pipe.mesh_pipeline.set_editor_property('build_nanite', True); pipe.mesh_pipeline.set_editor_property('collision', False)
cp = pipe.common_meshes_properties; log('normal mac dinh', cp.get_editor_property('recompute_normals')); cp.set_editor_property('recompute_normals', False); ov = unreal.InterchangePipelineStackOverride(); ov.add_pipeline(pipe)
F = sorted(glob.glob(R+'/build/fbx/*.fbx')); 
for k in range(0, len(F), 25): AT.import_asset_tasks([task(f, G+'/Khoi', ov) for f in F[k:k+25]]); log('nhap', min(k+25, len(F)), '/', len(F))
SM = [E.load_asset(a) for a in E.list_assets(G+'/Khoi', True)]; SM = [s for s in SM if isinstance(s, unreal.StaticMesh)]; log('mesh', len(SM)); thieu = set()
for s in SM:
    n = s.get_name()
    for i, sl in enumerate(s.static_materials):
        k = str(sl.material_slot_name) if str(sl.material_slot_name) in MI else str(sl.imported_material_slot_name)
        if k in MI: s.set_material(i, MI[k])
        else: thieu.add(k)
    va = not any(q in n for q in ('_la_', '_chu_', '_nuoc')); bs = s.get_editor_property('body_setup'); bs and bs.set_editor_property('collision_trace_flag', unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE if va else unreal.CollisionTraceFlag.CTF_USE_SIMPLE_AS_COMPLEX)
log('gan xong, thieu', list(thieu)[:8]); E.save_directory(G, False, True)
log('XONG NHAP')
