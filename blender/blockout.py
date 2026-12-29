"""layout.json -> khoi tho: .blend, .fbx va anh xem thu. blender -b --python blender/blockout.py"""
import bpy, json, math
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
from pathlib import Path
R = Path(__file__).resolve().parent.parent
D = json.loads((R/'data/layout.json').read_text())
(R/'build').mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

def mat(n, c, rough=.9):
    m = bpy.data.materials.new(n); m.use_nodes = True; m.diffuse_color = (*c, 1)
    b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough
    return m
M = dict(ground=mat('Dat', (.33, .31, .27)), road=mat('Duong', (.13, .13, .14)), water=mat('Nuoc', (.05, .13, .08), .08),
         kerb=mat('Ke', (.5, .48, .44)), rail=mat('LanCan', (.45, .08, .07)), lot=mat('NhaDoan', (.72, .62, .48)),
         bld=mat('NhaOSM', (.45, .55, .7)), area=mat('KhuVuc', (.75, .35, .2)), mark=mat('Moc', (1, .05, .6)))
def mesh(name, V, F, m):
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.validate(); me.materials.append(M[m])
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); return o
def ccw(P):
    a = sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(P, P[1:]+P[:1])); return P if a > 0 else P[::-1]
def tris(P):
    out = []
    for t in tessellate_polygon([[Vector((*p, 0)) for p in P]]):
        a, b, c = (P[i] for i in t)
        out.append(t if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) > 0 else t[::-1])
    return out
def prism(P, z0, z1):
    P = ccw([tuple(p) for p in P]); n = len(P)
    V = [(*p, z0) for p in P]+[(*p, z1) for p in P]
    return V, [(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]+[tuple(i+n for i in t) for t in tris(P)]
def join(parts):
    V, F = [], []
    for v, f in parts:
        k = len(V); V += v; F += [tuple(i+k for i in q) for q in f]
    return V, F
def strip(P, w, z):
    V, F = [], []
    for i, p in enumerate(P):
        a, b = P[max(i-1, 0)], P[min(i+1, len(P)-1)]; L = math.dist(a, b) or 1
        n = (-(b[1]-a[1])/L*w/2, (b[0]-a[0])/L*w/2)
        V += [(p[0]+n[0], p[1]+n[1], z), (p[0]-n[0], p[1]-n[1], z)]
        if i: F.append((2*i-2, 2*i-1, 2*i+1, 2*i))
    return V, F
def bar(a, b, z0, z1, t):
    L = math.dist(a, b) or 1; n = (-(b[1]-a[1])/L*t/2, (b[0]-a[0])/L*t/2)
    return prism([(a[0]+n[0], a[1]+n[1]), (b[0]+n[0], b[1]+n[1]), (b[0]-n[0], b[1]-n[1]), (a[0]-n[0], a[1]-n[1])], z0, z1)

# Mat dat co khoet long ao: luoi 2D rang buoc theo bo ao
from mathutils.geometry import delaunay_2d_cdt
x0, y0, x1, y1 = D['box']; m = 60
corner = [(x0-m, y0-m), (x1+m, y0-m), (x1+m, y1+m), (x0-m, y1+m)]
V2, faces = [Vector(c) for c in corner], [[0, 1, 2, 3]]
for w in D['water']:
    k = len(V2); P = ccw([tuple(p) for p in w['pts']]); V2 += [Vector(p) for p in P]; faces.append(list(range(k, k+len(P))))
v, _, f, _, _, of = delaunay_2d_cdt(V2, [], faces, 1, 1e-4)
mesh('MatDat', [(*p, 0) for p in v], [t for t, o in zip(f, of) if o == [0]], 'ground')
mesh('Duong', *join([strip(r['pts'], r['w'], .02+.002*r['w']) for r in D['roads']]), 'road')
for w in D['water']:
    P = ccw([tuple(p) for p in w['pts']])
    mesh('Nuoc_'+(w['name'] or str(w['id'])), [(*p, -1.2) for p in P], tris(P), 'water')
    E = list(zip(P, P[1:]+P[:1]))
    mesh('Ke_'+str(w['id']), *join([bar(a, b, -2.5, .12, .35) for a, b in E]), 'kerb')
    if w['name'] == 'Ao làng Yên Lã':
        parts = []
        for a, b in E:
            parts += [bar(a, b, .95, 1.0, .05), bar(a, b, .3, .35, .04)]
            L = math.dist(a, b)
            for i in range(max(1, round(L/2))):
                t = i/max(1, round(L/2)); c = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
                parts.append(bar((c[0]-.05, c[1]), (c[0]+.05, c[1]), .1, 1.1, .1))
        mesh('LanCan', *join(parts), 'rail')
mesh('NhaDoan', *join([prism(l['pts'], 0, l['floors']*3.4+.8) for l in D['lots']]), 'lot')
for b in D['buildings']: mesh('Nha_'+str(b['id']), *prism(b['pts'], 0, b['floors']*3.5), 'bld')
for a in D['areas']: mesh('Khu_'+a['name'], *prism(a['pts'], 0, .3), 'area')
# Moc chieu cao nguoi 1,65 m o bo tay ao
mesh('Moc_Nguoi', *prism([(-22, 25), (-21.6, 25), (-21.6, 25.4), (-22, 25.4)], 0, 1.65), 'mark')

bpy.ops.wm.save_as_mainfile(filepath=str(R/'build/blockout.blend'))
bpy.ops.export_scene.fbx(filepath=str(R/'build/blockout.fbx'), object_types={'MESH'}, mesh_smooth_type='FACE')

sun = bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')); sun.data.energy = 3; sun.rotation_euler = (.7, .2, .6); S.collection.objects.link(sun)
S.world = bpy.data.worlds.new('W'); S.world.use_nodes = True
bg = next((n for n in S.world.node_tree.nodes if n.type == 'BACKGROUND'), None)
if bg: bg.inputs[0].default_value = (.55, .7, .9, 1)
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); S.collection.objects.link(cam); S.camera = cam
S.render.resolution_x, S.render.resolution_y = 1400, 1100
S.render.engine = 'CYCLES'; S.cycles.samples = 24
def shot(name, loc, look, ortho=None):
    cam.location = loc; cam.rotation_euler = (Vector(look)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    cam.data.type = 'ORTHO' if ortho else 'PERSP'; cam.data.lens = 22; cam.data.clip_end = 2000
    if ortho: cam.data.ortho_scale = ortho
    S.render.filepath = str(R/f'build/{name}.png'); bpy.ops.render.render(write_still=True)
shot('tren', (30, 15, 400), (30, 15.01, 0), 420)
shot('cheo', (150, -190, 150), (20, 10, 0))
print('TRIS', sum(len(o.data.loop_triangles) or len(o.data.polygons) for o in S.objects if o.type == 'MESH'))
