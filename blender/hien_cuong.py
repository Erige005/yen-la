"""Doan bo tay ao truoc Hien Cuong, dung tay theo quan sat. He dia phuong: s=doc duong ve bac, t=ve phia nha (tay), z=len."""
import bpy, json, math, random, sys
from mathutils import Vector, Matrix
from pathlib import Path
R = Path(__file__).resolve().parent.parent
D = json.loads((R/'data/layout.json').read_text())
random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
O = Vector((-17.7, 28.6, 0))
# huong duong tai O
best = min(((abs((b[0]-a[0])*(O.y-a[1])-(b[1]-a[1])*(O.x-a[0]))/math.dist(a, b), a, b) for r in D['roads'] if r['kind'] not in ('footway', 'path') for a, b in zip(r['pts'], r['pts'][1:])
            if math.dist(a, b) > 1 and -2 < ((O.x-a[0])*(b[0]-a[0])+(O.y-a[1])*(b[1]-a[1]))/math.dist(a, b) < math.dist(a, b)+2), key=lambda q: q[0])
u = Vector((best[2][0]-best[1][0], best[2][1]-best[1][1], 0)).normalized()
if u.y < 0: u = -u
W = Vector((-u.y, u.x, 0))
MX = Matrix(((u.x, W.x, 0, O.x), (u.y, W.y, 0, O.y), (0, 0, 1, 0), (0, 0, 0, 1)))
def loc(p): v = Vector((p[0]-O.x, p[1]-O.y, 0)); return v.dot(u), v.dot(W)
pond = [loc(p) for p in next(w for w in D['water'] if w['name'] == 'Ao làng Yên Lã')['pts']]
print('ROAD off %.1f heading %.0f' % (best[0], math.degrees(math.atan2(u.x, u.y))), 'bo ao gan', sorted((round(s), round(t, 1)) for s, t in pond if -40 < s < 40 and t > -25))

# ---------- vat lieu ----------
def mat(n, c, c2=None, rough=.85, scale=3., bump=.15, metal=0, kind='noise', stain=0.):
    m = bpy.data.materials.new(n); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    b = next(x for x in N if x.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    c2 = c2 or tuple(x*.82 for x in c); tc = N.new('ShaderNodeTexCoord')
    if kind == 'brick':
        mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, math.pi/2, math.pi/2) if False else (math.pi/2, 0, 0)
        cb = N.new('ShaderNodeCombineXYZ'); sx = N.new('ShaderNodeSeparateXYZ'); ad = N.new('ShaderNodeMath')
        L.new(tc.outputs['Object'], sx.inputs[0]); L.new(sx.outputs[0], ad.inputs[0]); L.new(sx.outputs[1], ad.inputs[1]); L.new(ad.outputs[0], cb.inputs[0]); L.new(sx.outputs[2], cb.inputs[1])
        t = N.new('ShaderNodeTexBrick'); L.new(cb.outputs[0], t.inputs['Vector'])
        for k, v in {'Color1': (*c, 1), 'Color2': (*c2, 1), 'Mortar': (.42, .3, .26, 1), 'Scale': 1., 'Brick Width': .22, 'Row Height': .07, 'Mortar Size': .006}.items(): t.inputs[k].default_value = v
        col, h = t.outputs['Color'], t.outputs['Fac']
    else:
        t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 8; L.new(tc.outputs['Object'], t.inputs['Vector'])
        r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65
        r.color_ramp.elements[0].color = (*c2, 1); r.color_ramp.elements[1].color = (*c, 1); L.new(t.outputs[0], r.inputs[0]); col, h = r.outputs[0], t.outputs[0]
    if stain:  # vet am moc chay doc tuong
        mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.2, 2.2, .35); L.new(tc.outputs['Object'], mp.inputs[0])
        s = N.new('ShaderNodeTexNoise'); s.inputs['Scale'].default_value = 1.6; s.inputs['Detail'].default_value = 10; L.new(mp.outputs[0], s.inputs['Vector'])
        q = N.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position = .52; q.color_ramp.elements[1].position = .75; q.color_ramp.elements[1].color = (stain,)*3+(1,); L.new(s.outputs[0], q.inputs[0])
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; i = [k for k in x.inputs if k.type == 'RGBA']; L.new(q.outputs[0], x.inputs[0]); L.new(col, i[0]); i[1].default_value = (.12, .11, .09, 1)
        col = next(k for k in x.outputs if k.type == 'RGBA')
    L.new(col, b.inputs['Base Color'])
    if bump:
        B = N.new('ShaderNodeBump'); B.inputs['Strength'].default_value = bump; B.inputs['Distance'].default_value = .02; L.new(h, B.inputs['Height']); L.new(B.outputs[0], b.inputs['Normal'])
    return m
M = dict(
 pink=mat('VoiHong', (.80, .40, .36), (.72, .34, .31), stain=.45), pinkd=mat('VoiHongDam', (.68, .27, .29), stain=.4), cream=mat('VoiKem', (.72, .60, .40), stain=.6),
 grey=mat('VuaXam', (.42, .40, .36), (.3, .29, .26), stain=.7), white=mat('VoiTrang', (.70, .69, .65), stain=.6), orange=mat('VoiCam', (.80, .47, .25), stain=.35), yellow=mat('VoiVang', (.78, .58, .26), stain=.4),
 trim=mat('PhaoKem', (.78, .68, .56), stain=.4), brick=mat('Gach', (.42, .10, .06), (.32, .07, .045), kind='brick', bump=.6), granite=mat('DaDo', (.20, .035, .03), (.10, .02, .02), rough=.25, scale=60, bump=0),
 wood=mat('GoNau', (.075, .038, .028), (.05, .025, .02), rough=.55, scale=9), shutter=mat('CuaCuon', (.30, .30, .20), (.33, .20, .12), rough=.5, scale=2, metal=.3), steel=mat('Inox', (.55, .55, .54), rough=.3, metal=.9, bump=0),
 iron=mat('SatXam', (.33, .34, .31), (.22, .16, .12), rough=.6, scale=8), red=mat('SonDo', (.36, .055, .05), (.25, .07, .05), rough=.6), green=mat('SonXanh', (.03, .13, .06), rough=.5), baluster=mat('ConTien', (.50, .52, .28), stain=.4),
 tile=mat('NgoiDo', (.45, .09, .06), (.30, .07, .05), rough=.6), asphalt=mat('BeTongDuong', (.27, .26, .25), (.19, .185, .18), scale=5, bump=.3, stain=.5), pave=mat('VaHe', (.36, .25, .21), (.27, .2, .17), scale=6, stain=.5),
 kerb=mat('KeAo', (.36, .34, .30), stain=.8), water=mat('NuocAo', (.035, .12, .085), (.025, .09, .07), rough=.05, scale=2.2, bump=.2), pole=mat('CotDien', (.33, .31, .28), stain=.7), meter=mat('HopCongTo', (.62, .61, .55), rough=.5, stain=.4),
 black=mat('DenCaoSu', (.012, .012, .013), rough=.5, bump=0), glass=mat('Kinh', (.05, .07, .08), rough=.06, bump=0), tarp=mat('BatCam', (.85, .14, .02), (.7, .1, .02), rough=.45), sign=mat('BienDo', (.55, .01, .015), rough=.4, bump=0), ink=mat('ChuVang', (.9, .75, .1), bump=0),
 plate=mat('BienXanh', (.02, .04, .25), rough=.3, bump=0), bark=mat('VoCay', (.13, .10, .075), (.07, .055, .04), scale=12, bump=.6), leaf=mat('La', (.17, .27, .035), (.07, .15, .018), rough=.5, scale=1.5, bump=0), stone=mat('GheDa', (.42, .36, .31), (.3, .25, .22), scale=40), cloth=mat('DuVang', (.62, .52, .28)),
 roof=mat('TonXanh', (.12, .22, .33), rough=.45), paintw=mat('SonXe', (.75, .75, .74), rough=.2, bump=0), paintb=mat('SonXeDen', (.03, .03, .035), rough=.2, bump=0), ground=mat('DatNen', (.25, .23, .19)))
FAR = [mat('Xa%d' % i, c, stain=.5) for i, c in enumerate([(.66, .60, .48), (.70, .50, .32), (.60, .60, .56), (.72, .63, .36), (.45, .43, .39), (.66, .42, .36), (.52, .60, .55)])]

# ---------- hinh khoi ----------
class B:
    def __init__(s): s.d = {}
    def add(s, m, V, F):
        v, f = s.d.setdefault(m, ([], [])); k = len(v); v += [tuple(x) for x in V]; f += [tuple(i+k for i in q) for q in F]
    def box(s, m, a, b, X=None):
        (x0, x1), (y0, y1), (z0, z1) = [sorted((a[i], b[i])) for i in range(3)]
        V = [Vector(p) for p in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
        s.add(m, [X @ p for p in V] if X else V, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    def tube(s, m, P, r, n=8, r2=None):
        P = [Vector(p) for p in P]; V, F = [], []
        for i, p in enumerate(P):
            d = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized(); a = d.cross(Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))).normalized(); b = d.cross(a)
            q = r+((r2 if r2 is not None else r)-r)*i/(len(P)-1); V += [p+(a*math.cos(k*math.tau/n)+b*math.sin(k*math.tau/n))*q for k in range(n)]
            if i: F += [((i-1)*n+k, (i-1)*n+(k+1) % n, i*n+(k+1) % n, i*n+k) for k in range(n)]
        s.add(m, V, F+[tuple(range(n))[::-1], tuple(range(len(V)-n, len(V)))])
    def lathe(s, m, c, prof, n=10, X=None):
        V = [Vector((c[0]+r*math.cos(k*math.tau/n), c[1]+r*math.sin(k*math.tau/n), c[2]+z)) for r, z in prof for k in range(n)]
        s.add(m, [X @ v for v in V] if X else V, [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(len(prof)-1) for k in range(n)]+[tuple(range(n))[::-1], tuple(range(len(V)-n, len(V)))])
    def done(s, name, X=MX, smooth=()):
        for m, (v, f) in s.d.items():
            me = bpy.data.meshes.new(name+'_'+str(m)); me.from_pydata(v, [], f); me.materials.append(M[m] if isinstance(m, str) else m); me.validate()
            if m in smooth: me.shade_smooth()
            o = bpy.data.objects.new(me.name, me); o.matrix_world = X; S.collection.objects.link(o)
F = 2.7      # mat tien nha cach tam xe
BAL = [(.05, 0), (.05, .06), (.03, .1), (.06, .22), (.065, .3), (.03, .45), (.03, .5), (.05, .54), (.05, .6)]
def balus(g, s0, s1, t, z, m='baluster', rail='trim', step=.2):
    g.box(rail, (s0, t-.09, z), (s1, t+.09, z+.1)); g.box(rail, (s0, t-.1, z+.7), (s1, t+.1, z+.82))
    for i in range(int((s1-s0)/step)): g.lathe(m, (s0+step*(i+.5), t, z+.1), BAL, 8)
def xrail(g, s0, s1, t, z, h=.75):  # lan can sat hoa van cheo
    for q in (0, h): g.box('white', (s0, t-.025, z+q), (s1, t+.025, z+q+.05))
    n = max(1, round((s1-s0)/.8)); w = (s1-s0)/n
    for i in range(n):
        a = s0+i*w; g.tube('white', [(a, t, z), (a+w, t, z+h)], .016, 6); g.tube('white', [(a, t, z+h), (a+w, t, z)], .016, 6); g.box('white', (a-.02, t-.02, z), (a+.02, t+.02, z+h))
def window(g, s0, s1, z0, z1, t, leaves=4, frame='trim', panel='wood', bars=False):
    g.box(panel, (s0, t-.02, z0), (s1, t+.06, z1)); w = (s1-s0)/leaves
    for i in range(leaves):
        a = s0+i*w; H = z1-z0
        for p, q in ((.04, .24), (.28, .70), (.74, .96)):
            for k in (0, 1): g.box(panel, (a+w*(.12+.42*k), t-.05, z0+H*p), (a+w*(.46+.42*k), t-.02, z0+H*q))
        g.box(panel, (a-.012, t-.06, z0), (a+.012, t, z1))
    if frame:
        g.box(frame, (s0-.14, t-.06, z1), (s1+.14, t, z1+.12)); g.box(frame, (s0-.2, t-.1, z1-.2), (s0-.08, t, z1+.12)); g.box(frame, (s1+.08, t-.1, z1-.2), (s1+.2, t, z1+.12))

def pink_house():
    g = B(); a, b, d = -2.75, .55, 13
    g.box('pink', (a, F, 0), (b, F+d, 3.9)); g.box('brick', (a-.38, F-.12, 0), (a, F+.5, 4.2)); g.box('brick', (b, F-.12, 0), (b+.42, F+.55, 10.4))
    window(g, -2.05, -.45, 1.28, 3.2, F); g.box('trim', (-1.35, F-.1, 3.32), (-1.1, F, 3.62))
    g.box('pink', (-2.3, F-.2, 1.12), (-.2, F, 1.24)); g.box('pinkd', (-2.25, F-.15, 1.04), (-.25, F, 1.12))
    for s in (-2.1, -.45):
        for i, (w, z) in enumerate(((.18, 1.04), (.14, .93), (.10, .82), (.05, .73))): g.box('pinkd', (s-.09, F-w, z-.11), (s+.09, F, z))
    g.box('grey', (-2.55, F-.004, .62), (-2.2, F, 1.02)); g.box('grey', (-2.4, F-.005, .3), (-2.25, F, .42))
    for z, p in ((3.9, 1.15), (7.2, .8)):   # ban cong tang 2, 3
        g.box('pink', (a-.05, F-p, z), (b, F+.3, z+.22)); g.box('trim', (a-.1, F-p-.06, z+.16), (b+.02, F+.1, z+.28)); xrail(g, a, b, F-p+.05, z+.28)
        g.lathe('glass', ((a+b)/2, F-p/2, z-.05), [(.17, 0), (.17, .06)], 18); g.box('pink', (a, F+.35, z+.2), (b, F+d, z+3.3))
        window(g, -1.9, -.4, z+.25, z+2.6, F+.35, 2)
    g.box('pink', (a-.15, F-.8, 10.5), (b+.1, F+d, 10.75))
    g.add('tile', [(a-.2, F-.85, 10.75), (b+.15, F-.85, 10.75), (b+.15, F+4, 10.75), (a-.2, F+4, 10.75), ((a+b)/2, F-.4, 12), ((a+b)/2, F+4, 12)], [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5)])
    g.tube('white', [(a+.05, F-.05, .2), (a+.05, F-.05, 3.8)], .035); g.done('NhaHong')
def pink_yard():   # tuong hong + rao inox + biet thu lui sau + cay
    g = B(); a, b = .97, 8.4
    g.box('pink', (a, F, 0), (b, F+.22, 1.95)); g.box('pinkd', (a, F-.06, 1.86), (b, F+.28, 2.0))
    z0, z1, s0, s1, c = .75, 1.68, a+.5, b-.6, .16
    g.box('pinkd', (s0+c, F-.012, z0), (s1-c, F, z1)); g.box('pinkd', (s0, F-.012, z0+c), (s1, F, z1-c))
    for q in ((s0+c, z1, s1-c, z1+.04), (s0+c, z0-.04, s1-c, z0), (s0-.04, z0+c, s0, z1-c), (s1, z0+c, s1+.04, z1-c)): g.box('trim', (q[0], F-.05, q[1]), (q[2], F, q[3]))
    for z in (2.2, 2.85): g.box('steel', (a, F+.09, z), (b, F+.12, z+.04))
    s = a+.1
    while s < b: g.box('steel', (s-.03, F+.07, 2.0), (s+.03, F+.1, 3.05)); g.lathe('steel', (s, F+.085, 3.05), [(.04, 0), (.001, .1)], 4); s += .2
    g.tube('iron', [(5.6, F-.04, 1.0), (5.75, F-.08, 1.0), (5.8, F-.08, .35), (5.6, F-.06, .3)], .025); g.box('plate', (b-.38, F-.02, 1.55), (b-.18, F, 1.72))
    V = F+4.2; g.box('pink', (a, V, 0), (b+3, V+9, 7.4)); g.box('trim', (a-.1, V-1.7, 7.4), (b+3.1, V+9, 7.65))
    for z in (0, 3.5):
        g.box('pink', (a, V-1.5, z+3.2), (b, V, z+3.5))
        for i in range(4): g.lathe('pink', (a+.3+i*2.2, V-1.35, z), [(.2, 0), (.2, .2), (.14, .25), (.12, 2.9), (.2, 3.0), (.2, 3.2)], 14)
        for i in range(3):   # vom
            c = a+1.4+i*2.2; P = [(c+1.1*math.cos(k*math.pi/12), V-1.4, z+2.3+.85*math.sin(k*math.pi/12)) for k in range(13)]; g.tube('trim', P, .06, 6)
            window(g, c-.5, c+.5, z+.2, z+2.4, V, 2)
    xrail(g, a, b, V-1.4, 3.5); balus(g, a, b, V-1.4, 7.65, 'trim'); g.done('BietThuHong')
def red_gate():
    g = B(); a, b = 8.4, 11.6
    for s in (a, b-.5): g.box('granite', (s, F-.25, 0), (s+.5, F+.4, 3.0)); [g.box('trim', (s-.004, F-.254, z), (s+.504, F+.404, z+.012)) for z in (.6, 1.2, 1.8, 2.4)]
    g.box('trim', (a-.25, F-.4, 3.0), (b+.25, F+.55, 3.22)); g.box('iron', (a+.5, F, .05), (b-.5, F+.05, 2.75))
    for i in range(12): g.box('black', (a+.55+i*.18, F-.03, .15), (a+.58+i*.18, F, 2.6))
    r0, r1 = a-.6, b+.6
    for sg in (-1, 1):
        for i in range(24):
            s = r0+(r1-r0)*(i+.5)/24; g.tube('tile', [(s, F+.08+sg*1.0, 3.2), (s, F+.08, 4.05)], .075, 6)
        g.add('tile', [(r0, F+.08+sg, 3.17), (r1, F+.08+sg, 3.17), (r1, F+.08, 4.02), (r0, F+.08, 4.02)], [(0, 1, 2, 3)])
    g.tube('tile', [(r0, F+.08, 4.08), (r1, F+.08, 4.08)], .1); g.box('pave', (a, F-1.2, 0), (b, F, .1)); g.done('CongNgoi')
def orange_villa():
    g = B(); a, b = 12, 20.6
    g.box('yellow', (a, F, 0), (15.2, F+.2, 2.1)); g.box('trim', (a, F-.05, 2.1), (15.2, F+.25, 2.2))
    for s in (15.2, 18.7): g.box('brick', (s, F-.1, 0), (s+.7, F+.6, 2.9)); g.box('trim', (s-.12, F-.22, 2.9), (s+.82, F+.72, 3.08)); g.lathe('trim', (s+.35, F+.25, 3.08), [(.05, 0)]+[(.24*math.sin(k*math.pi/8), .24-.24*math.cos(k*math.pi/8)+.02) for k in range(1, 9)], 14)
    g.box('plate', (18.95, F-.12, 1.65), (19.2, F-.1, 1.85)); g.box('grey', (19.4, F+.2, 0), (19.65, F+9, 2.3)); g.box('pave', (a, F, 0), (19.4, F+5, .06))
    V = F+5; g.box('orange', (a, V, 0), (16.2, V+9, 7.4)); g.box('orange', (16.2, V+1.4, 0), (b-1, V+9, 7.4))
    for z in (3.55, 7.3): g.box('trim', (a-.1, V-.15, z), (b-.9, V+9, z+.22)); g.box('trim', (16.1, V-.1, z), (b-.9, V+1.6, z+.22)); balus(g, 16.3, b-1, V+.05, z+.22, 'trim')
    balus(g, a, 16.2, V-.02, 7.52, 'trim')
    for z in (0, 3.6):
        window(g, 13.2, 14.7, z+.9, z+2.6, V, 3); window(g, 17, 18.6, z+.2, z+2.5, V+1.4, 3)
        for s in (16.5, b-1.2): g.lathe('orange', (s, V+.1, z), [(.2, 0), (.2, .2), (.14, .25), (.13, 3.2), (.2, 3.4)], 12)
        g.tube('trim', [(17.95+1.4*math.cos(k*math.pi/12), V+.1, z+2.5+.8*math.sin(k*math.pi/12)) for k in range(13)], .07, 6)
    g.done('BietThuCam')
def beige_house():   # nha 2 tang ban cong con tien xanh, cua cuon
    g = B(); a, b = -13.2, -4.35
    g.box('grey', (b, F+.35, 0), (-3.13, F+12, 5.2)); g.box('cream', (b, F+.33, 0), (-3.13, F+.35, 3.4)); g.box('green', (-3.95, F+.2, .75), (-3.45, F+.27, 1.35))
    g.box('cream', (a, F, 0), (b, F+13, 3.7)); w = (b-a)/3
    for i in range(3):
        s = a+w*i+.2; e = a+w*(i+1)-.2; g.box('shutter', (s, F-.03, .05), (e, F, 2.85)); [g.box('shutter', (s, F-.055, .1+k*.11), (e, F-.03, .16+k*.11)) for k in range(25)]; g.box('grey', (s-.2, F-.06, 0), (s, F, 3.0))
    g.box('trim', (a, F-1.1, 3.5), (b, F+.2, 3.75)); balus(g, a, b, F-1.0, 3.75); g.box('cream', (a, F+.6, 3.7), (b, F+13, 7.1))
    for i in range(3): window(g, a+w*i+.8, a+w*(i+1)-.8, 3.8, 6.2, F+.6, 2)
    g.box('trim', (a-.1, F-1.2, 7.1), (b+.1, F+13, 7.35)); g.box('cream', (a+1, F+1.5, 7.35), (a+5, F+9, 10.3)); g.box('trim', (a+.8, F+1.2, 10.3), (a+5.2, F+9.2, 10.5)); balus(g, a, b, F-1.1, 7.35)
    g.box('meter', (a+3, F-.45, 2.95), (a+3.85, F-.1, 3.45)); g.done('NhaKem')
def shop_and_hut():
    g = B(); a, b = -19, -13.4
    g.box('white', (a, F+.05, 0), (b, F+12, 3.6)); g.box('trim', (a-.1, F-.9, 3.6), (b+.1, F+12, 3.85)); g.box('black', (a+.5, F-.0, 0), (b-.5, F+.06, 2.7)); g.box('granite', (a+.4, F-.03, 2.7), (b-.4, F+.06, 3.3))
    for i in range(16):   # cua xep
        s = a+.5+i*.14; g.box('iron', (s-.012, F-.12, 0), (s+.012, F-.08, 2.7)); [g.tube('iron', [(s, F-.1, .3*k), (s+.14, F-.1, .3*k+.3)], .008, 4) for k in range(9)]; [g.tube('iron', [(s, F-.1, .3*k+.3), (s+.14, F-.1, .3*k)], .008, 4) for k in range(9)]
    g.box('wood', (b-2.7, F-.7, 0), (b-.7, F-.1, .8))
    for i in range(60): s, t = b-2.65+random.random()*1.8, F-.68+random.random()*.45; g.box(random.choice(('sign', 'ink', 'plate', 'tarp', 'green', 'white')), (s, t, .8), (s+.16, t+.12, .83+random.random()*.12))
    g.box('cream', (a, F+1, 3.85), (b, F+12, 7)); window(g, a+1, b-1, 4.1, 6.2, F+1, 4); g.box('trim', (a-.1, F+.6, 7), (b+.1, F+12, 7.2))
    g.box('white', (-25, F-.1, 0), (-20.8, F+3.2, 3.1)); g.box('grey', (-25.2, F-.35, 3.1), (-20.6, F+3.4, 3.25)); g.box('wood', (-23.6, F-.14, 1.2), (-22.9, F-.1, 2.3)); g.box('plate', (-21.4, F-.13, 1.75), (-21.0, F-.1, 1.95))
    g.box('cream', (-34, F-.1, 0), (-25, F+.12, 1.5)); [g.box('yellow', (-33.6+i*1.75, F-.13, .45), (-32.4+i*1.75, F-.1, 1.2)) for i in range(5)]; g.box('trim', (-34, F-.16, 1.5), (-25, F+.18, 1.6))
    g.done('QuanVaNhaNho')
def north_house():
    g = B(); a, b = 22.4, 31
    g.box('grey', (a, F-.2, 0), (b, F+14, 7.6)); g.box('orange', (a+.3, F-.24, .2), (b-.3, F-.2, 3.3)); g.box('trim', (a, F-1.1, 3.5), (b, F, 3.75)); balus(g, a, b, F-1, 3.75, 'trim')
    for i in range(3): window(g, a+.9+i*2.7, a+2.4+i*2.7, 4, 6.2, F-.2, 2)
    g.box('shutter', (a+1, F-.28, 0), (b-1, F-.24, 2.8)); g.done('NhaBac')
def poles():
    g = B(); P = []
    for s in (-34, -4.7, 23.2):
        t = F-.55; g.box('pole', (s-.14, t-.12, 0), (s+.14, t+.12, 7.6)); P.append((s, t))
        for z in (6.9, 7.3): g.box('iron', (s-.05, t-.8, z), (s+.05, t+.8, z+.07))
        for k in (-.7, -.35, .35, .7): g.lathe('white', (s, t+k, 7.37), [(.04, 0), (.06, .05), (.035, .1), (.05, .15)], 8)
        for z, w in ((2.55, .5), (3.15, .6), (3.85, .45)):
            g.box('meter', (s-w/2, t-.42, z), (s+w/2, t-.12, z+.55)); [g.box('glass', (s-w/2+.06+(w/2)*i, t-.43, z+.3), (s-.05+(w/2)*i, t-.42, z+.45)) for i in (0, 1)]
        for k in range(7): g.tube('black', [(s+.1+.02*k, t-.14, 2.6), (s+.12+.03*k, t-.17-.02*k, 4.4), (s+.05*k, t-.1, 6.5)], .012, 5)
    for (s0, t0), (s1, t1) in zip(P, P[1:]):   # day chung ro
        for k in range(20):
            z = 6.2+random.random()*1.2 if k < 7 else 5.2+random.random()*.6; dt = random.uniform(-.35, .1); sag = random.uniform(.35, 1.1)
            g.tube('black', [(s0+(s1-s0)*i/16, t0+dt+(t1-t0)*i/16, z-sag*4*(i/16)*(1-i/16)) for i in range(17)], random.choice((.008, .012, .018)), 5)
    for k in range(9):
        s = random.uniform(-11, 20); g.tube('black', [(s, F-.7, 5.6), (s+.6, F-.3, 4.7), (s+.9, F+.1, 3.9)], .009, 5)
    g.done('CotDienVaDay')

pt = sorted((s, t) for s, t in pond if -45 < s < 45 and t > -25)
def edge(s):
    q = [p for p in pt if p[1] > -16] or pt
    for a, b in zip(q, q[1:]):
        if a[0] <= s <= b[0]: return a[1]+(b[1]-a[1])*(s-a[0])/max(.01, b[0]-a[0])
    return (q[0] if s < q[0][0] else q[-1])[1]
def bankside():
    g = B(); ss = [i*.5 for i in range(-70, 71)]
    for (p, q, z, m) in ((F+.6, -2.6, .0, 'asphalt'), (-2.6, None, .1, 'pave')):
        V = [x for s in ss for x in ((s, p, z), (s, edge(s) if q is None else q, z))]; g.add(m, V, [(2*i+2, 2*i, 2*i+1, 2*i+3)[::-1] for i in range(len(ss)-1)])
    V = [x for s in ss for x in ((s, edge(s)+.2, .16), (s, edge(s)-.15, .16), (s, edge(s)-.6, -2))]; g.add('kerb', V, [f for i in range(len(ss)-1) for f in ((3*i, 3*i+1, 3*i+4, 3*i+3)[::-1], (3*i+1, 3*i+2, 3*i+5, 3*i+4)[::-1])])
    g.box('kerb', (-35, -2.72, -.05), (35, -2.58, .115)); g.done('MatDuong')
    g = B(); s = -34.
    while s < 34:
        a, b = (s, edge(s)+.12), (s+2.4, edge(s+2.4)+.12); g.box('red', (a[0]-.06, a[1]-.06, .1), (a[0]+.06, a[1]+.06, 1.28)); g.lathe('red', (a[0], a[1], 1.28), [(.07, 0), (.001, .07)], 4)
        for z in (.28, 1.08): g.tube('iron', [(*a, z), (*b, z)], .022, 6)
        for i in range(1, 16): k = i/16; g.tube('iron', [(a[0]+2.4*k, a[1]+(b[1]-a[1])*k, .28), (a[0]+2.4*k, a[1]+(b[1]-a[1])*k, 1.08)], .009, 4)
        s += 2.4
    e = edge(6.2)+.2; g.box('sign', (5.4, e, .45), (6.9, e+.02, 1.15)); g.done('LanCan')
    c = bpy.data.curves.new('ChuBien', 'FONT'); c.body = 'CẤM ĐỔ RÁC\nXUỐNG AO'; c.size = .2; c.align_x = 'CENTER'; c.extrude = .004
    f = Path('/System/Library/Fonts/Supplemental/Arial Bold.ttf')
    if f.exists(): c.font = bpy.data.fonts.load(str(f))
    c.materials.append(M['ink']); o = bpy.data.objects.new('ChuBien', c); S.collection.objects.link(o); o.matrix_world = MX @ Matrix.Translation((6.15, e+.03, .84)) @ Matrix(((-1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
    g = B(); e = edge(-6)+1.5   # may tap lung-eo
    g.tube('green', [(-6, e, .1), (-6, e, 2.2)], .085, 12); g.lathe('green', (-6, e, 2.2), [(.1, 0), (.12, .08), (.02, .2)], 10)
    for k in (-1, 1):
        for j in (-.25, .25): g.tube('cream', [(-6, e+j, 1.9), (-6+k*.5, e+j, 2.0), (-6+k*.95, e+j, 1.7), (-6+k*1.0, e+j, .95), (-6+k*.7, e+j, .65)], .03, 8)
        g.box('granite', (-6+k*.45, e-.3, .5), (-6+k*.95, e+.3, .6))
    for s in (-9.5, -12.2, -15, -18.4):   # ghe da
        e = edge(s)+1.7; [g.box('stone', (s+x-.08, e-.2, .1), (s+x+.08, e+.2, .5)) for x in (-.5, .5)]; g.box('stone', (s-.75, e-.22, .5), (s+.75, e+.22, .58)); g.box('stone', (s-.75, e-.26, .58), (s+.75, e-.18, 1.0))
    g.lathe('stone', (-13.6, edge(-13.6)+2.2, .1), [(.2, 0), (.12, .1), (.12, .6), (.5, .64), (.5, .72)], 20)
    e = edge(1.5)+1.9; n = 14; V = [(.2+3.6*i/n, e-1.2+2.6*j/n, .13+.09*abs(math.sin(i*.8+j*.45))+.05*math.sin(j*.9)**2+.015*random.random()) for i in range(n+1) for j in range(n+1)]
    g.add('tarp', V, [(i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1) for i in range(n) for j in range(n)])
    e = edge(13)+2; g.tube('steel', [(13, e, .1), (13, e, 2.6)], .025); g.lathe('cloth', (13, e, 2.2), [(1.7, 0), (1.65, .06), (.9, .33), (.03, .5)], 10); g.done('DoVenAo', smooth=('tarp',))
def bike(s, t, yaw, paint):
    X = Matrix.Translation((s, t, .02)) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Rotation(.13, 4, 'X'); g = B()
    for x in (-.62, .62):
        P = [X @ Vector((x+.25*math.cos(k*math.tau/20), 0, .29+.25*math.sin(k*math.tau/20))) for k in range(21)]; g.tube('black', P, .04, 8); g.tube('steel', [X @ Vector((x, -.05, .29)), X @ Vector((x, .05, .29))], .08, 10)
        for k in range(6): g.tube('steel', [X @ Vector((x, 0, .29)), X @ Vector((x+.22*math.cos(k*math.pi/3), 0, .29+.22*math.sin(k*math.pi/3)))], .008, 4)
    def bx(m, a, b): g.box(m, a, b, X)
    bx('black', (-.2, -.1, .22), (.18, .1, .46)); bx(paint, (-.72, -.12, .55), (-.1, .12, .72)); bx('black', (-.66, -.13, .72), (.08, .13, .81)); bx(paint, (.02, -.09, .42), (.36, .09, .66)); bx(paint, (.36, -.2, .3), (.44, .2, .92)); bx(paint, (.34, -.11, .92), (.52, .11, 1.06)); bx('paintw', (.51, -.07, .95), (.53, .07, 1.03)); bx(paint, (-.92, -.05, .55), (-.7, .05, .62)); bx(paint, (.5, -.05, .52), (.86, .05, .57))
    for k in (-1, 1): g.tube('steel', [X @ Vector((.62, k*.07, .29)), X @ Vector((.42, k*.07, .9))], .02, 6); g.tube('black', [X @ Vector((.42, k*.1, 1.02)), X @ Vector((.36, k*.34, 1.05))], .018, 6); g.tube('black', [X @ Vector((.42, k*.22, 1.05)), X @ Vector((.42, k*.3, 1.24))], .006, 4); g.box('black', (.40, k*.3-.05, 1.22), (.43, k*.3+.05, 1.30), X)
    g.tube('steel', [X @ Vector((-.05, -.13, .28)), X @ Vector((-.75, -.15, .33))], .04, 8); g.done('XeMay')
def tree(s, t, H, R0, n=26000):
    g = B(); tips = []
    def grow(p, d, L, r, k):
        P = [p]
        for _ in range(4): d = (d+Vector((random.gauss(0, .13), random.gauss(0, .13), random.gauss(.04, .07)))).normalized(); P.append(P[-1]+d*L/4)
        g.tube('bark', P, r, 8 if k < 2 else 5, r*.62)
        if k >= 3: tips.extend(P[1:]); return
        a = random.random()*6.28
        for i in range(3 if k else 4): f = a+i*math.tau/(3 if k else 4)+random.gauss(0, .3); grow(P[-1], (d*.75+Vector((math.cos(f), math.sin(f), .25))*.75).normalized(), L*random.uniform(.62, .82), r*.58, k+1)
    grow(Vector((s, t, .1)), Vector((.05, -.08, 1)).normalized(), H*.36, R0, 0)
    V, Fc = [], []
    for _ in range(n):
        c = random.choice(tips)+Vector((random.gauss(0, .5), random.gauss(0, .5), random.gauss(-.05, .38))); a = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(-.3, .5))).normalized(); b = a.cross(Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1)))).normalized(); l, w = random.uniform(.07, .13), random.uniform(.03, .05)
        k = len(V); V += [c-a*l, c+b*w, c+a*l, c-b*w]; Fc.append((k, k+1, k+2, k+3))
    g.add('leaf', V, Fc); g.box('kerb', (s-.7, t-.7, .1), (s+.7, t+.7, .3)); g.done('Cay', smooth=('bark',))

for f in (pink_house, pink_yard, red_gate, orange_villa, beige_house, shop_and_hut, north_house, poles, bankside): f()
for s, h in ((-9.2, 7), (-14.5, 6.2), (-20, 6.5), (-27, 6), (11, 7.2), (17.5, 6.3), (27, 6)): tree(s, edge(s)+1.25, h, .17)
tree(6.8, F+2.2, 7, .15, 24000)
for i, s in enumerate((8.6, 9.4, 10.3, 12.2, -16.6)): bike(s, edge(s)+(3.1 if s > 0 else 2.7), 1.4+random.gauss(0, .15), ('paintb', 'paintw', 'sign', 'plate', 'paintw')[i])
bike(16.8, F+3, .4, 'paintw')
g = B(); [g.lathe('leaf', (s, F+.8, 1.9), [(.3, 0), (.5, .4), (.35, .8), (.02, 1)], 7) for s in ()]
V, Fc = [], []   # cau canh sau tuong hong
for c in (3.2, 4.3, 5.2):
    for _ in range(26):
        a = random.random()*6.28; P = [Vector((c+math.cos(a)*r, F+.95+math.sin(a)*r*.7, 1.7+1.3*math.sin(r*1.9)*random.uniform(.8, 1.1))) for r in (.05, .35, .7, 1.05)]; w = Vector((-math.sin(a), math.cos(a), 0))*.045
        k = len(V); V += [x for p in P for x in (p-w, p+w)]; Fc += [(k+2*i, k+2*i+1, k+2*i+3, k+2*i+2) for i in range(3)]
g.add('leaf', V, Fc); g.done('CayCanh')

# ---------- boi canh xa ----------
g = B(); w = next(x for x in D['water'] if x['name'] == 'Ao làng Yên Lã'); P = w['pts']; g.add('water', [(*p, -1.1) for p in P], [tuple(range(len(P)))]); Q = [Vector((*p, 0)) for p in P]; C = sum(Q, Vector())/len(Q); g.add('kerb', [x for p in Q for x in (p+(p-C).normalized()*.3+Vector((0, 0, -.05)), p+Vector((0, 0, -.05)), p+Vector((0, 0, -2)))], [f for i in range(len(Q)) for j in [(i+1) % len(Q)] for f in ((3*i, 3*i+1, 3*j+1, 3*j), (3*i+1, 3*i+2, 3*j+2, 3*j+1))]); g.box('ground', (-260, -240, -2.6), (300, 260, -2.5)); g.done('Nuoc', Matrix())
def strip(P, w, z):
    V = []
    for i, p in enumerate(P): a, b = P[max(i-1, 0)], P[min(i+1, len(P)-1)]; L = math.dist(a, b) or 1; n = (-(b[1]-a[1])/L*w/2, (b[0]-a[0])/L*w/2); V += [(p[0]+n[0], p[1]+n[1], z), (p[0]-n[0], p[1]-n[1], z)]
    return V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(P)-1)]
from mathutils.geometry import delaunay_2d_cdt
box = [(-260, -240), (300, -240), (300, 260), (-260, 260)]; V2 = [Vector(p) for p in box]+[Vector(p) for x in D['water'] for p in x['pts']]; fs, k = [[0, 1, 2, 3]], 4
for x in D['water']: n = len(x['pts']); q = list(range(k, k+n)); a = sum(p[0]*r[1]-r[0]*p[1] for p, r in zip(x['pts'], x['pts'][1:]+x['pts'][:1])); fs.append(q if a > 0 else q[::-1]); k += n
v, _, f, _, _, of = delaunay_2d_cdt(V2, [], fs, 1, 1e-4); g = B(); g.add('ground', [(*p, -.06) for p in v], [t for t, o in zip(f, of) if o == [0]])
for r in D['roads']: g.add('asphalt', *strip(r['pts'], r['w'], -.03+.002*r['w']))
g.done('NenXa', Matrix()); g = B(); n = 0
for l in D['lots']:
    c = [sum(p[i] for p in l['pts'])/4 for i in (0, 1)]; s, t = loc(c)
    if (-36 < s < 33 and 0 < t < 26) or math.dist(c, (O.x, O.y)) > 170: continue
    n += 1; a, b, _, d = [Vector((*p, 0)) for p in l['pts']]; x = (b-a).normalized(); y = (d-a).normalized(); L, dep = (b-a).length, (d-a).length; X = Matrix(((x.x, y.x, 0, a.x), (x.y, y.y, 0, a.y), (0, 0, 1, 0), (0, 0, 0, 1))); m = random.choice(FAR); fl = l['floors']
    g.box(m, (0, 0, -.1), (L, dep, fl*3.4+.3), X); g.box('shutter', (.3, -.04, 0), (L-.3, 0, 2.7), X)
    for k in range(1, fl):
        z = k*3.4; g.box('trim', (0, -.8, z), (L, 0, z+.16), X); g.box(random.choice(('trim', 'steel')), (0, -.78, z+.16), (L, -.74, z+.9), X) if random.random() < .6 else None
        for i in range(max(1, int(L/2.2))): q = L/max(1, int(L/2.2)); g.box('glass', (q*i+q*.22, -.03, z+.5), (q*i+q*.78, 0, z+2.4), X)
        for sd in (0, L): g.box('glass', (sd-.03, dep*.4, z+1), (sd+.03, dep*.55, z+2.1), X)
    if random.random() < .45: g.box('roof', (0, .5, fl*3.4+2.3), (L, dep, fl*3.4+2.38), X); [g.box('steel', (q, p, fl*3.4), (q+.06, p+.06, fl*3.4+2.3), X) for q in (.05, L-.1) for p in (.6, dep-.1)]
    elif random.random() < .6: g.lathe('steel', (L/2, dep*.6, fl*3.4+.3), [(.1, 0), (.1, .9), (.55, .95), (.55, 2.1), (.1, 2.3)], 12, X)
g.done('NhaXa', Matrix()); print('nha xa', n)
# cay ven bo ben kia
P = w['pts']; Lp = [Vector((*p, 0)) for p in P]; cen = sum(Lp, Vector())/len(Lp)
src = [o for o in S.objects if o.name.startswith('Cay_')][:2]
for i, p in enumerate(Lp):
    if loc(p)[1] < -20 and i % 2 == 0:
        q = p+(p-cen).normalized()*1.4
        for o in src:
            c = o.copy(); S.collection.objects.link(c); s0 = -9.2; base = MX @ Vector((s0, edge(s0)+1.25, 0)); c.matrix_world = Matrix.Translation((q.x, q.y, 0)) @ Matrix.Rotation(i*1.7, 4, 'Z') @ Matrix.Scale(random.uniform(.7, 1.1), 4) @ Matrix.Translation(-base) @ MX

# ---------- anh sang + may anh ----------
wd = bpy.data.worlds.new('W'); S.world = wd; wd.use_nodes = True; N, L = wd.node_tree.nodes, wd.node_tree.links; bg = next((x for x in N if x.type == 'BACKGROUND'), None) or N.new('ShaderNodeBackground')
sk = N.new('ShaderNodeTexSky')
for k in ('MULTIPLE_SCATTERING', 'NISHITA', 'HOSEK_WILKIE'):
    try: sk.sky_type = k; break
    except TypeError: pass
sk.sun_elevation = math.radians(42); sk.sun_rotation = math.radians(115); sk.sun_disc = False
L.new(sk.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .10
sun = bpy.data.objects.new('NangSang', bpy.data.lights.new('NangSang', 'SUN')); sun.data.energy = 4.6; sun.data.angle = .01; sun.data.color = (1, .87, .70); S.collection.objects.link(sun)
az, el = math.radians(115), math.radians(42); sun.rotation_euler = (-Vector((math.sin(az)*math.cos(el), math.cos(az)*math.cos(el), math.sin(el)))).to_track_quat('-Z', 'Y').to_euler()
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); S.collection.objects.link(cam); S.camera = cam; cam.data.lens = 20; cam.data.clip_end = 1500
S.render.engine = 'CYCLES'; S.cycles.samples = 28; S.cycles.use_denoising = True; S.render.resolution_x, S.render.resolution_y = 1280, 740; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast' if hasattr(S.view_settings, 'look') else 'None'
try:
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices(); [setattr(d, 'use', True) for d in p.devices]; S.cycles.device = 'GPU'
except Exception as e: print('CPU', e)
(R/'build').mkdir(exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=str(R/'build/hien_cuong.blend'))
print('FACES', sum(len(o.data.polygons) for o in S.objects if o.type == 'MESH'))
SH = {'nam': ((2.2, -1.2, 1.65), (-9, 2.2, 2.4)), 'nha': ((1.2, -3.6, 1.65), (-.2, 3, 2.9)), 'bac': ((-3.5, -.6, 1.65), (10, .4, 2.2)), 'ao': ((.5, .8, 1.65), (-4, -12, 1.5))}
only = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else SH
for n in only:
    a, b = [MX @ Vector(x) for x in SH[n]]; cam.location = a; cam.rotation_euler = (b-a).to_track_quat('-Z', 'Y').to_euler(); S.render.filepath = str(R/f'build/hc_{n}.png'); bpy.ops.render.render(write_still=True)
