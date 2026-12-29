"""Ghep vong_ao + cho + pho_dinh thanh mot ban do. Bo nen trung, soat cho giap ranh."""
import bpy, sys
from pathlib import Path
from mathutils import Vector
R = Path(__file__).resolve().parent.parent
bpy.ops.wm.open_mainfile(filepath=str(R/'build/vong_ao.blend')); S = bpy.context.scene
def tag(objs, k):
    for o in objs: o['khu'] = k
tag([o for o in S.objects if o.type in ('MESH', 'FONT', 'CURVE')], 'ao')
for f, k in (('cho', 'cho'), ('pho_dinh', 'pho')):
    with bpy.data.libraries.load(str(R/f'build/{f}.blend')) as (a, b): b.objects = [n for n in a.objects if n not in ('Cam', 'NangSang')]
    new = [o for o in b.objects if o and o.type in ('MESH', 'FONT', 'CURVE')]; [S.collection.objects.link(o) for o in new]; tag(new, k)
bpy.context.view_layer.update()
for o in list(S.objects):   # nen dat trung lap
    if o.get('khu') in ('cho', 'pho') and o.type == 'MESH' and o.name.split('.')[0] in ('DuongCho_ground', 'DuongPho_ground'): bpy.data.objects.remove(o)
for n, dz in (('DuongPho_nhuaduong', -.004), ('DuongCho_nhuaduong', .003), ('DuongPho_uot', -.002)):
    for o in S.objects:
        if o.name.split('.')[0] == n: o.location.z += dz
import json
seen = {}
for o in S.objects:   # gop vat lieu trung tham so
    if o.type not in ('MESH', 'FONT', 'CURVE'): continue
    for sl in o.material_slots:
        m = sl.material
        if m and 'yl' in m: k = m['yl']; sl.material = seen.setdefault(k, m)
VL = {}
for i, (k, m) in enumerate(seen.items()): m.name = 'YL_%03d_%s' % (i, m.name.split('.')[0]); VL[m.name] = json.loads(k)
(R/'build/vat_lieu.json').write_text(json.dumps(VL, ensure_ascii=False)); print('VAT LIEU', len(VL))
def bb(o): P = [o.matrix_world @ Vector(c) for c in o.bound_box]; return [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]
print('OBJ', {k: sum(1 for o in S.objects if o.get('khu') == k) for k in ('ao', 'cho', 'pho')}, 'MAT', len(bpy.data.materials))
cam = S.camera; cam.data.type = 'ORTHO'; cam.data.clip_end = 900; S.cycles.samples = 12
bpy.ops.wm.save_as_mainfile(filepath=str(R/'build/yen_la.blend'))
S.render.resolution_x, S.render.resolution_y = 1500, 1100
for n, x, y, sc in (('ghep_toan', 25, 25, 420), ('ghep_giap', 45, 58, 130)): cam.location = (x, y, 300); cam.rotation_euler = (0, 0, 0); cam.data.ortho_scale = sc; S.render.filepath = str(R/f'build/{n}.png'); bpy.ops.render.render(write_still=True)
