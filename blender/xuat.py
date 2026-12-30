"""yen_la.blend -> FBX theo o 24 m cho Unreal. Tach: than, la, nuoc."""
import bpy, math, json, collections, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; CHI = __import__('os').environ.get('CHI_O_BO'); O = R/('build/fbx_sua' if CHI else 'build/fbx'); O.mkdir(exist_ok=True); [f.unlink() for f in O.glob('*.fbx')]
bpy.ops.wm.open_mainfile(filepath=str(R/'build/yen_la.blend')); S = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get()
_b = R/'nha-toi/bo_khoi.txt'; BO = tuple(_b.read_text().split()) if _b.exists() else (); SUA = set()   # tien to doi tuong bo qua khi xuat
G = collections.defaultdict(lambda: ([], [], [], [], {}))   # verts, faces, mat, smooth, slot
NEN = ('DuongQuanhAo', 'MatDuong', 'DuongCho', 'DuongPho', 'SanDinhChua', 'NenDat', 'Ao_')
for o in S.objects:
    if o.type not in ('MESH', 'FONT', 'CURVE') or o.name in ('Cam',): continue
    me = o.evaluated_get(dg).to_mesh()
    if not me.polygons: continue
    M = o.matrix_world; flip = M.determinant() < 0; V = [M @ v.co for v in me.vertices]; base = o.name
    names = [s.material.name if s.material else 'none' for s in o.material_slots] or ['none']
    cx = sum(v.x for v in V)/len(V); cy = sum(v.y for v in V)/len(V); big = max(max(v.x for v in V)-min(v.x for v in V), max(v.y for v in V)-min(v.y for v in V)) > 40; chu = o.type == 'FONT'
    mp = {}
    if base.startswith(BO): SUA.add('o_%d_%d' % (cx//24, cy//24)); continue
    for p in me.polygons:
        n = names[min(p.material_index, len(names)-1)]; ten = n.split('_', 2)[-1]
        if ten == 'NuocAo': key = 'nuoc'
        elif ten in ('La', 'HoaGiay', 'HoaVang') and not chu: c = V[p.vertices[0]]; key = 'la_%d_%d' % (c.x//48, c.y//48)
        elif base.startswith(NEN): key = 'nen_'+base.split('_')[0].split('.')[0]
        else: c = V[p.vertices[0]] if big else None; X, Y = (c.x, c.y) if big else (cx, cy); key = ('chu' if chu else 'o')+'_%d_%d' % (X//24, Y//24)
        vs, fs, ms, sm, sl = G[key]
        q = []
        for i in p.vertices:
            j = mp.get((key, i))
            if j is None: j = mp[(key, i)] = len(vs); vs.append(V[i])
            q.append(j)
        fs.append(q[::-1] if flip else q); ms.append(sl.setdefault(n, len(sl))); sm.append(p.use_smooth)
    # canh sac
    o.evaluated_get(dg).to_mesh_clear()
for o in list(S.objects): bpy.data.objects.remove(o)
if CHI: G = {k: v for k, v in G.items() if k in SUA}
print('BO QUA', SUA); T = 0; objs = []
for k, (vs, fs, ms, sm, sl) in G.items():
    me = bpy.data.meshes.new('YL_'+k.replace('-', 'm')); me.from_pydata(vs, [], fs); [me.materials.append(bpy.data.materials[n]) for n in sl]; me.polygons.foreach_set('material_index', ms); me.polygons.foreach_set('use_smooth', sm); me.validate(); 
    if not k.startswith('la'):   # tach dinh o canh sac de Unreal khong bo tron
        import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.split_edges(bm, edges=[e for e in bm.edges if len(e.link_faces) != 2 or e.calc_face_angle(4) > math.radians(48)]); bm.to_mesh(me); bm.free()
    T += sum(len(f)-2 for f in fs); o = bpy.data.objects.new(me.name, me); S.collection.objects.link(o); objs.append(o)
print('KHOI', len(objs), 'TAM GIAC', T, 'slot max', max(len(o.data.materials) for o in objs))
for o in objs:
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.export_scene.fbx(filepath=str(O/f'{o.name}.fbx'), use_selection=True, object_types={'MESH'}, mesh_smooth_type='OFF', use_mesh_modifiers=False, add_leaf_bones=False, bake_anim=False, apply_scale_options='FBX_SCALE_UNITS', axis_forward='-Z', axis_up='Y')
