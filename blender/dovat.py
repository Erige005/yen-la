"""Do vat dung chung: bien hieu, khay hang, o, bat, nguoi."""
from lib import *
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

