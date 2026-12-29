"""Thu vien chung: vat lieu, hinh khoi, xe, cay, nen xa, anh sang. He dia phuong: s=doc duong ve bac, t=ve phia nha (tay), z=len."""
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
    m = bpy.data.materials.new(n); m['yl'] = json.dumps(dict(c=c, c2=c2 or [x*.82 for x in c], r=rough, s=scale, b=bump, m=metal, k=kind, st=stain)); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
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
 pink=mat('VoiHong', (.66, .34, .30), (.58, .28, .25), stain=.45), pinkd=mat('VoiHongDam', (.68, .27, .29), stain=.4), cream=mat('VoiKem', (.72, .60, .40), stain=.6),
 grey=mat('VuaXam', (.42, .40, .36), (.3, .29, .26), stain=.7), white=mat('VoiTrang', (.70, .69, .65), stain=.6), orange=mat('VoiCam', (.80, .47, .25), stain=.35), yellow=mat('VoiVang', (.78, .58, .26), stain=.4),
 trim=mat('PhaoKem', (.78, .68, .56), stain=.4), brick=mat('Gach', (.42, .10, .06), (.32, .07, .045), kind='brick', bump=.6), granite=mat('DaDo', (.20, .035, .03), (.10, .02, .02), rough=.25, scale=60, bump=0),
 wood=mat('GoNau', (.075, .038, .028), (.05, .025, .02), rough=.55, scale=9), shutter=mat('CuaCuon', (.30, .30, .20), (.33, .20, .12), rough=.5, scale=2, metal=.3), steel=mat('Inox', (.55, .55, .54), rough=.3, metal=.9, bump=0),
 iron=mat('SatXam', (.33, .34, .31), (.22, .16, .12), rough=.6, scale=8), red=mat('SonDo', (.36, .055, .05), (.25, .07, .05), rough=.6), green=mat('SonXanh', (.03, .13, .06), rough=.5), baluster=mat('ConTien', (.50, .52, .28), stain=.4),
 tile=mat('NgoiDo', (.45, .09, .06), (.30, .07, .05), rough=.6), asphalt=mat('BeTongDuong', (.215, .21, .20), (.165, .16, .155), scale=38, bump=.35, stain=.35), pave=mat('VaHe', (.36, .25, .21), (.27, .2, .17), scale=6, stain=.5),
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
    def done(s, name, X=None, smooth=()):
        for m, (v, f) in s.d.items():
            me = bpy.data.meshes.new(name+'_'+str(m)); me.from_pydata(v, [], f); me.materials.append(M[m] if isinstance(m, str) else m); me.validate()
            me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(180 if m in smooth else 50))
            o = bpy.data.objects.new(me.name, me); o.matrix_world = X if X is not None else MX; S.collection.objects.link(o)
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


def bike(s, t, yaw, paint, X0=None):
    X = Matrix.Translation((s, t, .02)) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Rotation(.13, 4, 'X'); g = B()
    for x in (-.62, .62):
        P = [X @ Vector((x+.25*math.cos(k*math.tau/20), 0, .29+.25*math.sin(k*math.tau/20))) for k in range(21)]; g.tube('black', P, .04, 8); g.tube('steel', [X @ Vector((x, -.05, .29)), X @ Vector((x, .05, .29))], .08, 10)
        for k in range(6): g.tube('steel', [X @ Vector((x, 0, .29)), X @ Vector((x+.22*math.cos(k*math.pi/3), 0, .29+.22*math.sin(k*math.pi/3)))], .008, 4)
    def bx(m, a, b): g.box(m, a, b, X)
    bx('black', (-.2, -.1, .22), (.18, .1, .46)); bx(paint, (-.72, -.12, .55), (-.1, .12, .72)); bx('black', (-.66, -.13, .72), (.08, .13, .81)); bx(paint, (.02, -.09, .42), (.36, .09, .66)); bx(paint, (.36, -.2, .3), (.44, .2, .92)); bx(paint, (.34, -.11, .92), (.52, .11, 1.06)); bx('paintw', (.51, -.07, .95), (.53, .07, 1.03)); bx(paint, (-.92, -.05, .55), (-.7, .05, .62)); bx(paint, (.5, -.05, .52), (.86, .05, .57))
    for k in (-1, 1): g.tube('steel', [X @ Vector((.62, k*.07, .29)), X @ Vector((.42, k*.07, .9))], .02, 6); g.tube('black', [X @ Vector((.42, k*.1, 1.02)), X @ Vector((.36, k*.34, 1.05))], .018, 6); g.tube('black', [X @ Vector((.42, k*.22, 1.05)), X @ Vector((.42, k*.3, 1.24))], .006, 4); g.box('black', (.40, k*.3-.05, 1.22), (.43, k*.3+.05, 1.30), X)
    g.tube('steel', [X @ Vector((-.05, -.13, .28)), X @ Vector((-.75, -.15, .33))], .04, 8); g.done('XeMay', X0)
def tree(s, t, H, R0, n=26000, X0=None):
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
    g.add('leaf', V, Fc); g.box('kerb', (s-.7, t-.7, .1), (s+.7, t+.7, .3)); g.done('Cay', X0, smooth=('bark',))


def backdrop(skip):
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
        if skip(c, s, t): continue
        n += 1; a, b, _, d = [Vector((*p, 0)) for p in l['pts']]; x = (b-a).normalized(); y = (d-a).normalized(); L, dep = (b-a).length, (d-a).length; X = Matrix(((x.x, y.x, 0, a.x), (x.y, y.y, 0, a.y), (0, 0, 1, 0), (0, 0, 0, 1))); m = random.choice(FAR); fl = l['floors']
        g.box(m, (0, 0, -.1), (L, dep, fl*3.4+.3), X); g.box('shutter', (.3, -.04, 0), (L-.3, 0, 2.7), X)
        for k in range(1, fl):
            z = k*3.4; g.box('trim', (0, -.8, z), (L, 0, z+.16), X); g.box(random.choice(('trim', 'steel')), (0, -.78, z+.16), (L, -.74, z+.9), X) if random.random() < .6 else None
            for i in range(max(1, int(L/2.2))): q = L/max(1, int(L/2.2)); g.box('glass', (q*i+q*.22, -.03, z+.5), (q*i+q*.78, 0, z+2.4), X)
            for sd in (0, L): g.box('glass', (sd-.03, dep*.4, z+1), (sd+.03, dep*.55, z+2.1), X)
        if random.random() < .45: g.box('roof', (0, .5, fl*3.4+2.3), (L, dep, fl*3.4+2.38), X); [g.box('steel', (q, p, fl*3.4), (q+.06, p+.06, fl*3.4+2.3), X) for q in (.05, L-.1) for p in (.6, dep-.1)]
        elif random.random() < .6: g.lathe('steel', (L/2, dep*.6, fl*3.4+.3), [(.1, 0), (.1, .9), (.55, .95), (.55, 2.1), (.1, 2.3)], 12, X)
    g.done('NhaXa', Matrix()); print('nha xa', n)

def light():
    global cam
    # ---------- anh sang + may anh ----------
    wd = bpy.data.worlds.new('W'); S.world = wd; wd.use_nodes = True; N, L = wd.node_tree.nodes, wd.node_tree.links; bg = next((x for x in N if x.type == 'BACKGROUND'), None) or N.new('ShaderNodeBackground')
    sk = N.new('ShaderNodeTexSky')
    for k in ('MULTIPLE_SCATTERING', 'NISHITA', 'HOSEK_WILKIE'):
        try: sk.sky_type = k; break
        except TypeError: pass
    sk.sun_elevation = math.radians(42); sk.sun_rotation = math.radians(115); sk.sun_disc = False
    L.new(sk.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .15
    sun = bpy.data.objects.new('NangSang', bpy.data.lights.new('NangSang', 'SUN')); sun.data.energy = 4.6; sun.data.angle = .01; sun.data.color = (1, .87, .70); S.collection.objects.link(sun)
    az, el = math.radians(115), math.radians(42); sun.rotation_euler = (-Vector((math.sin(az)*math.cos(el), math.cos(az)*math.cos(el), math.sin(el)))).to_track_quat('-Z', 'Y').to_euler()
    cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); S.collection.objects.link(cam); S.camera = cam; cam.data.lens = 20; cam.data.clip_end = 1500
    S.render.engine = 'CYCLES'; S.cycles.samples = 28; S.cycles.use_denoising = True; S.render.resolution_x, S.render.resolution_y = 1280, 740; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast' if hasattr(S.view_settings, 'look') else 'None'
    try:
        p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices(); [setattr(d, 'use', True) for d in p.devices]; S.cycles.device = 'GPU'
    except Exception as e: print('CPU', e)
    return cam
