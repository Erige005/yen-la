"""Cho Yen La: pho Yen La tu WinMart toi gan nga tu Nguyen Phi Y Lan. x=doc pho ve dong, y=ve bac, goc o giua cho (so 73)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
random.seed(11)
h = math.radians(111); U = Vector((math.sin(h), math.cos(h), 0)); Nn = Vector((-U.y, U.x, 0)); C0 = Vector((115, 44, 0))
NF = Matrix(((U.x, Nn.x, 0, C0.x), (U.y, Nn.y, 0, C0.y), (0, 0, 1, 0), (0, 0, 0, 1))); SF = NF @ Matrix.Rotation(math.pi, 4, 'Z')   # SF: x'=-x, y'=-y
def flat(n, c, r=.5): M[n] = mat(n, c, rough=r, bump=0); return n
for n, c in dict(do=(.62, .02, .02), dodam=(.35, .03, .03), vang=(.85, .55, .03), cam=(.85, .25, .03), xanhduong=(.03, .12, .5), xanhla=(.03, .3, .06), xanhnon=(.12, .6, .1), trang=(.8, .8, .77), den=(.02, .02, .02), hongnhat=(.75, .4, .45),
                 cachua=(.7, .05, .02), camqua=(.85, .33, .02), xoai=(.65, .5, .05), rau=(.08, .28, .03), dua=(.05, .16, .03), thanhlong=(.7, .03, .18), khoai=(.36, .22, .1), da=(.55, .33, .22), toc=(.015, .012, .01), quan=(.05, .06, .1), aoxam=(.3, .36, .42), non=(.75, .65, .42), lam=(.45, .5, .56), bia=(.45, .28, .12)).items(): flat(n, c)
M['baxanh'] = mat('BatXanh', (.03, .10, .55), (.02, .07, .4), rough=.4); M['baxam'] = mat('BatXam', (.30, .28, .26), stain=.3); M['duxam'] = mat('DuXam', (.36, .35, .35), stain=.2); M['dukem'] = mat('DuKem', (.6, .5, .36), stain=.2); M['dutim'] = mat('DuTim', (.22, .2, .32))
M['ton'] = mat('TonXanhLa', (.05, .22, .16), (.04, .16, .13), rough=.4, stain=.5); M['kiot'] = mat('KiotXanh', (.035, .09, .06), (.03, .07, .05), rough=.6, stain=.5); M['nhalam'] = mat('NhaXanhXam', (.42, .48, .55), stain=.4); M['dao'] = mat('NhaDao', (.78, .55, .38), stain=.4)
FONT = None
for f in ('/System/Library/Fonts/Supplemental/Arial Bold.ttf',):
    if Path(f).exists(): FONT = bpy.data.fonts.load(f)
def text(t, x, y, z, w, hh, m, X):   # chu huong ve phia -y, nam gon trong khung w x hh
    c = bpy.data.curves.new('Chu', 'FONT'); c.body = t; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .006; c.resolution_u = 2
    if FONT: c.font = FONT
    c.materials.append(M[m]); o = bpy.data.objects.new('Chu', c); S.collection.objects.link(o); bpy.context.view_layer.update(); k = min(w/max(o.dimensions.x, .01), hh/max(o.dimensions.y, .01))
    o.matrix_world = X @ Matrix.Translation((x, y, z)) @ Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))) @ Matrix.Scale(k, 4)
def sign(g, x0, x1, y, z0, z1, bg, lines, X):   # lines: (chu, mau, ti le cao)
    g.box(bg, (x0, y-.1, z0), (x1, y, z1)); g.box('steel', (x0-.03, y-.08, z0-.03), (x1+.03, y+.02, z0)); g.box('steel', (x0-.03, y-.08, z1), (x1+.03, y+.02, z1+.03)); tot = sum(l[2] for l in lines); z = z1
    for t, m, k in lines: hh = (z1-z0)*k/tot; text(t, (x0+x1)/2, y-.11, z-hh/2, (x1-x0)*.92, hh*.72, m, X); z -= hh
ICO = None
def ball(g, m, c, r, sq=1):
    p = (1+5**.5)/2; q = 1/math.sqrt(1+p*p); V = [(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p), (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)]
    F_ = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    g.add(m, [(c[0]+a*q*r, c[1]+b*q*r, c[2]+d*q*r*sq) for a, b, d in V], F_)
def tray(g, x, y, z, m, r=.07, w=.55, d=.4, basket='trang'):   # khay hoa qua xep cao dan
    g.box(basket, (x-w/2, y-d/2, z), (x+w/2, y+d/2, z+.05))
    for k in range(3):
        W, D_ = w-.1-k*.14, d-.08-k*.12; nx, ny = max(1, int(W/(2*r))), max(1, int(D_/(2*r)))
        for i in range(nx):
            for j in range(ny): ball(g, m, (x-W/2+(i+.5)*W/nx+random.gauss(0, .008), y-D_/2+(j+.5)*D_/ny+random.gauss(0, .008), z+.07+r*.7+k*r*1.3), r*random.uniform(.9, 1.05))
def greens(g, x, y, z, n=26, s=.3):
    V, Fc = [], []
    for _ in range(n):
        a = random.random()*6.28; b = Vector((x+random.gauss(0, s*.5), y+random.gauss(0, s*.35), z)); d = Vector((math.cos(a)*.16, math.sin(a)*.16, random.uniform(.05, .18))); w = Vector((-math.sin(a), math.cos(a), 0))*.05; k = len(V); V += [b-w*.4, b+w*.4, b+d+w, b+d-w]; Fc.append((k, k+1, k+2, k+3))
    g.add('rau', V, Fc)
def basket(g, x, y, z, m, r=.22, hh=.25): g.lathe(m, (x, y, z), [(r*.75, 0), (r, hh), (r*.94, hh), (r*.7, .03)], 14)
def umbrella(g, x, y, m, r=1.6, z=2.25, tilt=0):
    X = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(tilt, 4, 'X'); g.tube('steel', [X @ Vector((0, 0, .1)), X @ Vector((0, 0, z+.45))], .022, 6); g.lathe('black', (x, y, 0), [(.28, 0), (.28, .13), (.05, .15)], 14)
    n = 8; V = [X @ Vector((0, 0, z+.5))]; Fc = []
    for ring, (q, dz) in enumerate(((.55, .33), (1, 0), (1.0, -.16))):
        V += [X @ Vector((r*q*math.cos(k*math.tau/n), r*q*math.sin(k*math.tau/n), z+dz)) for k in range(n)]
    Fc = [(0, 1+k, 1+(k+1) % n) for k in range(n)]+[(1+j*n+k, 1+(j+1)*n+k, 1+(j+1)*n+(k+1) % n, 1+j*n+(k+1) % n) for j in (0, 1) for k in range(n)]; g.add(m, V, Fc)
    for k in range(n): g.tube('steel', [X @ Vector((0, 0, z+.1)), X @ Vector((r*.6*math.cos(k*math.tau/n), r*.6*math.sin(k*math.tau/n), z+.27))], .007, 4)
def tarp(g, m, x0, x1, y0, y1, z0, z1, sag=.18):   # bat cang tu (y0,z0) ra (y1,z1)
    n = 10; V = [(x0+(x1-x0)*i/n, y0+(y1-y0)*j/n, z0+(z1-z0)*j/n-sag*math.sin(math.pi*i/n)*math.sin(math.pi*j/n)-.03*math.sin(i*2.1)) for i in range(n+1) for j in range(n+1)]
    g.add(m, V, [(i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1) for i in range(n) for j in range(n)])
    for x in (x0, x1): g.tube('bia', [(x, y1, 0), (x, y1, z1+.05)], .025, 6)
def person(g, x, y, yaw, top, hat=False, sit=False, bend=0.):   # nguoi khong mat
    X = Matrix.Translation((x, y, -.42 if sit else 0)) @ Matrix.Rotation(yaw, 4, 'Z'); T = lambda P: [X @ Vector(p) for p in P]; b = bend
    for k in (-1, 1):
        leg = [(0, k*.09, .88), (.38, k*.12, .86), (.40, k*.12, .47)] if sit else [(0, k*.09, .88), (.03+.06*k, k*.1, .46), (-.02+.1*k, k*.1, .06)]
        g.tube('quan', T(leg), .075, 8, .05); f = leg[-1]; g.box('den', (f[0]-.06, f[1]-.045, f[2]-.06), (f[0]+.17, f[1]+.045, f[2]+.02), X); g.tube(top, T([(.02+b*.5, k*.19, 1.38-b*.12), (.06+b*.5, k*.25, 1.12-b*.1)]), .05, 8, .042); g.tube('da', T([(.06+b*.5, k*.25, 1.12-b*.1), (.26+b*.6, k*.2, .98-b*.1)]), .036, 8, .03)
    for z0, z1, r0, r1 in ((.86, 1.12, .15, .155), (1.12, 1.42, .155, .17)): g.tube(top, T([((z0-.86)*b, 0, z0), ((z1-.86)*b, 0, z1-b*.08)]), r0, 12, r1)
    hx, hz = b*.62, 1.6-b*.14; g.tube('da', T([(hx-.02, 0, hz-.2), (hx, 0, hz-.08)]), .05, 8); c = X @ Vector((hx, 0, hz)); ball(g, 'da', c, .108, 1.2); ball(g, 'toc', X @ Vector((hx-.025, 0, hz+.035)), .115, 1.1)
    if hat: g.lathe('non', X @ Vector((hx, 0, hz+.04)), [(.24, 0), (.01, .17)], 18)
def house(x0, x1, y, fl, m, X, win='wood', bal='trim', dep=12, tr='trim', open_=True, hh=3.4):   # tang tren + khung tang tret
    g = B(); g.box(m, (x0, y+1.6 if open_ else y, 0), (x1, y+dep, 3.5)); g.box(m, (x0, y, 0), (x0+.25, y+1.7, 3.5)); g.box(m, (x1-.25, y, 0), (x1, y+1.7, 3.5)); g.box(m, (x0, y, 3.2), (x1, y+dep, 3.5))
    for k in range(1, fl):
        z = 3.5+(k-1)*hh; g.box(m, (x0, y+.1, z), (x1, y+dep, z+hh)); g.box(tr, (x0, y-.95, z), (x1, y+.2, z+.18)); n = max(1, round((x1-x0)/2.6)); w = (x1-x0)/n
        if bal == 'x': xrail(g, x0, x1, y-.88, z+.18)
        elif bal: balus(g, x0, x1, y-.86, z+.18, bal)
        for i in range(n): window(g, x0+w*i+.55, x0+w*(i+1)-.55, z+.25, z+2.5, y+.1, 2 if w < 3 else 4, tr, win)
    g.box(tr, (x0-.08, y-.6, 3.5+(fl-1)*hh), (x1+.08, y+dep, 3.72+(fl-1)*hh)); g.done('Nha', X)

# ================= mat duong =================
YC = [(-75, -5.5), (-52, -1.7), (0, 0), (26, 0), (52, .7), (78, 3.1), (90, 4.6)]
def yc(x):
    for (a, p), (b, q) in zip(YC, YC[1:]):
        if a <= x <= b: return p+(q-p)*(x-a)/(b-a)
    return YC[0][1] if x < 0 else YC[-1][1]
g = B(); xs = [i*1. for i in range(-75, 88)]
M['nhuaduong'] = mat('NhuaDuong', (.135, .13, .125), (.10, .098, .095), scale=55, bump=.35, stain=.5); M['uot'] = mat('VetNuoc', (.085, .082, .08), rough=.42, bump=0); M['viahe'] = mat('ViaHeCu', (.24, .22, .20), (.17, .155, .14), scale=7, stain=.75)
NGO = lambda x, sd: (sd < 0 and -42.5 <= x < -30.5) or (sd > 0 and 18 <= x < 24.5) or (sd < 0 and x >= 67)
for a, b, z, m, sd in ((-4.2, 4.2, .02, 'nhuaduong', 0), (4.2, 11, .14, 'viahe', 1), (-11, -4.2, .14, 'viahe', -1)):
    V = [v for x in xs for v in ((x, yc(x)+a, z), (x, yc(x)+b, z))]; g.add(m, V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(len(xs)-1) if not (sd and NGO(xs[i], sd))])
for sd in (-1, 1): [g.box('kerb', (x, yc(x)+sd*4.2-.09, 0), (x+.97, yc(x)+sd*4.2+.09, .16)) for x in xs if not NGO(x, sd)]
g.box('nhuaduong', (-42.5, -46, -.1), (-30.5, -3.6, .018)); g.box('nhuaduong', (18, 3.6, -.1), (24.5, 40, .018)); g.box('nhuaduong', (62, -60, -.1), (110, 60, .01)); g.box('ground', (-120, -80, -.3), (120, 80, -.12))
for x in (23.5, 24.6, 25.7, 26.8, 27.9, 54, 55.1, 56.2, 57.3, 58.4): g.box('vang', (x, yc(x)-3.9, .024), (x+.3, yc(x)+3.9, .027))
for _ in range(46):   # vet nuoc loang mep sap
    x = random.uniform(-14, 60); sd = random.choice((-1, 1)); y = yc(x)+sd*random.uniform(2.6, 4.0); n = 14; g.add('uot', [(x+random.uniform(.5, 1.0)*(1.1*math.cos(k*math.tau/n)), y+random.uniform(.5, 1.0)*(.45*math.sin(k*math.tau/n)), .0235) for k in range(n)], [tuple(range(n))])
for x in (-55, 5, 33): g.lathe('iron', (x, yc(x)-.6, .02), [(.38, 0), (.38, .006)], 24)
for _ in range(260): x = random.uniform(-14, 70); s = random.choice((-1, 1)); g.box(random.choice(('rau', 'trang', 'khoai', 'xanhnon')), (x, s*random.uniform(3, 8), .15), (x+random.uniform(.03, .13), s*random.uniform(3, 8) if 0 else s*5, .155)) if 0 else ball(g, random.choice(('rau', 'rau', 'khoai', 'trang')), (x, yc(x)+s*random.uniform(3.4, 7), .15), random.uniform(.015, .045), .3)
g.done('DuongCho', NF)

# ================= phia bac =================
Y = 7.5
def lot(x0, x1, y, m, X, dep, z): b = B(); b.box(m, (x0, y, 0), (x1, y+dep, z)); b.done('Nha', X)
house(-76.5, -70.5, Y+4, 3, 'dao', NF, 'songgo' if 'songgo' in M else 'wood', 'orange'); lot(-84, -76.8, Y, 'white', NF, 14, 10)
house(-65, -60.3, Y, 4, 'nhalam', NF, 'glass', None); house(-60.3, -56.4, Y, 4, 'grey', NF, 'glass', 'trim'); house(-56.4, -52.4, Y, 4, 'cream', NF, 'glass', None); house(-52.4, -47.4, Y, 4, 'cream', NF, 'wood', 'cream'); house(-47.4, -42.6, Y, 3, 'orange', NF, 'wood', 'trim')
house(-42.6, -37.8, Y, 3, 'orange', NF, 'lam', 'orange'); house(-37.8, -32, Y, 3, 'dodam', NF, 'wood', 'orange'); house(-32, -27, Y, 3, 'yellow', NF, 'wood', 'x'); house(-27, -22.6, Y, 3, 'white', NF, 'lam', 'x'); house(-22.6, -18.4, Y, 3, 'cream', NF, 'lam', 'trim'); house(-18.4, -14.4, Y, 3, 'cream', NF, 'lam', 'trim'); house(-14.4, -9, Y, 3, 'cream', NF, 'cam', 'trim'); house(-9, -4, Y, 1, 'grey', NF); house(-4, 2.6, Y, 1, 'grey', NF); house(2.6, 9.6, Y, 3, 'dao', NF, 'cam', 'x'); house(9.6, 17.4, Y, 3, 'nhalam', NF, 'glass', None, 14)
g = B(); s = lambda *a: sign(g, *a, NF)
s(-64.9, -60.4, Y-1.1, 2.7, 4.1, 'xanhduong', [('TRUNG TÂM CHĂM SÓC RĂNG MIỆNG', 'trang', .6), ('NHA KHOA GIA ĐÌNH', 'trang', 1.3)]); g.lathe('xanhla', (-64.4, Y-1.2, 3.2), [(.01, 0), (.2, .02), (.2, .3), (.01, .32)], 12); g.box('shutter', (-64.2, Y+.2, .5), (-61, Y+.25, 2.7)); [s(x, x+.55, Y+.1, .5, 2.6, 'xanhduong', [(a, 'trang', 1) for a in t]) for x, t in ((-64.9, ('SỨ', 'THẨM', 'MỸ')), (-60.95, ('CẤY', 'GHÉP', 'IMPLANT')))]; [g.box('pave', (-65, Y-.35*(3-i), 0), (-60.3, Y+.3, .14*(i+1)+.1)) for i in range(3)]; s(-65.6, -65.1, Y-1.3, 7.5, 10.4, 'xanhduong', [('RĂNG', 'trang', 1), ('HÀM', 'trang', 1), ('MẶT', 'trang', 1)])
s(-60.2, -56.5, Y-1.1, 2.6, 3.7, 'den', [('LÂM ANH MOBILE', 'trang', 1)]); s(-59, -56.5, Y-1.0, 4.4, 5.5, 'xanhduong', [('vinaphone', 'trang', 1)]); s(-60.1, -59.4, Y-.1, .3, 2.5, 'den', [('ĐIỆN', 'trang', 1), ('THOẠI', 'trang', 1), ('PHỤ KIỆN', 'trang', 1)])
s(-56.3, -52.5, Y-1.1, 2.7, 3.9, 'do', [('Ánh Nguyệt', 'vang', .5), ('PHOTOCOPY', 'trang', 1.4)])
s(-52.3, -47.5, Y-1.2, 3.9, 5.4, 'xanhla', [('NHÀ THUỐC HIẾU NGHĨA', 'trang', 1.6), ('ĐẠT CHUẨN GPP', 'trang', .7)]); s(-52.3, -47.5, Y-.9, 2.5, 3.8, 'vang', [('NHÀ THUỐC', 'dodam', .7), ('HIẾU NGHĨA', 'dodam', 1.3)]); g.box('vang', (-51, Y+.1, .1), (-48.6, Y+.15, 2.5))
s(-47.3, -42.7, Y-1.2, 3.0, 4.2, 'trang', [('BÁNH KẸO - NƯỚC NGỌT', 'cam', .7), ('Đại Lý Hà Chi', 'do', 1)]); s(-31.6, -27.2, Y-.7, 2.9, 3.6, 'dodam', [('BAKERY', 'vang', 1)])
g.box('shutter', (-42, Y, 0), (-38.4, Y+.05, 2.9)); [g.box('ton', (-42, Y-.03, .1+k*.13), (-38.4, Y, .17+k*.13)) for k in range(21)]; g.box('dodam', (-37.6, Y-.05, 0), (-32.2, Y+.05, 3.1)); g.box('wood', (-36.3, Y-.1, .1), (-33.5, Y-.04, 2.6)); [g.box('glass', (x, Y-.12, .9), (x+.8, Y-.09, 2.3)) for x in (-36, -34.6)]; g.add('orange', [(-38.2, Y-1.3, 3.2), (-31.6, Y-1.3, 3.2), (-34.9, Y-1.3, 5), (-38.2, Y, 3.2), (-31.6, Y, 3.2), (-34.9, Y, 5)], [(0, 1, 2), (0, 3, 4, 1), (1, 4, 5, 2), (0, 2, 5, 3)]); g.tube('dodam', [(-37.4, Y-1.35, 3.45), (-34.9, Y-1.35, 4.75), (-32.4, Y-1.35, 3.45), (-37.4, Y-1.35, 3.45)], .05, 6); [g.tube('dodam', [(-34.9+k*q*.4+.22*math.cos(a*.6), Y-1.34, 3.75+.14*(3-q)+.2*math.sin(a*.6)) for a in range(11)], .025, 5) for q in range(1, 4) for k in (-1, 1)]
[g.tube('den', [(x, Y-2.2, 3.1), (x, Y-.1, 3.7)], .02, 4) for x in (-32+i*.5 for i in range(11))]; g.box('den', (-32, Y-2.25, 3.05), (-27, Y-2.2, 3.15)); g.box('glass', (-31.6, Y-1.5, .14), (-30.4, Y-.8, 1.4)); g.box('dodam', (-31.6, Y-1.52, .14), (-30.4, Y-1.5, .6)); g.box('white', (-26.6, Y, 0), (-23, Y+.05, 2.9)); g.box('shutter', (-22.2, Y, 0), (-18.8, Y+.05, 2.8))
s(-18.3, -14.5, Y-1.5, 2.9, 4.7, 'cam', [('Quỳnh Chi', 'do', 1.3), ('SỮA - BỈM - MẸ VÀ BÉ', 'dodam', .6)]); s(-14.3, -9.1, Y-1.3, 2.9, 5.0, 'den', [('Thời Trang Nam', 'hongnhat', .6), ('Vượng Phát', 'do', 1.4), ('BÁN BUÔN QUẦN ÁO NAM NỮ, TRẺ EM', 'trang', .5)]); tarp(g, 'dukem', -15.5, -9.2, Y-1.2, Y-4.2, 2.85, 2.3, .12)
V, Fc = [], []   # gian cay xanh truoc hang son
for _ in range(9000): c = Vector((random.uniform(-9.4, -4.2), Y-1.6+random.gauss(0, .5), 3.6+random.gauss(0, .55)-.12*abs(random.gauss(0, 1)))); a = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(-.4, .5))).normalized()*.11; b = a.cross(Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1)))).normalized()*.045; k = len(V); V += [c-a, c+b, c+a, c-b]; Fc.append((k, k+1, k+2, k+3))
g.add('leaf', V, Fc)
# hang nhua + Son Ha
s(-8.9, -6.6, Y-1.0, 2.5, 3.6, 'hongnhat', [('SƠN HÀ', 'dodam', 1), ('SƠN CAO CẤP', 'dodam', .6)]); s(-6.6, -4.1, Y-1.0, 2.5, 3.6, 'do', [('LẮP MÙA CHỐNG NÓNG', 'trang', 1), ('ÉP BIỂN - BỌC YÊN', 'trang', 1)])
s(-3.2, 1.6, Y-1.5, 3.3, 6.2, 'dodam', [('Cửa Hàng Tổng Hợp', 'trang', .5), ('SƠN HÀ', 'trang', 1.5), ('HÀNG SẮT DÂN DỤNG', 'trang', .8), ('CUỐC XẺNG - DAO XÂY - BAY XÂY', 'trang', .7), ('BÀN XOA - XE RÙA CÁC LOẠI', 'trang', .7), ('QUE HÀN - CÁC LOẠI KHÓA', 'trang', .7)])
tarp(g, 'cam', -6, 2.6, Y-.2, Y-2.6, 3.25, 2.9, .1); s(3, 6.4, Y-1.6, 2.5, 4.0, 'vang', [('HỖ TRỢ GIẢM', 'do', .6), ('CHOLESTEROL', 'do', 1), ('NGĂN NGỪA MỠ MÁU', 'do', .8)]); s(6.4, 9.6, Y-1.6, 2.5, 4.0, 'do', [('TẠP HÓA', 'trang', .6), ('HỒNG XUYẾN', 'trang', 1.2)]); s(9.8, 17.2, Y-1.5, 2.6, 3.9, 'trang', [('Tường Thu', 'xanhduong', .7), ('CỬA HÀNG BÁCH HÓA TỔNG HỢP', 'do', 1)]); g.box('steel', (11, Y, .1), (15.6, Y+.06, 2.5)); [g.box('grey', (11, Y-.03, .15+k*.12), (15.6, Y, .22+k*.12)) for k in range(19)]; [g.box('cam', (3.2+i*3.2, Y-.9, 3.9+3.4*q), (5.9+i*3.2, Y-.86, 6.2+3.4*q)) for i in range(2) for q in range(2)]
g.tube('bia', [(2.9, Y-1.7, 2.4), (2.9, Y-1.9, 6.6)], .025); g.lathe('vang', (3.42, Y-2.08, 5.72), [(.01, 0), (.13, .02), (.01, .04)], 5); g.add('do', [(2.95, Y-1.9, 6.4), (3.9, Y-2.1, 5.7), (3.7, Y-2.0, 5.1), (2.95, Y-1.88, 5.5)], [(0, 1, 2, 3)]); g.done('BienBac', NF)
g = B()
for i in range(60): basket(g, random.uniform(-8.8, -4.5), Y-random.uniform(.2, 2.6), .14+random.choice((0, .2, .4)), random.choice(('do', 'xanhduong', 'xanhnon', 'vang', 'hongnhat')), random.uniform(.15, .3), random.uniform(.12, .35))
for i in range(8): c = (-8.8+i*.6, Y-2.1, 2.05+.1*(i%3)); g.lathe('do', c, [(.05, 0), (.17, .1), (.17, .2), (.05, .3)], 10)
for i in range(16): x = -3.2+i*.33; m = random.choice(('vang', 'xanhnon', 'trang', 'vang')); g.lathe(m, (x, Y-1.5, 2.3+.12*math.sin(i)), [(.09, 0), (.12, .16), (.05, .24)], 8); g.tube('steel', [(x, Y-1.5, 2.5), (x, Y-1.5, 2.8)], .005, 4)
g.tube('bia', [(-6, Y-1.5, 2.8), (2.4, Y-1.5, 2.85)], .03)
for i in range(14): x = -4.6+random.random()*1.5; g.tube('bia', [(x, Y-1.1, .14), (x+random.gauss(0, .1), Y-.7, 1.7)], .014, 5); g.lathe('non', (x, Y-1.1, .14), [(.1, 0), (.03, .35)], 6)
for k in range(9): g.tube('black', [(-5.4+.62*math.cos(a*.33), Y-2.7+.12*math.sin(k), .75+.62*math.sin(a*.33)) for a in range(20)], .018, 5)
for i in range(3): basket(g, -4.1, Y-2.3, .14+i*.28, 'xanhduong', .26, .32)
for x in (.9, 2.0):   # xe rua
    g.add('do', [(x-.35, Y-2.9, .75), (x+.35, Y-2.9, .75), (x+.35, Y-1.9, .75), (x-.35, Y-1.9, .75), (x-.2, Y-2.6, .4), (x+.2, Y-2.6, .4), (x+.2, Y-2.1, .4), (x-.2, Y-2.1, .4)], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); g.tube('black', [(x, Y-3.0+.2*math.cos(a*.33), .34+.2*math.sin(a*.33)) for a in range(20)], .035, 6); [g.tube('steel', [(x+k*.25, Y-3, .4), (x+k*.3, Y-1.3, .8)], .016, 5) for k in (-1, 1)]
for z in range(6): [g.box('xanhnon', (3.6, Y-3.2+q, .2+z*.11), (4.8, Y-3.17+q, .27+z*.11)) for q in (0, .8)]; [g.box('xanhnon', (3.6+q, Y-3.2, .2+z*.11), (3.63+q, Y-2.4, .27+z*.11)) for q in (0, 1.17)]
PACK = ('do', 'vang', 'cam', 'xanhduong', 'trang', 'hongnhat', 'xanhla', 'dodam')
for r in range(7):   # tap hoa: goi hang xep bac thang
    for i in range(30): x = 3.2+i*.21; g.box(random.choice(PACK), (x, Y-1.7+r*.28, .16+r*.24), (x+.18, Y-1.5+r*.28, .16+r*.24+random.uniform(.12, .22)))
for r in range(6):
    for i in range(70): x = -60+i*.33; g.box(random.choice(PACK), (x, Y+1.35, .3+r*.38), (x+.26, Y+1.6, .3+r*.38+random.uniform(.12, .3))) if -60.3 < x < -42.8 or -32 < x < -27.2 or -18 < x < -9.2 else None
g.done('HangBac', NF)
# khoang cho troi phia bac: o, sap, nha tom xanh
g = B(); g.box('ton', (25.5, 14, 0), (40, 30, 3.6)); g.add('ton', [(25, 13.4, 3.6), (40.5, 13.4, 3.6), (40.5, 22, 5.6), (25, 22, 5.6), (40.5, 30.6, 3.6), (25, 30.6, 3.6)], [(0, 1, 2, 3), (3, 2, 4, 5)]); g.box('ton', (44, 17, 0), (56, 30, 3.4)); g.add('ton', [(43.5, 16.4, 3.4), (56.5, 16.4, 3.4), (56.5, 23, 5), (43.5, 23, 5), (56.5, 30.6, 3.4), (43.5, 30.6, 3.4)], [(0, 1, 2, 3), (3, 2, 4, 5)]); g.box('nhalam', (8, 24, 0), (18, 36, 11)); g.box('nhalam', (6.8, 22.8, 11), (19.2, 37.2, 11.4))
tarp(g, 'baxanh', 26, 29, 11.5, 7.6, 3, 2.6, .12); SOC = [('trang', 'xanhduong')[i % 2] for i in range(14)]; [g.add(m, [(29+i*.5, 11.6, 3.1), (29.5+i*.5, 11.6, 3.1), (29.5+i*.5, 6.4, 2.35), (29+i*.5, 6.4, 2.35)], [(0, 1, 2, 3)]) for i, m in enumerate(SOC)]; tarp(g, 'cam', 40, 43.6, 11, 7.4, 2.8, 2.4, .1); tarp(g, 'ton', 44, 49, 11.5, 7.2, 2.9, 2.4, .1); tarp(g, 'xanhla', 49.2, 54.6, 11.8, 7.4, 3.1, 2.5, .15); [g.tube('bia', [(x, 7, .1), (x, 7, 2.5)], .035, 6) for x in (29.2, 32.5, 35.8)]
s2 = lambda *a: sign(g, *a, NF); s2(41, 44.2, 6.9, .5, 1.35, 'vang', [('BÁN BÚN CÂN', 'do', 1), ('LÒNG LỢN SẠCH', 'do', 1)]); g.box('ton', (41, 6.95, .14), (46, 7.9, 1.4)); s2(29.2, 31.4, 6.35, 2.05, 2.4, 'vang', [('CHUYÊN HOA QUẢ', 'do', 1)])
# rang Ha Quynh o goc nga tu
g.box('kiot', (57.5, 9.4, 0), (69, 17, 3.2)); [g.box('ton', (57.6+i*.24, 9.34, .1), (57.66+i*.24, 9.4, 3)) for i in range(47)]; s2(57.6, 68.4, 9.1, 3.1, 4.4, 'do', [('TRUNG TÂM CHĂM SÓC RĂNG', 'trang', .8), ('HÀ QUỲNH', 'vang', 1.2)]); g.add('baxam', [(56.8, 6.8, 4.3), (69.8, 6.8, 4.3), (69.8, 17.5, 5.6), (56.8, 17.5, 5.6)], [(0, 1, 2, 3)]); s2(68.5, 69.1, 9.0, .2, 3.0, 'do', [('NHA', 'trang', 1), ('KHOA', 'trang', 1)]); s2(58, 60.8, 6.9, .4, 1.4, 'hongnhat', [('CHUYÊN THỊT LỢN', 'dodam', 1)]); g.box('steel', (58, 6.95, .14), (60.8, 7.8, 1.45)); s2(61.6, 64.6, 6.7, .4, 1.4, 'vang', [('GIÒ CHẢ', 'xanhla', 1.2), ('CHUYÊN CUNG CẤP CÁC LOẠI', 'do', .5)]); g.box('steel', (61.6, 6.75, .14), (64.6, 7.6, 1.45)); g.box('glass', (69.6, 7.4, .3), (71, 8.4, 1.6)); [umbrella(g, x, 7.4, m, 1.75, 2.15) for x, m in ((59.4, 'dukem'), (63.2, 'lam'))]
# chan chieu phu hang o nga ba cho trong
for x, y, m in ((18.6, 3.2, 'baxam'), (20.2, 3.9, 'xanhduong'), (21.8, 3.0, 'dukem'), (19.6, 5.4, 'nau' if 'nau' in M else 'bia'), (23, 4.6, 'baxam')):
    n = 9; V = [(x-.95+1.9*i/n, y-.6+1.2*j/n, .03+.42*max(0, 1-((i/n-.5)*2)**4)*max(0, 1-((j/n-.5)*2)**4)+random.uniform(0, .05)) for i in range(n+1) for j in range(n+1)]; g.add(m, V, [(i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1) for i in range(n) for j in range(n)])
for i, x in enumerate((19, 22.6, 26, 45.5, 49.2, 53, 57)): umbrella(g, x, 7.4+random.uniform(-.7, .8), ('dukem', 'duxam', 'duxam', 'dukem', 'duxam', 'dukem', 'duxam')[i], random.uniform(1.5, 1.95), random.uniform(2.0, 2.3), random.uniform(-.08, .08))
FRUIT = [('cachua', .045), ('camqua', .055), ('xoai', .065), ('dua', .075), ('thanhlong', .07), ('khoai', .05), ('rau', .055), ('trang', .04)]
def stall(g, x0, x1, y, step=.62, rows=3, ground=False):
    if not ground: g.box('bia', (x0, y-.5, .62), (x1, y+.75, .67)); [g.box('bia', (x, q, .14), (x+.05, q+.05, .62)) for x in (x0+.05, x1-.1) for q in (y-.45, y+.65)]
    x = x0+step/2
    while x < x1-.2:
        for r in range(rows):
            m, rr = random.choice(FRUIT); z = .2+r*.13 if ground else .68+r*.1
            if m == 'rau': greens(g, x, y-.3+r*.43, z, 34); 
            else: tray(g, x, y-.3+r*.43, z, m, rr)
            if ground: g.box('den', (x-.26, y-.48+r*.43, .14), (x+.26, y-.12+r*.43, z))
        x += step
for x0, x1, y, gr in ((18, 21, 6.6, 0), (22, 24.8, 6.8, 1), (25.4, 28.4, 6.6, 0), (30, 35.5, 6.6, 1), (37, 42.6, 7.8, 0), (44.5, 47.5, 6.7, 0), (48.4, 51.4, 6.9, 1), (52, 55, 6.8, 0), (56.2, 59.5, 7, 1)): stall(g, x0, x1, y, ground=bool(gr))
g.done('ChoBac', NF)

# ================= phia nam (he SF: x'=-x) =================
g = B(); t = lambda *a: sign(g, *a, SF)
g.box('do', (43, Y-.2, 0), (50.6, Y+13, 3.3)); g.box('do', (42.8, Y-.7, 3.0), (50.8, Y+.2, 5.2)); g.box('vang', (42.8, Y-.75, 2.85), (50.8, Y+.2, 3.05)); g.box('do', (42.6, Y-.7, 3.0), (42.8, Y+7, 5.2)); g.box('grey', (42.95, Y+4, 0), (43, Y+13, 3.3)); text('WinMart+', 46.8, Y-.73, 4.3, 5.4, .95, 'trang', SF); text('TƯƠI NGON THƯỢNG HẠNG!', 47.4, Y-.73, 3.45, 4.2, .24, 'trang', SF); text('WinMart+', 42.58, Y+2.6, 4.2, 4.8, .85, 'trang', SF @ Matrix.Translation((42.58, Y+2.6, 0)) @ Matrix.Rotation(-math.pi/2, 4, 'Z') @ Matrix.Translation((-42.58, -Y-2.6, 0)))
for a, b in ((43.6, 46.6), (47.2, 50.1)): g.box('glass', (a, Y-.24, .2), (b, Y-.2, 2.5)); [g.box(random.choice(PACK), (a+.15+i*.7, Y-.27, 1), (a+.65+i*.7, Y-.24, 1.9)) for i in range(4)]; g.box('do', (a, Y-.3, 2.5), (b, Y-.2, 2.85))
for i in range(5): g.tube('steel', [(43.6+i*1.7, Y-.3, 5.2), (43.6+i*1.7, Y-1.1, 5.8)], .02, 5); g.box('den', (43.45+i*1.7, Y-1.25, 5.75), (43.75+i*1.7, Y-1.05, 5.9))
[g.box('steel', (42.2, Y+8+k*1.4, 2.3), (42.9, Y+9+k*1.4, 3.0)) for k in (0, 1)]; [g.box('bia', (43.4+i*2.3, Y-1.9, .7), (45.2+i*2.3, Y-1, .76)) or [g.box('bia', (43.4+i*2.3+q, Y-1.9, .14), (43.46+i*2.3+q, Y-1.84, .7)) for q in (0, 1.7)] for i in range(2)]; [g.box('xanhduong', (50.9+a, Y-1.6+b, .3+z*.12), (52+a-.05, Y-1.57+b, .38+z*.12)) for z in range(6) for a in (0,) for b in (0, .7)]
# sua bim Quynh Chi, nha cap 4 cu, nha 2 tang dai kinh, van phong pham, chao dinh duong
g.box('trangt' if 'trangt' in M else 'white', (51, Y+.3, 0), (56, Y+12, 3.2)); g.box('black', (51.6, Y+.25, .15), (55.6, Y+.32, 2.8)); g.add('dodam', [(50.8, Y-1.6, 3.1), (56.2, Y-1.6, 3.1), (56.2, Y+3, 4.6), (50.8, Y+3, 4.6)], [(0, 1, 2, 3)]); g.box('pave', (51, Y-3, .145), (56, Y+.3, .16)); t(52.3, 54.4, Y-2.7, .25, 2.0, 'xanhduong', [('Quỳnh Chi', 'vang', .7), ('SỮA - BỈM', 'trang', 1), ('Mẹ và Bé', 'vang', .7)])
g.box('moc' if 'moc' in M else 'grey', (56, Y+.5, 0), (60, Y+11, 3)); g.box('black', (57, Y+.45, .1), (58.6, Y+.5, 2.5)); g.add('baxam', [(55.9, Y-1.7, 2.75), (60.3, Y-1.7, 2.75), (60.3, Y+4, 3.8), (55.9, Y+4, 3.8)], [(0, 1, 2, 3)]); g.box('glass', (58.6, Y-1.7, .2), (60, Y-1.1, 1.3)); g.box('trang', (58.55, Y-1.72, .14), (60.05, Y-1.05, .3)); g.box('ton', (56.2, Y-2.6, .14), (58.2, Y-1.6, 1.0)); g.box('baxanh', (60.4, Y-2.4, .14), (63.6, Y-.8, 1.35))
g.box('white', (60, Y+.2, 0), (67, Y+13, 7)); g.box('glass', (60.6, Y+.14, 4.3), (66.4, Y+.2, 6.3)); [g.box('steel', (60.6+i*.48, Y+.1, 4.3), (60.66+i*.48, Y+.15, 6.3)) for i in range(13)]; [g.box('pinkd', a, b) for a, b in (((60, Y+.1, 6.8), (67, Y+.2, 7)), ((60, Y+.1, 3.7), (67, Y+.2, 3.85)))]; g.add('ton', [(60, Y-1.6, 2.8), (67, Y-1.6, 2.8), (67, Y+.3, 3.3), (60, Y+.3, 3.3)], [(0, 1, 2, 3)])
g.box('cream', (67, Y, 0), (72, Y+12, 10.2)); t(67.1, 71.9, Y-1.2, 2.7, 4.0, 'xanhduong', [('CỬA HÀNG TẠP HÓA', 'trang', 1), ('VĂN PHÒNG PHẨM', 'trang', 1)]); [ball(g, random.choice(PACK), (random.uniform(67.2, 71.8), Y-random.uniform(1.3, 1.8), random.uniform(1.8, 2.6)), random.uniform(.12, .22)) for _ in range(44)]; [g.box(random.choice(PACK), (x, Y-1.7+k*.3, .14+k*.28), (x+.3, Y-1.42+k*.3, .4+k*.28)) for x in (67.2+i*.33 for i in range(14)) for k in range(5)]
g.box('ton', (72, Y+.3, 0), (77, Y+11, 5.6)); t(72.2, 76.8, Y-1.1, 2.7, 3.7, 'vang', [('CHÁO DINH DƯỠNG', 'dodam', 1)]); g.box('black', (72.6, Y+.25, .1), (76.4, Y+.32, 2.6)); t(73, 74.2, Y-3, .2, 1.9, 'vang', [('CHÁO', 'do', 1.2), ('DINH DƯỠNG', 'do', .6)])
# thegioisua
g.box('cam', (20.2, Y, 0), (30.3, Y+7, 3.6)); g.box('cam', (20, Y-.8, 3.2), (30.5, Y+.1, 5.2)); g.box('cam', (30.3, Y-.8, 3.2), (30.5, Y+7, 5.2)); text('thegioisua', 23.8, Y-.82, 4.2, 5.4, .9, 'xanhduong', SF); g.lathe('trang', (28.6, Y-.4, 3.55), [(.01, 0)]+[(.62*math.sin(k*math.pi/10), .62-.62*math.cos(k*math.pi/10)) for k in range(1, 11)], 18)
for a, b in ((20.8, 22.6), (23.2, 26.8), (27.4, 29.8)): g.box('glass' if b-a > 2 else 'dukem', (a, Y-.05, .2), (b, Y, 2.9)); b-a > 2 and [g.box(random.choice(('trang', 'xanhduong', 'hongnhat')), (a+.2+i*.8, Y-.08, .9), (a+.8+i*.8, Y-.05, 1.8)) for i in range(int((b-a)/.85))]
[g.box('xanhduong', (x, Y-1, .5), (x+.35, Y-.65, .56)) or [g.tube('xanhduong', [(x+a, Y-.98+b, .14), (x+a, Y-.98+b, .5)], .016, 4) for a in (.04, .31) for b in (.04, .31)] for x in (24, 24.7)]
g.done('DayNam', SF)
# NHA VANG 6 tang mai vom, ban cong cong, cong cham tro
M['davang'] = mat('DaVang', (.50, .36, .18), (.30, .20, .10), scale=5, bump=1.2, stain=.3); M['vangkim'] = mat('CongVang', (.42, .27, .08), (.22, .13, .04), rough=.35, scale=12, bump=.8, metal=.5); M['kemsang'] = mat('KemSang', (.74, .69, .58), stain=.25)
g = B(); a, b = 8.6, 19.4; d = Y+3.2; c = (a+b)/2; g.box('davang', (a+.6, d, 0), (b-.6, d+15, 7)); g.box('kemsang', (a+.9, d+.6, 7), (b-.9, d+15, 20.4))
for z in (3.6, 7): n = 24; g.add('davang', [(a+.2+(b-a-.4)*i/n, d-(1.1+.5*math.sin(math.pi*i/n)), z+q) for q in (0, .5) for i in range(n+1)]+[(a+.2+(b-a-.4)*i/n, d+.6, z+q) for q in (0, .5) for i in range(n+1)], [(i, i+1, i+n+2, i+n+1) for i in range(n)]+[(n+1+i, n+2+i, 3*(n+1)+i+1, 3*(n+1)+i) for i in range(n)]+[(i+1, i, 2*(n+1)+i, 2*(n+1)+i+1) for i in range(n)])
for x in (a+1, c-.35, c+.35, b-1): g.lathe('kemsang', (x, d+.35, 7.5), [(.42, 0), (.42, .4), (.3, .5), (.27, 11.6), (.42, 11.9), (.46, 12.4)], 18)
for x in (a+.9, a+3.2, c+2.2-.6, b-1.2): g.lathe('davang', (x, d-.4, 0), [(.42, 0), (.42, .4), (.3, .5), (.3, 3), (.42, 3.5)], 14)
for k in range(3):   # ban cong cong
    z = 8.2+k*3.5
    for cx in ((a+c)/2+.15, (b+c)/2-.15):
        R_ = 1.75; A = [(cx+R_*math.cos(math.pi+i*math.pi/16), d+.7+R_*.8*math.sin(math.pi+i*math.pi/16)) for i in range(17)]; g.add('kemsang', [(x, y, z+q) for q in (-.28, 0) for x, y in A], [(i, i+1, i+18, i+17) for i in range(16)]+[tuple(range(17, 34)), tuple(range(17))[::-1]])
        for q, rr in ((.12, .035), (1.0, .05)): g.tube('vangkim', [(x, y, z+q) for x, y in A], rr, 6)
        for (x, y), (x2, y2) in zip(A, A[1:]): g.tube('dodam', [(x, y, z+.1), (x+(x-cx)*.09, y+(y-d-.7)*.09, z+.45), (x, y, z+1)], .028, 5); g.tube('vangkim', [(x, y, z+.15), (x2, y2, z+.95)], .016, 4); g.tube('vangkim', [(x2, y2, z+.15), (x, y, z+.95)], .016, 4)
        g.box('wood', (cx-1, d+.55, z+.05), (cx+1, d+.62, z+2.5)); g.tube('kemsang', [(cx+1.15*math.cos(q*math.pi/12), d+.52, z+2.5+.5*math.sin(q*math.pi/12)) for q in range(13)], .1, 6)
g.box('kemsang', (a+.4, d-.4, 20.2), (b-.4, d+15.3, 20.9)); [g.box('kemsang', (a+.8, d+.5, 7+3.4*k), (b-.8, d+15.1, 7.25+3.4*k)) for k in range(1, 4)]
for sx in (a+.9, b-.9): [g.box('glass', (sx-.04, d+2+i*2.6, 8+3.4*k), (sx+.04, d+3.2+i*2.6, 9.9+3.4*k)) or g.tube('vang', [(sx, d+1.95+i*2.6, 8+3.4*k), (sx, d+1.95+i*2.6, 9.9+3.4*k), (sx, d+2.6+i*2.6, 10.4+3.4*k), (sx, d+3.25+i*2.6, 9.9+3.4*k), (sx, d+3.25+i*2.6, 8+3.4*k)], .07, 5) for i in range(5) for k in range(4)]
g.lathe('kemsang', (c, d+5, 20.9), [(3.3, 0), (3.3, 2.4), (3.6, 2.5)], 24); g.lathe('nhalam', (c, d+5, 23.4), [(3.4, 0), (3.25, 1.1), (2.6, 2.3), (1.5, 3.1), (.3, 3.6), (.2, 4.5), (.02, 5.3)], 24); [g.box('glass', (c+3.32*math.cos(q*math.pi/6)-.35, d+5+3.32*math.sin(q*math.pi/6)-.35, 21.4), (c+3.32*math.cos(q*math.pi/6)+.35, d+5+3.32*math.sin(q*math.pi/6)+.35, 22.9)) for q in range(12)]
# cong sat vang cham tro
y0 = Y+.1; [g.box('davang', (x-.35, y0-.3, 0), (x+.35, y0+.4, 3.6)) or g.lathe('davang', (x, y0+.05, 3.6), [(.4, 0), (.42, .2), (.2, .5), (.02, .9)], 12) for x in (a, a+3, b-3.2, b)]
for x0, x1, h0 in ((a+.35, a+2.65, 3.3), (a+3.35, c, 3.0), (c, b-3.55, 3.0), (b-2.85, b-.35, 3.3)):
    g.box('vangkim', (x0, y0, .1), (x1, y0+.05, .9)); [g.box('vangkim', (x, y0-.02, .1), (x+.07, y0+.07, h0)) for x in (x0, x1-.07)]; w = x1-x0
    for i in range(int(w/.42)):
        for j in range(5): cx, cz = x0+.25+i*.42, 1.1+j*.44; g.tube('vangkim', [(cx+(.05+.014*q)*math.cos(q*.7), y0+.02, cz+(.05+.014*q)*math.sin(q*.7)) for q in range(12)], .022, 5); ball(g, 'vangkim', (cx, y0-.01, cz), .05)
    g.tube('vangkim', [(x0+w*q/12, y0+.02, h0+.45*math.sin(math.pi*q/12)) for q in range(13)], .05, 6)
g.done('NhaVang', SF)
# day ki-ot mai ton xanh
g = B(); a, b = -66, 8
for x0 in range(a, b, 3):
    m = random.choice(('kiot', 'kiot', 'kiot', 'kiot', 'black')); g.box('kiot', (x0, Y+1.2, 0), (x0+.12, Y+5, 3)); g.box(m, (x0+.12, Y+1.3+random.choice((0, 0, .9)), .1), (x0+3, Y+5, 2.9)); [g.box('kiot', (x0+.2+i*.28, Y+1.26, .1), (x0+.24+i*.28, Y+1.31, 2.8)) for i in range(10)] if m == 'kiot' else None
n = int((b-a)/.19); V = [v for i in range(n+1) for z in [(.03 if i % 2 else 0)] for v in ((a+i*.19, Y-.6, 2.85+z), (a+i*.19, Y+5.4, 3.55+z))]; g.add('ton', V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n)])
for x in range(a, b, 6): g.box('steel', (x, Y-.5, 0), (x+.07, Y-.43, 2.9))
for x0, x1, m, z in ((-9.5, -3.5, 'baxanh', 2.35), (-3.2, 1.0, 'baxam', 2.2), (-31, -25.5, 'cam', 2.3), (-37.5, -32.5, 'baxam', 2.3), (-42.5, -38.5, 'xanhla', 2.4)): tarp(g, m, x0, x1, Y-.5, Y-3.1, 2.9, z, .22)
[g.add(('trang', 'xanhduong')[i % 2], [(1.4+i*.5, Y-.5, 2.98), (1.9+i*.5, Y-.5, 2.98), (1.9+i*.5, Y-2.6, 2.58), (1.4+i*.5, Y-2.6, 2.58)], [(3, 2, 1, 0)]) for i in range(13)]; q = lambda *k: sign(g, *k, SF)
q(1.6, 8, Y-2.65, 2.1, 2.55, 'vang', [('HOA QUẢ SẠCH', 'do', 1)]); q(-4.4, -1.7, Y-2.3, .45, 1.0, 'vang', [('LÒNG LỢN SẠCH', 'do', 1)]); g.box('grey', (-4.4, Y-2.2, .14), (-1.7, Y-1.2, 1.0))
q(-49.5, -44, Y-.75, 2.9, 4.5, 'xanhla', [('NHÀ THUỐC HÀ THÀNH', 'trang', 1.3), ('ĐẠT CHUẨN GPP', 'trang', .6)]); g.box('glass', (-49, Y+1.1, .2), (-45, Y+1.18, 2.7)); q(-48.6, -47.2, Y-2.3, .2, 1.9, 'trang', [('NHÀ THUỐC', 'xanhla', 1), ('HÀ THÀNH', 'xanhla', 1)]); q(-42.5, -38, Y-.75, 2.9, 4.2, 'xanhla', [('THỰC PHẨM SẠCH', 'vang', .8), ('QUỲNH LÊ', 'do', 1.1)]); q(-65, -60, Y-.75, 2.9, 3.9, 'do', [('Chuyên Đồ Nướng', 'trang', 1)]); q(-20.6, -19.8, Y-.7, .5, 2.7, 'do', [('GIÒ', 'vang', 1), ('CHẢ', 'vang', 1), ('NEM', 'vang', 1)])
for r in range(5):   # hoa qua sach: 5 bac khay
    for i in range(11): m, rr = FRUIT[(i*3+r*2) % 6]; x = 1.7+i*.6; y = Y-3.5+r*.48; g.box('den', (x-.25, y-.18, .14), (x+.25, y+.18, .22+r*.17)); tray(g, x, y, .22+r*.17, m, rr, .54, .42, random.choice(('trang', 'xanhnon')))
for x0, x1, y, gr in ((-9.6, -3.2, Y-3.3, 1), (-9.6, -3.4, Y-1.5, 0), (-17, -10.4, Y-3.4, 1), (-16.8, -10.6, Y-1.7, 0), (-24, -18, Y-3.1, 1), (-23.6, -18.4, Y-1.5, 0), (-31, -26, Y-2.2, 0)): stall(g, x0, x1, y, ground=bool(gr))
for i, x in enumerate((-12, -15.6, -19.5, -23, -40.5)): umbrella(g, x, Y-2.9, ('hongnhat', 'dukem', 'duxam', 'duxam', 'dutim')[i], random.uniform(1.4, 1.8), 2.15, .06)
for i in range(40): x = random.uniform(-56, 0); basket(g, x, Y-random.uniform(.3, 1.2), .14, random.choice(('do', 'xanhduong', 'xanhnon', 'khoai')), random.uniform(.16, .28), .26)
g.box('yellow', (-42, Y+22, 0), (-22, Y+34, 7.5)); g.add('tile', [(-43, Y+21, 7.5), (-21, Y+21, 7.5), (-21, Y+35, 7.5), (-43, Y+35, 7.5), (-37, Y+28, 10.5), (-27, Y+28, 10.5)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)]); [g.box('glass', (-41+i*2.6, Y+21.95, z), (-39.6+i*2.6, Y+22, z+1.7)) for i in range(8) for z in (1, 4.6)]
g.done('ChoNam', SF)

# ================= nguoi, xe, cot dien, cay =================
g = B(); TOP = ('aoxam', 'do', 'trang', 'xanhduong', 'hongnhat', 'xanhla', 'vang', 'lam', 'dodam')
for x in (19.4, 23.6, 27, 32, 34.6, 39, 41.5, 46, 50, 53.6, 58): person(g, x, yc(x)+8.2, -math.pi/2+random.gauss(0, .4), random.choice(TOP), random.random() < .6, random.random() < .6)
for x in (10.5, 13.8, 18.8, 21.6, 28.8, 31.8, 38.5, 41, 52.4, -3.6): person(g, x, -Y+(.2 if x > 0 else 2), math.pi/2+random.gauss(0, .4), random.choice(TOP), random.random() < .5, random.random() < .5)
for _ in range(34): x = random.uniform(-40, 62); sd = random.choice((-1, 1)); person(g, x, yc(x)+sd*random.uniform(2.6, 4.9), sd*math.pi/2+random.gauss(0, .9), random.choice(TOP), random.random() < .35, False, random.choice((0, 0, .25, .5)))
g.done('NguoiCho', NF)
def rider(x, y, yaw, paint, load=None):
    bike(x, y, yaw, paint, NF); q = B(); person(q, x-.22*math.cos(yaw), y-.22*math.sin(yaw), yaw, random.choice(TOP), False, True, .12)
    X = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(yaw, 4, 'Z'); ball(q, random.choice(('do', 'trang', 'den', 'xanhduong')), X @ Vector((-.16, 0, 1.27)), .15)
    if load: q.box(load, (-1.0, -.32, .82), (-.45, .32, 1.3), X)
    q.done('NguoiXe', NF)
for x, y, yw, p, l in ((-6, -1.6, 0, 'paintb', None), (14, 1.7, math.pi, 'sign', 'bia'), (24, -1.4, .05, 'paintw', 'xanhnon'), (37, 1.9, math.pi, 'plate', None), (47, -1.8, 0, 'sign', 'cam'), (-24, 1.8, math.pi, 'paintb', None), (-36, -9, 1.7, 'plate', 'xanhduong')): rider(x, y, yw, p, l)
for x, y, yw in [(-56+i*1.1, Y-2.2, 1.45) for i in range(5)]+[(-37.3+i*1.05, Y-1.9, 1.5) for i in range(6)]+[(6.2, 4.9, .3), (7.8, 4.7, 2.8), (12, 5.4, 1.2), (13.2, 5.5, 1.3), (14.4, 5.4, 1.3), (-50, -Y+2.2, 1.6), (-52, -Y+2.1, 1.5), (47.6, -5.2, .5), (49.4, -5.5, .8), (27, -4.9, .2), (55, -5.4, 1.1), (44, 5, .3), (21, 5.2, 2.9)]: bike(x, y, yw+random.gauss(0, .1), random.choice(('paintb', 'paintw', 'sign', 'plate')), NF)
g = B(); g.box('bia', (5.4, 4.6, .85), (6.1, 5.25, 1.35)); P = [(-62, 6), (-36, 5.2), (-10, 5.6), (17.8, 6.2), (43.5, 5.4), (68, 7)]
for x, y in P:
    g.box('pole', (x-.15, y-.13, 0), (x+.15, y+.13, 8.6)); [g.box('iron', (x-.05, y-1, z), (x+.05, y+1, z+.08)) for z in (7.6, 8.2)]; [g.box('meter', (x-.25, y-.4, z), (x+.25, y-.13, z+.5)) for z in (2.6, 3.2)]
    for k in range(5): g.tube('black', [(x+.45*math.cos(a*.4), y-.2, 6.6+.45*math.sin(a*.4)) for a in range(17)], .014, 4)
for (x0, y0), (x1, y1) in zip(P, P[1:]):
    for k in range(18): z = random.uniform(6.3, 8.3); sg = random.uniform(.3, 1.2); dy = random.uniform(-.9, .9); g.tube('black', [(x0+(x1-x0)*i/14, y0+dy+(y1-y0)*i/14, z-sg*4*(i/14)*(1-i/14)) for i in range(15)], random.choice((.008, .012, .02)), 4)
for k in range(12): x = random.uniform(-50, 40); g.tube('black', [(x+(random.random()-.5)*4*i/8, 5.6-14*i/8, 7.4-1.5*4*(i/8)*(1-i/8)*.5) for i in range(9)], .01, 4)
for x, y, sd in ((-13, -5, 1), (22, -5.2, 1), (58, -5, 1), (-44, -5, 1)):
    g.tube('steel', [(x, y, 0), (x, y, 7.2), (x, y+.5*sd, 7.9), (x, y+1.8*sd, 8.2)], .07, 8, .04); g.box('den', (x-.12, y+1.5*sd, 8.15), (x+.12, y+2.2*sd, 8.25))
g.done('CotDien', NF)
for x, y, hh in ((27, 9.6, 7.5), (38.5, 9.4, 6.6), (47, 14.5, 8.5), (55.6, 9, 7.4), (4, -13.5, 7), (12.5, -14.5, 8), (15.5, -7.4, 7.4), (22.5, -7.2, 7.6), (33, -14.5, 7.5), (41, -14.5, 7.5), (52, -14, 8), (60, -14, 7.6), (-39.6, 5.7, 7), (-32.2, 5.7, 7.2), (-69, 7.2, 6.6)): tree(x, y, hh, .17, 17000, NF)


# ================= lam day cho =================
g = B()
def shelf(x0, x1, y, m=PACK, rows=5, z0=.3):   # ke hang trong quan
    for r in range(rows):
        g.box('bia', (x0, y, z0+r*.45-.04), (x1, y+.35, z0+r*.45)); x = x0
        while x < x1-.1: w = random.uniform(.1, .3); g.box(random.choice(m), (x, y+.02, z0+r*.45), (x+w*.92, y+.3, z0+r*.45+random.uniform(.15, .38))); x += w
TOOL = ('steel', 'iron', 'bia', 'xanhduong', 'do', 'vang', 'grey')
shelf(-3.6, 2.3, Y+1.2, TOOL, 6); shelf(-8.8, -4.3, Y+1.2, ('do', 'xanhduong', 'xanhnon', 'hongnhat', 'vang', 'trang'), 6)
for i in range(26): x = random.uniform(-3.5, 2.2); g.tube(random.choice(('steel', 'bia', 'iron')), [(x, Y+random.uniform(-.2, .8), 1.7), (x+random.gauss(0, .05), Y+.4, 2.9)], .015, 5)
for i in range(34): x = random.uniform(-3.4, 2.3); basket(g, x, Y-random.uniform(.1, 1.3), .14, random.choice(('xanhduong', 'do', 'steel', 'trang', 'xanhnon', 'den')), random.uniform(.12, .22), random.uniform(.2, .45))
for i in range(70):   # do treo truoc quan
    x = random.choice((random.uniform(-8.8, -4.2), random.uniform(3, 9.4))); z = random.uniform(2.0, 2.5); g.tube('steel', [(x, Y-1.2, z), (x, Y-1.2, 2.75)], .004, 3); g.lathe(random.choice(PACK+('rau', 'non')), (x, Y-1.2, z-.25), [(.05, 0), (.11, .08), (.1, .22), (.02, .3)], 7)
# hang tran xuong mep duong hai ben
for x in [i*.8-14 for i in range(92)]:
    for sd in (1, -1):
        if (sd == 1 and x < 17) or random.random() < .22 or (sd == -1 and x < -7.5): continue
        y = yc(x)+sd*random.uniform(3.3, 4.9); m, rr = random.choice(FRUIT); k = random.random()
        if k < .45: g.box('den', (x-.28, y-.2, .14), (x+.28, y+.2, .3)); tray(g, x, y, .3, m, rr, .56, .42, random.choice(('trang', 'xanhnon', 'do')))
        elif k < .75: g.lathe('non', (x, y, .14), [(.22, 0), (.36, .16), (.33, .16), (.2, .05)], 16); greens(g, x, y, .28, 46, .42)
        else: basket(g, x, y, .14, random.choice(('do', 'xanhduong', 'xanhnon')), .27, .26); [ball(g, m, (x+random.gauss(0, .09), y+random.gauss(0, .09), .42+random.random()*.08), rr) for _ in range(16)]
# bao tai, thung xop, ghe nhua
for _ in range(95):
    x = random.uniform(-7, 60); sd = random.choice((-1, 1)); y = yc(x)+sd*random.uniform(5.2, 6.6)
    if sd == 1 and x < 17.5: continue
    k = random.random()
    if k < .35: g.box('trang', (x-.28, y-.2, .14), (x+.28, y+.2, .48)); g.box('trang', (x-.3, y-.22, .48), (x+.3, y+.22, .54))
    elif k < .7: g.lathe(random.choice(('non', 'khoai', 'trang')), (x, y, .14), [(.2, 0), (.27, .15), (.25, .45), (.12, .6), (.16, .68)], 10)
    else: c = random.choice(('do', 'xanhduong')); g.box(c, (x-.14, y-.14, .4), (x+.14, y+.14, .44)); [g.tube(c, [(x+a*.16, y+b*.16, .14), (x+a*.11, y+b*.11, .42)], .016, 5) for a in (-1, 1) for b in (-1, 1)]
g.done('HangDay', NF)
g = B()
for _ in range(74):   # nguoi di cho, tu thanh nhom quanh sap
    x = random.gauss(random.choice((-4, 5, 14, 24, 33, 41, 52)), 2.4); sd = random.choice((-1, 1)); a = random.uniform(.8, 3.0) if random.random() < .4 else random.uniform(2.4, 3.2); y = yc(x)+sd*a
    yaw = sd*math.pi/2+random.gauss(0, .5) if a > 3 else random.choice((0, math.pi))+random.gauss(0, .4); person(g, x, y, yaw, random.choice(TOP), random.random() < .4, False, random.choice((0, .1, .3, .55)) if a > 3 else .05)
    if random.random() < .5: g.lathe(random.choice(('do', 'trang', 'xanhnon', 'hongnhat')), (x+.25*math.cos(yaw+1), y+.25*math.sin(yaw+1), .5), [(.05, 0), (.13, .08), (.12, .25), (.02, .42)], 8)
g.done('DiCho', NF)
for x, y, yw, l in ((3, 1.5, math.pi, 'do'), (9, -1.7, .05, 'non'), (18.5, -2.2, .1, None), (20.5, 1.6, math.pi, 'xanhnon'), (31, -1.5, 0, 'bia'), (33.5, 2.0, math.pi, None), (43, 1.4, 3.0, 'trang'), (-13, 1.8, math.pi, 'cam')): rider(x, y, yw, random.choice(('paintb', 'paintw', 'sign', 'plate')), l)
for i, x in enumerate((-9.8, -3, 2, 15.5, 30, 37.5, 47.5, 55, 61)): y = yc(x)+(1 if x > 17 or x < -20 else -1)*random.uniform(5.2, 6.2); umbrella(q0 := B(), x, y, ('dukem', 'duxam', 'dutim')[i % 3], random.uniform(1.35, 1.7), random.uniform(2.05, 2.35), random.uniform(-.1, .1)); q0.done('OThem', NF)

# ---- chi tiet dung theo khao sat 6 huong ----
g = B()
for x, y, sx in ((9.6, 5.2, 0), (10.9, 5.3, 0)):   # gia treo bim bim
    g.box('do', (x, y, .14), (x+.95, y+.4, .2)); [g.box('steel', (x+q, y+.18, .14), (x+q+.03, y+.22, 1.75)) for q in (0, .92)]
    for k in range(6): [g.box(random.choice(PACK), (x+.04+i*.15, y+.1, .3+k*.24), (x+.17+i*.15, y+.17, .5+k*.24)) for i in range(6)]
for x in (-38.8, -38.4): g.lathe('trang', (x, 5.1, .14), [(.13, 0), (.17, .34)], 14); [g.tube('rau', [(x, 5.1, .4), (x+random.gauss(0, .14), 5.1+random.gauss(0, .14), .85)], .006, 3) for _ in range(12)]; [ball(g, 'vang', (x+random.gauss(0, .15), 5.1+random.gauss(0, .15), random.uniform(.8, 1.0)), .05) for _ in range(46)]   # xo hoa cuc vang
sign(g, -43.6, -42.7, 4.9, .15, 1.6, 'do', [('GỘI ĐẦU', 'trang', 1), ('CẮT TÓC', 'trang', 1)], NF); sign(g, -41.6, -40.8, 5.0, .15, 1.3, 'xanhla', [('CHĂM SÓC', 'trang', 1), ('DA MẶT', 'trang', 1)], NF)
g.box('bia', (-26.4, 4.5, .55), (-24.2, 5.2, .6)); [g.box('bia', (x, 4.6, .14), (x+.05, 5.1, .55)) for x in (-26.3, -24.35)]; [g.tube('rau', [(-26.3+i*.2, 4.85, .6), (-26.3+i*.2, 4.85, 1.0)], .055, 7) for i in range(10)]
umbrella(g, -58.6, 5.4, 'duxam', 1.9, 2.1); g.box('bia', (-60, 4.7, .75), (-57.6, 5.5, .8)); g.lathe('trang', (-59.4, 5.1, .8), [(.16, 0), (.16, .04), (.04, .06), (.04, .26), (.13, .28)], 12)
umbrella(g, -21, -5.2, 'den', 1.7, 2.0); [basket(g, -21+random.uniform(-1.4, 1.4), -4.6+random.uniform(-.8, .6), .14, random.choice(('do', 'khoai', 'xanhduong')), .22, .2) for _ in range(14)]; umbrella(g, -13.5, -5.4, 'duxam', 2.0, 2.05); g.box('steel', (-12.6, -5.6, .85), (-10.8, -4.7, .9)); [g.box('steel', (x, y, .14), (x+.05, y+.05, .85)) for x in (-12.55, -10.9) for y in (-5.55, -4.8)]
for x, y in ((-7.2, -7.2), (-7.9, -7.6)): g.tube('cam', [(x+.75*math.cos(q*.5)*(1+q*.01), y+.5*math.sin(q*.5), .2+.012*q) for q in range(42)], .055, 7)   # ong nhua cam
for x, y in ((66.5, -2.2), (68.8, -1.0)): g.box('pole', (x-.17, y-.15, 0), (x+.17, y+.15, 10.5)); [g.box('iron', (x-.05, y-1.1, z), (x+.05, y+1.1, z+.08)) for z in (8.8, 9.5, 10.2)]; g.box('meter', (x-.35, y-.7, 1.9), (x+.05, y-.2, 2.7))
g.add('viahe', [(64, -1.6, .15), (72, -3.6, .15), (72, 1.8, .15)], [(0, 1, 2)]); [g.add('do' if i % 2 else 'dukem', [(67+i*.5, -2.6, .3), (67.5+i*.5, -2.6, .34), (67.5+i*.5, -1.4, .32), (67+i*.5, -1.4, .28)], [(0, 1, 2, 3)]) for i in range(5)]; [greens(g, random.uniform(65.5, 71), random.uniform(-2.4, .8), .16, 20, .3) for _ in range(16)]
for x, y in ((25.6, 6.0), (34.2, -5.1), (29, -5.2), (62, 5.6), (57.8, 5.8)): g.tube('black', [(x+.3*math.cos(q*math.tau/18), y+.3*math.sin(q*math.tau/18), .24) for q in range(19)], .1, 8)   # lop xe de chan o
for i in range(4):   # quay hoa qua lon phia bac, 4 bac
    for j in range(13): m, rr = FRUIT[(j*2+i*3) % 5]; x = 29.4+j*.52; y = 4.9+i*.5; g.box('den', (x-.24, y-.2, .1), (x+.24, y+.2, .2+i*.24)); tray(g, x, y, .2+i*.24, m, rr, .5, .42, random.choice(('trang', 'trang', 'den')))
for x, y, tp, ht in ((14.2, -5.6, 'dodam', True), (15.4, -5.9, 'hongnhat', True), (16.6, -5.7, 'aoxam', False), (11.4, -6.0, 'lam', True)): person(g, x, y, math.pi/2+random.gauss(0, .3), tp, ht, True)
g.done('ChiTietCho', NF); car_ = None

cam = light(); S.cycles.samples = 28; cam.data.lens = 21
(R/'build').mkdir(exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=str(R/'build/cho.blend')); print('FACES', sum(len(o.data.polygons) for o in S.objects if o.type == 'MESH'))
SH = {'dong': ((-6, -.2, 1.68), (26, -.8, 1.9)), 'tay': ((14, .3, 1.68), (-20, -.4, 3.2)), 'vang': ((-15, 2.6, 1.68), (-14.2, -9, 5.6)), 'winmart': ((-32, .8, 1.68), (-56, -1.2, 2.8)), 'vuongphat': ((-10, -2.6, 1.68), (-9.4, 8, 3)), 'hoaqua': ((36, .2, 1.68), (22, 1.6, 2)), 'ngatu': ((50, -1.5, 1.68), (70, 4, 2.4))}
only = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else SH
for n in only:
    a, b = [NF @ Vector(x) for x in SH[n]]; cam.location = a; cam.rotation_euler = (b-a).to_track_quat('-Z', 'Y').to_euler(); S.render.filepath = str(R/f'build/cho_{n}.png'); bpy.ops.render.render(write_still=True)
