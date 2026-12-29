"""Vong ao Yen La, dung theo docs/khao-sat-ao.md. Khong dung khoi ngau nhien. s = met doc bo tay tu goc tay bac xuong nam."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dovat import *
random.seed(5)
for n, c, c2, st in (('ngoc', (.16, .42, .36), (.12, .3, .26), .6), ('lamnhat', (.42, .55, .72), None, .4), ('lamtuong', (.33, .47, .68), None, .4), ('chuoi', (.60, .66, .48), None, .5), ('kemvang', (.76, .63, .42), None, .35), ('cu', (.60, .45, .24), (.42, .35, .24), .8), ('moc', (.36, .34, .30), (.24, .23, .20), .9), ('trangt', (.74, .73, .69), None, .35), ('kemnha', (.72, .66, .54), None, .4)): M[n] = mat('T_'+n, c, c2, stain=st)
M['vang_o'] = mat('OVang', (.66, .47, .24)); M['gachhoa'] = mat('GachHoaHong', (.44, .30, .27), (.34, .25, .23), scale=14, stain=.35); M['dagranit'] = mat('DaXam', (.40, .40, .39), (.33, .33, .32), scale=30); M['nhua'] = mat('Nhua', (.085, .085, .09), (.065, .065, .068), scale=60, bump=.3); M['gocvoi'] = mat('GocVoi', (.62, .60, .55), stain=.5)
M['co'] = mat('Co', (.10, .15, .035), (.16, .15, .06), scale=2.5, bump=.4); M['songgo'] = mat('SongGo', (.36, .09, .04), rough=.5); M['ngocdam'] = mat('CuaNgoc', (.02, .30, .25), rough=.4); M['hoagiay'] = mat('HoaGiay', (.75, .04, .25)); M['hoavang'] = mat('HoaVang', (.75, .30, .03)); M['chovang'] = mat('ChoVang', (.50, .27, .09)); M['nau'] = mat('SatNau', (.16, .07, .05), rough=.6, stain=.4)
PATH = [(3, 66), (-8.6, 46.5), (-17.7, 28.6), (-28.2, 3.7), (-36.5, -15.6), (-43, -35.3), (-44.7, -46), (-48, -69), (-48.8, -91.2), (-47.4, -102), (-47, -122)]
def at(P, s):
    for a, b in zip(P, P[1:]):
        L = math.dist(a, b)
        if s <= L or b is P[-1]: k = s/L; return Vector((a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k, 0)), Vector((b[0]-a[0], b[1]-a[1], 0)).normalized()
        s -= L
def fr(P, s0, s1, off, left=False):   # khung mat tien: x trai->phai khi nhin vao nha, y vao trong nha
    a, _ = at(P, s0); b, _ = at(P, s1)
    if not left: a, b = b, a
    u = (b-a).normalized(); y = Vector((-u.y, u.x, 0)); o = a+y*off; return Matrix(((u.x, y.x, 0, o.x), (u.y, y.y, 0, o.y), (0, 0, 1, 0), (0, 0, 0, 1))), (b-a).length
# ---- cua, cong ----
def gate_fold(g, a, b, z, m, y=0):   # cua xep
    g.box('black', (a, y+.08, .05), (b, y+.1, z)); n = max(2, int((b-a)/.16)); w = (b-a)/n; H = int(z/.42)
    for i in range(n+1): g.box(m, (a+i*w-.012, y-.03, .05), (a+i*w+.012, y+.01, z))
    for i in range(n):
        for k in range(H): g.tube(m, [(a+i*w, y-.02, .1+k*.42), (a+(i+1)*w, y-.02, .1+(k+1)*.42)], .008, 3); g.tube(m, [(a+(i+1)*w, y-.02, .1+k*.42), (a+i*w, y-.02, .1+(k+1)*.42)], .008, 3)
def gate_iron(g, a, b, z, m, y=0, solid=.9):
    for x0, x1 in ((a, (a+b)/2-.02), ((a+b)/2+.02, b)):
        g.box(m, (x0, y-.03, .08), (x1, y, .08+solid)); [g.box(m, (x0, y-.04, q), (x1, y+.01, q+.05)) for q in (.08, solid, z-.06)]; n = max(2, int((x1-x0)/.14)); [g.box(m, (x0+(x1-x0)*i/n-.01, y-.03, solid), (x0+(x1-x0)*i/n+.01, y, z)) for i in range(n+1)]
        c = (x0+x1)/2; [g.tube(m, [(c+r*math.cos(q*math.pi/6), y-.02, (z+solid)/2+r*math.sin(q*math.pi/6)) for q in range(13)], .009, 4) for r in (.12, .24)]
def shut(g, a, b, z, m, y=0): g.box(m, (a, y-.03, .05), (b, y, z)); [g.box(m, (a, y-.05, .1+k*.12), (b, y-.03, .16+k*.12)) for k in range(int((z-.1)/.12))]
def body(g, w, fl, m, dep=11, tr='trim', h=3.4, balc=None, win='wood', nwin=None, z0=None, roof=None, hoi=.0):
    z0 = z0 or 3.5; g.box(m, (0, 0, 0), (w, dep, z0+(fl-1)*h)); n = nwin or max(1, round(w/2.7)); q = w/n
    for k in range(1, fl):
        z = z0+(k-1)*h; g.box(tr, (-.06, -.95 if balc else -.14, z-.1), (w+.06, .1, z+.1))
        if balc == 'x': xrail(g, 0, w, -.86, z+.1)
        elif balc == 'sat': [g.box('black', (0, -.9, z+t), (w, -.86, z+t+.04)) for t in (.12, .95)]; [g.tube('black', [(i*.13, -.88, z+.12), (i*.13+.03, -.95, z+.5), (i*.13, -.88, z+.97)], .009, 4) for i in range(int(w/.13)+1)]
        elif balc: balus(g, 0, w, -.84, z+.1, balc)
        for i in range(n): window(g, q*i+q*.24, q*(i+1)-q*.24, z+(.2 if balc else .85), z+2.4, 0, 2 if q < 2.6 else 4, tr, win)
        for sd in (0, w): g.box('glass', (sd-.03, dep*.45, z+1), (sd+.03, dep*.6, z+2.2))
    zt = z0+(fl-1)*h; g.box(tr, (-.12, -.35, zt), (w+.12, dep, zt+.2))
    if roof: g.add(roof, [(-.4, -.7, zt+.2), (w+.4, -.7, zt+.2), (w+.4, dep, zt+.2), (-.4, dep, zt+.2), (w/2, -.7, zt+2.1), (w/2, dep, zt+2.1)], [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5)])
def wall(g, a, b, z, m, y=0, cap='trim'): g.box(m, (a, y, 0), (b, y+.2, z)); g.box(cap, (a-.02, y-.05, z), (b+.02, y+.25, z+.09))
def ball_post(g, x, m, z, y=0, w=.45, top='moc'): g.box(m, (x-w/2, y-.1, 0), (x+w/2, y+w-.1, z)); g.box('trim', (x-w/2-.08, y-.18, z), (x+w/2+.08, y+w-.02, z+.14)); g.lathe(top, (x, y+w/2-.1, z+.14), [(.03, 0)]+[(.18*math.sin(k*math.pi/8), .18-.18*math.cos(k*math.pi/8)) for k in range(1, 9)], 14)
def tileroof(g, x0, x1, y0, y1, z, h=.8, m='tile'):
    for sg, ye in ((-1, y0), (1, y1)):
        ym = (y0+y1)/2; g.add(m, [(x0, ye, z), (x1, ye, z), (x1, ym, z+h), (x0, ym, z+h)], [(0, 1, 2, 3)]); n = int((x1-x0)/.2); [g.tube(m, [(x0+(i+.5)*(x1-x0)/n, ye, z+.04), (x0+(i+.5)*(x1-x0)/n, ym, z+h+.04)], .06, 6) for i in range(n)]
    g.tube(m, [(x0, (y0+y1)/2, z+h+.05), (x1, (y0+y1)/2, z+h+.05)], .09)
def leaves(g, box, n, m='leaf', s=.1):
    V, Fc = [], []; (x0, x1), (y0, y1), (z0, z1) = box
    for _ in range(n):
        c = Vector((random.uniform(x0, x1), random.uniform(y0, y1), random.uniform(z0, z1))); a = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, .7))).normalized(); b = a.cross(Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1)))).normalized(); k = len(V); V += [c-a*s, c+b*s*.5, c+a*s, c-b*s*.5]; Fc.append((k, k+1, k+2, k+3))
    g.add(m, V, Fc)
def plate(g, x, y, z): g.box('plate', (x-.14, y-.03, z), (x+.14, y, z+.2))
W_, SM = 2.7, ('bark', 'da')
def H(s0, s1, f, name, off=W_, P=PATH, left=False): X, w = fr(P, s0, s1, off, left); g = B(); f(g, w, X); g.done(name, X)
# ================= BO TAY (N -> S) =================
def garage(g, w, X): g.box('moc', (0, 4, 0), (w, 9, 2.8)); g.box('roof', (-.2, -.4, 2.8), (w+.2, 9, 2.95)); g.box('moc', (0, 0, 0), (.25, 9, 2.8)); g.box('bia', (w-.12, 0, 0), (w, .12, 2.8))
def nhacu(g, w, X): body(g, w, 1, 'moc', 7, 'moc', z0=3.3); window(g, .9, 1.9, 1, 2.2, 0, 2, 'moc'); g.box('wood', (3, -.04, 0), (3.9, 0, 2.3)); g.add('brick', [(w-.9, -.02, 2.2), (w, -.02, 1.7), (w, -.02, 0), (w-.7, -.02, 0)], [(3, 2, 1, 0)])
def congvom(g, w, X):
    for x in (.2, w-.2): g.box('cu', (x-.22, -.1, 0), (x+.22, .4, 2.7))
    g.tube('cu', [(w/2+(w/2-.2)*math.cos(k*math.pi/12), .1, 2.6+.6*math.sin(k*math.pi/12)) for k in range(13)], .16, 8); gate_iron(g, .4, w-.4, 2.6, 'nau'); leaves(g, ((.1, w-.1), (-.2, .4), (2.9, 3.5)), 500)
def dayleo(g, w, X): wall(g, 0, w, 1.4, 'moc'); g.box('co', (0, .1, 1.4), (w, .5, 3.9)); leaves(g, ((0, w), (-.18, .3), (1.2, 4.1)), 9000, s=.07); g.box('orange', (0, 5, 0), (w, 13, 7)); balus(g, 0, w, 4.4, 3.6, 'trim'); g.box('trim', (0, 4.2, 3.4), (w, 5, 3.6)); text('HT-1', w*.7, -.03, .8, .8, .25, 'do', X)
def vangcu(g, w, X): body(g, w, 1, 'cu', 8, 'cu', z0=3.6); g.box('nau', (.5, -.05, .9), (1.9, 0, 2.4)); [g.box('dodam', (.52+i*.23, -.07, .92), (.72+i*.23, -.04, 2.38)) for i in range(6)]; g.box('dodam', (2.5, -.06, .1), (3.3, 0, 2.4)); g.box('moc', (0, -.02, 0), (w, 0, .7)); g.box('trim', (-.1, -1, 3.6), (w+.1, .2, 3.8)); balus(g, 0, w, -.9, 3.8, 'trim')
def conggach(g, w, X):
    for x in (.4, w-.4): ball_post(g, x, 'brick', 2.9, 0, .65, 'pink')
    gate_iron(g, .75, w-.75, 2.1, 'nau'); body_ = B(); body_.d = {}; g.box('orange', (-4, 5, 0), (w, 14, 10.4)); g.box('pave', (0, .2, 0), (w, 5, .05))
    for z in (3.4, 6.8): g.box('trim', (-4.1, 3.9, z), (w, 5.1, z+.2)); balus(g, -4, w, 4.05, z+.2, 'orange'); [g.lathe('orange', (x, 4.1, z), [(.18, 0), (.14, .2), (.13, 2.9), (.2, 3.2)], 12) for x in (-3.8, -1, w-.2)]; [window(g, x, x+1.3, z+.3, z+2.5, 5, 2) for x in (-3.2, -.4, w-1.8)]
    g.box('trim', (-4.2, 3.7, 10.2), (w+.1, 14, 10.45)); g.box('plate', (w-.6, -.13, 1.6), (w-.36, -.1, 1.8))
def tuongcam(g, w, X): wall(g, 0, w, 2.9, 'orange', cap='orange')
def camchop(g, w, X): body(g, w, 2, 'orange', 10, 'orange', nwin=1); [g.box('steel', (x, -.05, .1), (x+.9, 0, 2.9)) or [g.box('grey', (x+.05, -.07, .2+k*.12), (x+.85, -.04, .27+k*.12)) for k in range(22)] for x in (.3, w-1.2)]
def congdo(g, w, X):
    for x in (.25, w-.25): g.box('granite', (x-.25, -.25, 0), (x+.25, .4, 3)); [g.box('trim', (x-.254, -.254, z), (x+.254, .404, z+.012)) for z in (.6, 1.2, 1.8, 2.4)]
    gate_iron(g, .5, w-.5, 2.7, 'black', 0, 1.2); g.box('trim', (-.2, -.4, 3), (w+.2, .55, 3.2)); tileroof(g, -.5, w+.5, -.95, 1.1, 3.2, .85); g.box('pave', (0, -1, 0), (w, 0, .1))
def tuonghong(g, w, X):
    wall(g, 0, w, 1.95, 'pink', cap='pinkd'); z0, z1, a, b = .75, 1.68, .5, w-.6; g.box('pinkd', (a, -.012, z0), (b, 0, z1)); [g.box('trim', q[0], q[1]) for q in (((a+.16, -.05, z1), (b-.16, 0, z1+.04)), ((a+.16, -.05, z0-.04), (b-.16, 0, z0)), ((a-.04, -.05, z0+.16), (a, 0, z1-.16)), ((b, -.05, z0+.16), (b+.04, 0, z1-.16)))]
    [g.box('steel', (0, .09, z), (w, .12, z+.04)) for z in (2.2, 2.85)]; s = .1
    while s < w: g.box('steel', (s-.03, .07, 2), (s+.03, .1, 3.05)); s += .2
    leaves(g, ((2, w-2), (.4, 1.3), (1.9, 3)), 900, s=.2); V = 4.2; g.box('pink', (0, V, 0), (w, V+9, 7.4)); g.box('trim', (-.1, V-1.7, 7.4), (w, V+9, 7.65)); balus(g, 0, w, V-1.4, 7.65, 'trim'); g.box('pink', (0, V-1.5, 3.2), (w, V, 3.5)); xrail(g, 0, w, V-1.4, 3.5); plate(g, w-.3, 0, 1.55); g.tube('iron', [(4.6, -.04, 1), (4.75, -.08, 1), (4.8, -.08, .35), (4.6, -.06, .3)], .025)
    for z in (0, 3.5): [g.lathe('pink', (.3+i*(w-.6)/3, V-1.35, z), [(.2, 0), (.2, .2), (.14, .25), (.12, 2.9), (.2, 3.2)], 14) for i in range(4)]; [window(g, .9+i*w/3, 1.9+i*w/3, z+.2, z+2.4, V, 2) for i in range(3)]
def nhahong(g, w, X):
    g.box('pink', (.38, 0, 0), (w-.42, 13, 10.5)); g.box('brick', (0, -.12, 0), (.38, .5, 4.2)); g.box('brick', (w-.42, -.12, 0), (w, .55, 10.4)); a, b = .95, 2.55; window(g, a, b, 1.28, 3.2, 0); g.box('pink', (a-.25, -.2, 1.12), (b+.25, 0, 1.24)); g.box('pinkd', (a-.2, -.15, 1.04), (b+.2, 0, 1.12)); g.box('trim', (1.6, -.1, 3.32), (1.85, 0, 3.62)); g.box('moc', (.5, -.004, .62), (.85, 0, 1.02)); g.tube('white', [(.45, -.05, .2), (.45, -.05, 3.8)], .035)
    for x in (a, b): [g.box('pinkd', (x-.09, -q, z-.11), (x+.09, 0, z)) for q, z in ((.18, 1.04), (.14, .93), (.1, .82), (.05, .73))]
    for z, p in ((3.9, 1.15), (7.2, .8)): g.box('pink', (.3, -p, z), (w-.42, .3, z+.22)); g.box('trim', (.25, -p-.06, z+.16), (w-.4, .1, z+.28)); xrail(g, .35, w-.42, -p+.05, z+.28); window(g, 1.1, 2.6, z+.3, z+2.6, 0, 2); g.lathe('glass', (w/2, -p/2, z-.05), [(.17, 0), (.17, .06)], 18)
    tileroof(g, .2, w, -.9, 4, 10.5, 1.2)
def khe(g, w, X): g.box('cream', (0, .33, 0), (w, 12, 5.2)); g.box('green', (.4, .22, .75), (.9, .33, 1.35))
def nhakem(g, w, X):
    body(g, w, 2, 'cream', 13, 'trim', z0=3.75, balc='baluster', nwin=3); q = w/3; [shut(g, q*i+.2, q*(i+1)-.2, 2.85, 'shutter') for i in range(3)]; balus(g, 0, w, -.84, 7.35, 'baluster'); g.box('trim', (0, -.95, 7.1), (w, 0, 7.35)); g.box('meter', (w-4, -.45, 2.95), (w-3.15, -.1, 3.45))
def quan(g, w, X):   # tap hoa ban the, cua xep kem
    body(g, w, 3, 'kemnha', 12, 'trim', balc='trim', nwin=2); gate_fold(g, .35, 2.2, 2.8, 'trangt'); g.box('black', (2.2, 0, .1), (3.9, .1, 2.8)); g.box('dodam', (2.2, -.04, 2.35), (3.9, .02, 2.8)); g.box('dodam', (2.2, -.05, 0), (2.3, .02, 2.8)); g.add('dutim', [(3.3, -.03, 2.3), (3.8, -.03, 2.3), (3.85, -.03, .7), (3.6, -.03, 1.4)], [(3, 2, 1, 0)]); gate_fold(g, 3.95, w-.2, 2.8, 'trangt'); g.box('pave', (0, -.9, 0), (w, 0, .16)); g.box('pave', (0, -.5, .16), (w, 0, .32)); g.box('wood', (2.4, -.75, .32), (3.8, -.15, 1.05))
    for i in range(70): x, y = 2.4+random.random()*1.25, -.72+random.random()*.45; g.box(random.choice(('do', 'vang', 'xanhduong', 'xanhnon', 'trang', 'cam')), (x, y, 1.05), (x+.15, y+.1, 1.08+random.random()*.14))
    sign(g, 3.9, 4.5, -.06, 1.35, 1.6, 'trang', [('BÁN THẺ', 'xanhduong', 1)], X); [ball(g, 'den', (w-.6-i*.4, -1.1, .2), .24, .8) for i in range(3)]; [g.tube('bia', [(4.9+i*.2, -.7, .2), (4.9+i*.2, -.1, 1.7)], .015, 5) for i in range(2)]
def ngach(txt):
    def f(g, w, X): g.box('asphalt', (0, 0, .02), (w, 24, .05)); g.box('moc', (-.02, 6, 0), (0, 24, 5)); g.box('moc', (w, 6, 0), (w+.02, 24, 5)); g.box('cu', (-1, 24, 0), (w+1, 25, 6)); txt and (g.box('plate', (w+.05, .5, 1.75), (w+.08, .95, 1.95)))
    return f
def nhatrangnho(g, w, X): g.box('trangt', (0, .1, 0), (w, 3.4, 3.1)); g.box('moc', (-.2, -.2, 3.1), (w+.2, 3.6, 3.25)); g.box('wood', (w-2.6, .05, 1.2), (w-1.9, .1, 2.3)); sign(g, w-1, w-.4, .08, 1.7, 1.95, 'xanhduong', [('NGÁCH 19', 'trang', 1)], X)
def raovang(g, w, X):
    wall(g, 0, w, 1.62, 'trangt'); n = 4; q = w/n
    for i in range(n+1): ball_post(g, i*q, 'trangt', 2.05, 0, .36)
    for i in range(n): a, b = i*q+.35, (i+1)*q-.35; g.box('vang_o', (a+.1, -.02, .45), (b-.1, 0, 1.25)); g.box('vang_o', (a, -.02, .57), (b, 0, 1.13)); [g.box('ngocdam', (a-.1+k*.17, .08, 1.7), (a-.08+k*.17, .1, 2.35)) for k in range(int((b-a+.2)/.17)+1)]; [g.box('ngocdam', (a-.15, .07, z), (b+.15, .11, z+.03)) for z in (1.8, 2.15)]
    g.add('baxam', [(0, .5, 3.2), (w*.75, .5, 3.2), (w*.75, 7, 3.9), (0, 7, 3.9)], [(0, 1, 2, 3)]); g.box('dodam', (w*.35, 2, .1), (w*.7, 2.1, 3.2)); g.box('cu', (0, 7, 0), (w, 12, 4)); leaves(g, ((0, 2.5), (.6, 3), (2.2, 5)), 3500, s=.11)
def bietthutrang(g, w, X):
    ball_post(g, .35, 'dagranit', 2.6, 0, .7); ball_post(g, w-.3, 'dagranit', 2.6, 0, .6); gate_iron(g, w-2.4, w-.65, 2.3, 'steel'); wall(g, .7, w-2.5, 1.9, 'dagranit'); g.box('pave', (0, .2, 0), (w, 6, .06)); g.box('trangt', (0, 6, 0), (w, 15, 9.6)); [g.box('songgo', (-.1, 5.2, z), (w+.1, 6, z+.2)) for z in (3.3, 6.5, 9.6)]; [window(g, x, x+1.2, z+.4, z+2.5, 6, 2, 'cu') for x in (.7, w-2) for z in (0, 3.4, 6.6)]; [balus(g, 0, w, 5.3, z, 'trim') for z in (3.5, 6.7)]; tileroof(g, -.3, w+.3, 4.9, 10, 9.8, 2.2, 'songgo'); leaves(g, ((w-1.6, w-.2), (1, 2.4), (2.4, 4.2)), 900, s=.28)
def tuonggach(g, w, X): g.box('brick', (w-2.4, 0, 0), (w, .2, 2)); g.box('cu', (0, 0, 0), (w-2.4, .2, 2.1)); g.box('cu', (0, 3, 0), (w, 10, 4.6)); [g.box('iron', (x, .05, 2), (x+.04, .1, 3.7)) for x in (0, w/2, w-.05)]; [g.tube('iron', [(k*.2, .08, 2), (k*.2+1.7, .08, 3.7)], .005, 3) for k in range(int((w-1.7)/.2))]; [g.tube('iron', [(k*.2+1.7, .08, 2), (k*.2, .08, 3.7)], .005, 3) for k in range(int((w-1.7)/.2))]; sign(g, w-.75, w-.2, -.01, 1.35, 1.62, 'xanhduong', [('NGÁCH 12', 'trang', 1)], X)
def congtrang(g, w, X): wall(g, 0, w, 2.6, 'trangt'); g.box('songgo', (.5, -.03, .3), (1.4, 0, 2.3)); g.box('moc', (.2, -.5, 2.6), (1.7, .4, 2.8)); g.box('trangt', (0, 3, 0), (w, 12, 6.5)); g.box('pave', (.3, -.7, 0), (1.6, 0, .3))
def salon(g, w, X): body(g, w, 2, 'trangt', 11, 'moc', balc='moc', nwin=1); g.box('black', (.6, 0, .3), (w-1.1, .1, 2.6)); g.box('nau', (w-1.1, -.04, .3), (w-.8, 0, 2.6)); g.box('nau', (.4, -.04, .3), (.6, 0, 2.6)); g.box('pink', (.2, -.02, .3), (.4, 0, 2.6)); g.box('do', (0, -1, 0), (w, 0, .15)); g.box('green', (0, -.6, .15), (w, 0, .3)); sign(g, .2, w-.1, -.75, 2.5, 3.6, 'den', [('Salon Hair', 'trang', .6), ('HOÀN HÍP', 'do', 1.4), ('CẮT TÓC NAM - NỮ', 'vang', .7)], X); g.box('bia', (1.3, -.02, .35), (2, .04, 2.1))
def cong16(g, w, X): [g.box('pink', (x-.2, -.15, 0), (x+.2, .5, 2.6)) for x in (.2, w-.2)]; g.box('trangt', (-.2, -.5, 2.6), (w+.2, .7, 2.9)); balus(g, -.1, w+.1, -.35, 2.9, 'moc'); g.box('wood', (.4, .1, .1), (w-.4, .15, 2.55)); leaves(g, ((.3, w-.3), (-.1, .5), (3.6, 4.4)), 160, 'dodam', .3); plate(g, w-.2, -.15, 1.7)
def nhalam(g, w, X):   # nha trang cua lam
    body(g, w, 3, 'trangt', 11, 'vang_o', balc='sat', nwin=2, z0=3.6); g.box('vang_o', (0, -.03, 0), (w, 0, .75)); g.box('black', (1, -.01, 1.1), (2.4, .02, 3.2)); g.box('vang_o', (.9, -.05, 1), (2.5, 0, 1.1)); [g.box('vang_o', (1+i*.2, -.1, 1.1), (1.07+i*.2, .02, 3.2)) for i in range(8)]; window(g, w-3, w-1.8, 1.2, 2.7, 0, 2, 'vang_o', 'dodam'); g.box('vang_o', (w-3.2, -.45, 2.85), (w-1.6, 0, 2.95))
def raotrang(g, w, X):
    wall(g, 0, w, 1.35, 'trangt', cap='vang_o'); n = 3; q = w/n; [g.box('trangt', (i*q-.15, -.08, 0), (i*q+.15, .28, 2.4)) or g.box('vang_o', (i*q-.2, -.14, 2.4), (i*q+.2, .34, 2.52)) for i in range(n+1)]
    for i in range(n): [g.box('vang_o', (i*q+.35, -.02, z), ((i+1)*q-.35, 0, z+.35)) for z in (.25, .8)]; [g.tube('ngocdam', [(i*q+.25+k*.16, .1, 1.45), (i*q+.31+k*.16, .1, 1.9), (i*q+.25+k*.16, .1, 2.35)], .012, 4) for k in range(int((q-.4)/.16))]
    g.add('ton', [(0, -.6, 3), (w, -.6, 3), (w, 6, 4), (0, 6, 4)], [(0, 1, 2, 3)]); g.box('kemvang', (0, 7, 0), (w, 14, 7)); tileroof(g, .2, 2.2, -.5, .7, 2.6, .4, 'cu')
def raosong(fib):
    def f(g, w, X): wall(g, 0, w, .95, 'kemvang'); [g.box('songgo', (.1+i*.2, .03, 1), (.22+i*.2, .09, 2.25)) for i in range(int(w/.2)-1)]; [g.box('songgo', (0, .1, z), (w, .14, z+.07)) for z in (1.2, 1.95)]; leaves(g, ((.2, w-.3), (-.7, -.1), (.1, 1.5)), 1500, s=.13); fib and (g.add('baxam', [(-.2, -.3, 2.9), (w, -.3, 2.9), (w, 5, 3.6), (-.2, 5, 3.6)], [(0, 1, 2, 3)]), g.box('grey', (0, 1.5, 0), (w, 1.6, 2.9))); not fib and (g.box('yellow', (0, 4.5, 0), (w, 12, 10.2)), [g.box('white', (0, 3.6, z), (w, 4.6, z+.15)) or xrail(g, 0, w, 3.7, z+.15) for z in (3.4, 6.8)], [window(g, .8, 2.2, z+.4, z+2.4, 4.5, 2, 'trim', 'glass') for z in (0, 3.5, 6.9)])
    return f
def congda(g, w, X):
    for x in (.45, w-.45): g.box('granite', (x-.45, -.2, 0), (x+.45, .5, 2.9)); [g.box('trim', (x-.454, -.204, z), (x+.454, .504, z+.05)) for z in (1, 2)]
    [g.box('songgo', (-.3, y, 2.9), (w+.3, y+.12, 3.12)) for y in (-.6, 0, .6)]; tileroof(g, -.5, w+.5, -1, 1.2, 3.12, .8); g.box('pave', (0, -.8, .02), (w, 7, .06)); g.box('yellow', (0, 7, 0), (w, 13, 10.2)); window(g, .4, 1.5, .9, 2.4, 7, 2); g.box('songgo', (.9, .05, .1), (1, .9, 2.6))
def nhavang1(g, w, X): body(g, w, 3, 'kemvang', 11, 'orange', balc='orange', nwin=1); window(g, w/2-.95, w/2+.95, 1.15, 2.95, 0, 4, 'orange', 'wood'); g.box('brick', (w/2-.95, -.03, .7), (w/2+.95, 0, 1)); [g.box('orange', (x, -.06, 0), (x+.35, 0, 3.5)) for x in (0, w-.35)]
def nhadanau(g, w, X): body(g, w, 4, 'nhalam', 12, 'trim', balc='trim', nwin=2); g.box('nau', (0, -.04, 0), (w, 0, 3.5)); [gate_fold(g, a, b, 2.7, 'ngocdam', -.05) for a, b in ((.4, w/2-.25), (w/2+.25, w-.4))]; g.box('pave', (0, -.9, 0), (w, 0, .15)); g.box('pave', (0, -.5, .15), (w, 0, .3))
def baohiem(g, w, X): body(g, w, 3, 'kemvang', 11, 'trim', balc='sat', nwin=2); gate_fold(g, .4, w-.4, 2.7, 'nau'); sign(g, .2, 1.4, -.2, 2.5, 3.5, 'trang', [('ĐẠI LÝ', 'do', 1), ('BẢO HIỂM', 'xanhduong', 1), ('NHÂN THỌ', 'xanhduong', 1)], X); leaves(g, ((.3, w-.3), (-1, -.2), (.2, 1.6)), 1200, s=.13); g.box('dodam', (0, -1, 3.6), (w, -.95, 4.5))
def tuongmoc(g, w, X): g.box('moc', (0, 0, 0), (w, 9, 6)); g.box('black', (w-2.4, -.01, 2.5), (w-1.6, .05, 2.72)); sign(g, 1.3, 2.3, -.01, 1.55, 2.0, 'xanhduong', [('KHÔNG ĐỔ RÁC', 'trang', 1), ('NƠI CÔNG CỘNG', 'vang', .8)], X); [g.box('do', a, b) for a, b in (((.4, -.012, 1.4), (3.4, 0, 1.55)), ((.4, -.012, .2), (.55, 0, 1.4)), ((3.2, -.012, .4), (3.35, 0, 1.4)))]
def congngoc(g, w, X): [g.box('ngoc', (x-.22, -.1, 0), (x+.22, .35, 2.7)) for x in (.22, w-.22)]; gate_iron(g, .45, w-.45, 2.4, 'ngocdam', 0, .8); g.box('ngoc', (0, 0, 2.45), (w, .1, 2.6)); g.box('moc', (0, 6, 0), (w, 12, 6))
def nhangoc(g, w, X): wall(g, 0, w, 1.7, 'cu', cap='moc'); g.box('ngoc', (0, 1.6, 0), (w, 9, 3.6)); window(g, 1, 2.4, 1, 2.4, 1.6, 2, 'ngoc', 'dodam'); g.add('dodam', [(0, -.2, 3), (w, -.2, 3), (w, 1.8, 3.7), (0, 1.8, 3.7)], [(0, 1, 2, 3)]); [g.lathe('ngoc', (x, .7, 0), [(.16, 0), (.12, .2), (.12, 2.8), (.2, 3.1)], 12) for x in (.4, w/2, w-.4)]
def vangdo(g, w, X):   # nha vang cu cua chop do
    body(g, w, 2, 'cu', 10, 'trangt', nwin=2, z0=3.9); g.box('ngocdam', (1.2, -.02, 1.1), (2.4, .02, 2.6)); [g.box('dodam', a, b) for a, b in (((.55, -.12, 1.1), (1.15, -.06, 2.6)), ((2.45, -.12, 1.1), (3.05, -.06, 2.6)))]; [g.tube('trangt', [(c+r*math.cos(k*math.pi/10), -.06, 2.75+.45*math.sin(k*math.pi/10)) for k in range(11)], .07, 6) for c, r in ((1.8, .8), (w-1.1, .7))]; g.box('dodam', (w-1.6, -.05, .4), (w-.6, 0, 2.6)); g.box('trangt', (1, -.1, .95), (2.6, 0, 1.08)); [g.box('moc', (w-1.8, -.35*(3-i), 0), (w-.4, 0, .14*(i+1))) for i in range(3)]
def so26(g, w, X): body(g, w, 3, 'trangt', 12, 'trim', balc='sat', nwin=2); g.box('brick', (w-2.1, -.05, .5), (w-.6, 0, 3.4)); g.box('moc', (0, -.12, 0), (w, 0, .5)); g.box('black', (.6, -.02, 1), (2, 0, 2.6)); [g.tube('ngocdam', [(.6+i*.2, -.04, 1), (.6+min(i*.2+1.6, 1.4), -.04, 1+min(1.6, 1.4-i*.2+0))], .012, 4) for i in range(7)]; [g.tube('ngocdam', [(2-i*.2, -.04, 1), (2-min(i*.2+1.6, 1.4), -.04, 1+min(1.6, 1.4-i*.2))], .012, 4) for i in range(7)]; g.box('brick', (.5, -.45, .6), (2.1, -.05, .85)); leaves(g, ((.5, 2.1), (-.5, -.1), (.85, 1.35)), 300, s=.18); plate(g, w-.3, -.02, 1.8); tileroof(g, w-.6, w+.1, -.5, .3, 2.9, .3)
def congnau(g, w, X): wall(g, 0, w, 2.6, 'moc', cap='moc'); g.box('nau', (.5, -.06, .1), (w-.9, 0, 2.1)); g.box('ngocdam', (.5, -.065, 1.95), (w-.9, 0, 2.15)); g.box('moc', (0, 3, 0), (w, 8, 3)); [g.tube('bark', [(random.uniform(0, w), random.uniform(-.3, .3), 2.7), (random.uniform(-1, w+1), random.uniform(-.6, .8), 3.2), (random.uniform(-1, w+1), random.uniform(-.8, 1), 2.9)], .012, 4) for _ in range(60)]
def buicay(g, w, X): wall(g, 0, w, 1.2, 'cu'); [g.box('steel', (i*.2, .05, 1.2), (i*.2+.05, .1, 2.5)) for i in range(int(w/.2))]; leaves(g, ((0, w), (-1, .1), (.1, 3.1)), 7000, s=.12); g.box('ton', (0, .3, 2.7), (w, 3, 2.8)); g.lathe('lamnhat', (w*.7, -.9, 0), [(.16, 0), (.26, .3), (.24, .3)], 14); g.box('trangt', (0, 4, 0), (w, 12, 10))
def congcho(g, w, X):
    for x in (.35, w-.35): g.box('cu', (x-.35, -.15, 0), (x+.35, .5, 2.7))
    [g.box('trang', (.75, .1+i*0-.05, .2+i*.2), (1.5, .08, .32+i*.2)) for i in range(12)]; tileroof(g, -.4, w+.4, -.9, 1.2, 2.9, .9); g.box('nau', (-.3, -.7, 2.75), (w+.3, 1, 2.9)); g.box('pave', (0, -.5, .02), (w, 5, .06)); g.box('trangt', (0, 5, 0), (w, 12, 7)); g.box('nau', (w-1.6, 4.95, .1), (w-.7, 5, 2.3))
def chuoinhat(g, w, X): g.box('chuoi', (0, 0, 0), (w, 9, 6.6)); g.box('trim', (-.1, -.8, 6.4), (w+.1, 9, 6.7)); g.box('black', (w-.6, -.01, .5), (w-.15, .05, 2)); plate(g, w-.35, 0, 2.05); g.add('pinkd', [(1.2, -.5, .05), (2, -.5, .05), (1.7, -.02, 1.6), (.95, -.02, 1.6)], [(0, 1, 2, 3)]); g.box('den', (w-1.6, -.6, .05), (w-.9, -.15, .4))
def nhaxanh(g, w, X): body(g, w, 3, 'lamnhat', 11, 'trangt', balc='trangt', nwin=2, roof=None); window(g, w-2.6, w-1.1, 1.1, 2.7, 0, 2, 'lamnhat', 'vang_o'); tileroof(g, w-2.9, w-.8, -.55, .2, 2.95, .3); g.box('lamtuong', (w-2.7, -.03, .35), (w-1, 0, .85)); gate_iron(g, .7, 2.4, 2.5, 'nau'); sign(g, 2.7, 3.3, -.01, 1.7, 1.9, 'xanhduong', [('Số 7A', 'trang', 1)], X)
def nhacap4(g, w, X): body(g, w, 1, 'moc', 7, 'moc', z0=3); [gate_fold(g, a, b, 2.4, 'nau') for a, b in ((.4, w/2-.9), (w/2+.9, w-.4))]; [g.box('xanhduong', (w/2+x, -.02, 1.1), (w/2+x+.7, 0, 2.1)) or g.box('hongnhat', (w/2+x+.1, -.03, 1.2), (w/2+x+.6, 0, 1.7)) for x in (-.75, .02)]; tileroof(g, -.2, w+.2, -.6, 7, 3, 1.1, 'nau'); g.box('kemnha', (1, 9, 0), (w-1, 18, 13)); [window(g, 2, 3.4, z, z+1.6, 9, 2) for z in (4.5, 8, 11)]
WEST = [(-6, 0, garage), (0, 5, nhacu), (5, 7.4, congvom), (7.4, 11, dayleo), (11, 15, vangcu), (15.6, 19.6, conggach), (19.6, 21.6, tuongcam), (21.6, 24.6, camchop), (24.6, 27.8, congdo), (27.8, 35.3, tuonghong), (35.3, 39, nhahong), (39, 40.4, khe), (40.4, 49.2, nhakem), (49.4, 55, quan), (55, 56.7, ngach(1)), (56.7, 61, nhatrangnho), (61, 70, raovang), (70, 75, bietthutrang), (75, 76.5, ngach(0)), (76.5, 81, tuonggach), (81, 83, congtrang), (83, 86.4, salon), (86.4, 88.8, cong16), (88.8, 90.2, ngach(0)), (90.4, 98, nhalam), (98, 103, raotrang), (103, 106, raosong(True)), (106, 109.6, congda), (109.6, 112.6, raosong(False)), (113, 117.6, nhavang1), (117.6, 118.9, ngach(0)), (118.9, 125, nhadanau), (125, 131, baohiem), (131, 136.6, tuongmoc), (136.6, 139.4, congngoc), (139.4, 144.4, nhangoc), (144.6, 150.4, vangdo), (150.4, 152, ngach(0)), (152, 156.6, so26), (156.6, 160.4, congnau), (160.4, 164, buicay), (164, 167.6, congcho), (167.6, 171.2, chuoinhat), (171.2, 173.2, ngach(0)), (173.2, 180, nhaxanh), (180, 189, nhacap4)]
for a, b, f in WEST: H(a, b, f, 'Tay_%03d' % int(a+10))
# ================= DUONG, VIA HE, KE, LAN CAN =================
pw = next(x for x in D['water'] if x['name'] == 'Ao làng Yên Lã')['pts']; PV = [Vector((*p, 0)) for p in pw]
if sum(a.x*b.y-b.x*a.y for a, b in zip(PV, PV[1:]+PV[:1])) < 0: PV = PV[::-1]
PV = [p for i, p in enumerate(PV) if True]
hull = []   # bo 2 cho nho ra tren ban do o bo tay (be nho) cho vien ao muot
for i, p in enumerate(PV):
    a, b = PV[i-1], PV[(i+1) % len(PV)]
    if (p-a).length < 5.5 and (b-p).length < 5.5 and abs((p-a).normalized().dot((b-p).normalized())) < .5 and p.x < 0 and p.y > -60: continue
    hull.append(p)
PV = hull
RING = []
for a, b in zip(PV, PV[1:]+PV[:1]): n = max(1, round((b-a).length/1.5)); RING += [a+(b-a)*k/n for k in range(n)]
N_ = len(RING); OUT = []
for i in range(N_): t = (RING[(i+1) % N_]-RING[i-1]).normalized(); OUT.append(Vector((t.y, -t.x, 0)))
def ring(g, m, o0, z0, o1, z1): V = [x for p, n in zip(RING, OUT) for x in (p+n*o0+Vector((0, 0, z0)), p+n*o1+Vector((0, 0, z1)))]; g.add(m, V, [(2*i, 2*i+1, 2*((i+1) % N_)+1, 2*((i+1) % N_)) for i in range(N_)])
g = B(); ring(g, 'kerb', 0, -2.4, 0, .22); ring(g, 'kerb', 0, .22, .3, .22); ring(g, 'kerb', .3, .22, .3, 0); g.add('water', [p+Vector((0, 0, -.9)) for p in RING], [tuple(range(N_))]); g.add('kerb', [p+Vector((0, 0, -2.4)) for p in RING], [tuple(range(N_))]); g.done('Ao', Matrix())
def ribbon(g, m, P, o0, o1, z, s0, s1, st=1.5):
    n = int((s1-s0)/st); V = []
    for i in range(n+1): p, t = at(P, max(0, s0+(s1-s0)*i/n)); q = Vector((t.y, -t.x, 0)); V += [p+q*o0+Vector((0, 0, z)), p+q*o1+Vector((0, 0, z))]
    g.add(m, V, [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(n)])
def nearest(p): return min(range(N_), key=lambda i: (RING[i]-p).length)
def bankw(g, m, P, o0, z, s0, s1):   # tu duong toi mep ao
    n = int((s1-s0)/1.5); V = []
    for i in range(n+1): p, t = at(P, s0+(s1-s0)*i/n); q = Vector((t.y, -t.x, 0)); a = p-q*o0; k = nearest(a); e = RING[k]+OUT[k]*.3; V += [a+Vector((0, 0, z)), Vector((e.x, e.y, z))]
    g.add(m, V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)])
def wside(s, d=0): p, t = at(PATH, s); a = p+Vector((-t.y, t.x, 0))*2.4; k = nearest(a); return RING[k]+OUT[k]*(.3+d), OUT[k]
g = B(); ribbon(g, 'asphalt', PATH, 2.8, -2.4, .02, 0, 186); bankw(g, 'gachhoa', PATH, 2.4, .12, 14, 166); bankw(g, 'asphalt', PATH, 2.4, .05, 166, 186); bankw(g, 'asphalt', PATH, 2.4, .05, 4, 14)
for i in range(152): p, t = at(PATH, 14+i); q = Vector((-t.y, t.x, 0)); g.box('kerb', (-.02, -.07, 0), (1.02, .08, .135), Matrix(((t.x, q.x, 0, (p+q*2.4).x), (t.y, q.y, 0, (p+q*2.4).y), (0, 0, 1, 0), (0, 0, 0, 1))))
for s in (62, 72.5, 134, 146): p, t = at(PATH, s); g.box('moc', (p.x-.4, p.y-.4, .022), (p.x+.4, p.y+.4, .03))
def side(a, b, off):   # duong chay song song mep ao tu diem a toi diem b
    i, j = nearest(Vector((*a, 0))), nearest(Vector((*b, 0))); f = (j-i) % N_; k = (i-j) % N_; seq = [(i+q) % N_ for q in range(0, f+1, 4)] if f <= k else [(i-q) % N_ for q in range(0, k+1, 4)]
    P = []
    for q in seq:
        n = sum((OUT[(q+w) % N_] for w in range(-4, 5)), Vector()).normalized(); P.append(RING[q]+n*off)
    return [((P[max(0, k-1)]+P[k]*2+P[min(len(P)-1, k+1)])/4)[:2] for k in range(len(P))]
EAST = side((58, 36), (-2, -112), 6.2); EAST = [(EAST[0][0]+3, EAST[0][1]+9)]+EAST+[(EAST[-1][0]-1, EAST[-1][1]-17)]; NORTH = side((-14, 52), (54, 38), 2.9); NORTH = NORTH+[(NORTH[-1][0]+8, NORTH[-1][1]-2)]; SOUTH = side((-6, -122), (-42, -112), 6.2); SOUTH = [(SOUTH[0][0]+13, SOUTH[0][1]+.5)]+SOUTH+[(SOUTH[-1][0]-4, SOUTH[-1][1]+5)]
ribbon(g, 'asphalt', NORTH, 2, -2, .026, 0, 66); ribbon(g, 'nhua', EAST, 3.6, -3.6, .03, 0, 186); ribbon(g, 'nhua', SOUTH, 3.6, -3.6, .035, 0, 47); ribbon(g, 'dagranit', EAST, -3.6, -7.4, .15, 12, 170); ribbon(g, 'dagranit', SOUTH, -3.6, -6.8, .15, 6, 40); ribbon(g, 'dagranit', EAST, 5.9, 3.6, .14, 12, 160); g.done('DuongQuanhAo', Matrix())
# lan can: cot do o doan bac bo tay (2023), thep xam con lai
g = B(); st = 0
for i in range(0, N_, 1):
    p, n = RING[i]+OUT[i]*.15, OUT[i]; q = RING[(i+1) % N_]+OUT[(i+1) % N_]*.15; red = p.x < 8 and p.y > 5 and p.x < -5; m = 'iron' if red else 'steel'
    [g.tube(m, [p+Vector((0, 0, z)), q+Vector((0, 0, z))], .022, 6) for z in (.36, 1.24)]; [g.tube(m, [p+(q-p)*k/9+Vector((0, 0, .36)), p+(q-p)*k/9+Vector((0, 0, 1.24))], .009, 4) for k in range(1, 9)]; g.box('red' if red else m, (p.x-.05, p.y-.05, .2), (p.x+.05, p.y+.05, 1.4 if red else 1.3))
g.done('LanCanAo', Matrix())
def bench(g, x, y, yaw, back=True, m='stone'):
    X = Matrix.Translation((x, y, .12)) @ Matrix.Rotation(yaw, 4, 'Z'); [g.box(m, (k-.07, -.2, 0), (k+.07, .2, .42), X) for k in (-.48, .48)]; g.box(m, (-.72, -.23, .42), (.72, .22, .5), X); back and (g.box(m, (-.72, .17, .5), (.72, .25, .95), X))
def bed(g, p, m='brick'): [g.box(m, (p.x+a, p.y+b, .1), (p.x+c, p.y+d, .28)) for a, b, c, d in ((-.8, -.8, .8, -.68), (-.8, .68, .8, .8), (-.8, -.68, -.68, .68), (.68, -.68, .8, .68))]; g.box('ground', (p.x-.68, p.y-.68, .1), (p.x+.68, p.y+.68, .2))
I = Matrix(); TREES = [(13, 7.5, 2), (19, 6.6, 0), (29, 7.2, 0), (44.5, 7, 1), (51, 7.2, 3), (62.5, 7.4, 1), (73.5, 7, 3), (84, 7.2, 3), (94, 7.4, 2), (104, 7, 2), (113, 7.2, 2), (121, 7, 3), (145, 7, 0), (157, 7.4, 1), (169, 7, 1)]
g = B()
for s, hh, nb in TREES:
    e, o = wside(s, 1.35); tree(e.x, e.y, hh, .17, 20000, I); bed(g, e); g.lathe('gocvoi', (e.x, e.y, .18), [(.2, 0), (.185, .5)], 10); t = Vector((-o.y, o.x, 0)); a = math.atan2(t.y, t.x)
    for k in range(nb): q = e+t*(1.7 if k == 0 else -1.7 if k == 1 else 3.6); bench(g, q.x, q.y, a+(0 if k == 2 else (math.pi/2 if k == 0 else -math.pi/2)))
e, o = wside(131, 1.3); tree(e.x, e.y, 6, .09, 2600, I); bed(g, e)
e, o = wside(148, 1.3); g.lathe('stone', (e.x, e.y, .12), [(.22, 0), (.13, .1), (.13, .62), (.55, .66), (.55, .74)], 24); [bench(g, e.x+1.05*k*(-o.y), e.y+1.05*k*o.x, math.atan2(o.x, -o.y)+(-math.pi/2 if k > 0 else math.pi/2)) for k in (-1, 1)]   # ban da tron
e, o = wside(40, 1.6)   # may tap
t = Vector((-o.y, o.x, 0)); g.tube('green', [e+Vector((0, 0, .1)), e+Vector((0, 0, 2.2))], .085, 12)
for k in (-1, 1): [g.tube('cream', [e+o*j+t*q[0]*k+Vector((0, 0, q[1])) for q in ((0, 1.9), (.5, 2), (.95, 1.7), (1, .95), (.7, .65))], .03, 8) for j in (-.25, .25)]
def line(g, a, b, z=1.75):   # day phoi
    g.tube('black', [a+(b-a)*k/8+Vector((0, 0, z-.25*4*k/8*(1-k/8))) for k in range(9)], .006, 4); d = (b-a).normalized()
    for k in range(7): p = a+(b-a)*(.15+k*.11); zz = z-.25*4*(.15+k*.11)*(.85-k*.11); w = random.uniform(.2, .34); hq = random.uniform(.45, .8); g.add(random.choice(('do', 'den', 'xanhduong', 'trang', 'hongnhat', 'nau')), [p-d*w/2+Vector((0, 0, zz)), p+d*w/2+Vector((0, 0, zz)), p+d*w/2+Vector((.05, 0, zz-hq)), p-d*w/2+Vector((-.03, 0, zz-hq))], [(0, 1, 2, 3)])
for s0, s1 in ((45, 50.5), (104.5, 112.5)): line(g, wside(s0, 1.3)[0], wside(s1, 1.3)[0])
e, o = wside(35.5, 1.6); n = 14; V = [(e.x+(-2+4*i/n)*(-o.y)+(-1.1+2.4*j/n)*o.x, e.y+(-2+4*i/n)*o.x+(-1.1+2.4*j/n)*o.y, .15+.09*abs(math.sin(i*.8+j*.45))+.05*math.sin(j*.9)**2) for i in range(n+1) for j in range(n+1)]; g.add('tarp', V, [(i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1) for i in range(n) for j in range(n)])
e, o = wside(25, 1.8); umbrella(g, e.x, e.y, 'dukem', 1.8, 2.2); g.done('DoVenAo', I)
def bagac(s):   # xe ba gac may
    p, t = at(PATH, s); a = math.atan2(-t.y, -t.x); q = Vector((-t.y, t.x, 0)); X = Matrix.Translation(p+q*3.1) @ Matrix.Rotation(a, 4, 'Z'); g = B(); g.box('steel', (-1.5, -.6, .62), (.2, .6, .68), X); [g.box('nau', (-1.5, y, .68), (.2, y+.04, 1.05), X) for y in (-.6, .56)]; g.box('nau', (-1.5, -.6, .68), (-1.46, .6, 1.05), X); g.box('black', (.35, -.16, .7), (.95, .16, .85), X); g.box('sign', (.95, -.14, .7), (1.35, .14, 1.0), X); g.box('steel', (.3, -.55, 1.95), (1.4, .55, 2.0), X)
    for x, y in ((-.9, -.72), (-.9, .72), (1.75, 0)): g.tube('black', [X @ Vector((x+.29*math.cos(k*math.tau/18), y, .33+.29*math.sin(k*math.tau/18))) for k in range(19)], .055, 8); g.tube('steel', [X @ Vector((x, y-.05, .33)), X @ Vector((x, y+.05, .33))], .1, 10)
    [g.tube('nau', [X @ Vector((x, y, .7)), X @ Vector((x, y, 1.95))], .016, 5) for x in (.35, 1.35) for y in (-.5, .5)]; g.tube('nau', [X @ Vector((1.75, 0, .33)), X @ Vector((1.45, 0, 1.15))], .03, 6); g.tube('black', [X @ Vector((1.42, -.35, 1.15)), X @ Vector((1.42, .35, 1.15))], .018, 6); g.done('BaGac', I)
bagac(50.5); bagac(61)
def car(x, y, yaw, m, pick=False):
    X = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(yaw, 4, 'Z'); g = B(); L = [(-2.15, .45), (-2.2, .8), (-1.75, .98), (-1.05, 1.42), (.35, 1.45), (1.05, 1.0), (2.05, .86), (2.2, .6), (2.15, .3), (-2.1, .3)] if not pick else [(-2.6, .5), (-2.6, 1.05), (-.95, 1.08), (-.8, 1.72), (.5, 1.75), (1.15, 1.18), (2.4, 1.05), (2.55, .8), (2.5, .42), (-2.55, .42)]
    n = len(L); V = [X @ Vector((a, s*(.88 if z < 1.02 else .68), z)) for s in (-1, 1) for a, z in L]; g.add(m, V, [tuple(range(n)), tuple(range(n, 2*n))[::-1]]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)]); a, b, z0, z1 = (-1.0, .75, 1.02, 1.36) if not pick else (-.75, .85, 1.2, 1.66)
    [g.add('glass', [X @ Vector(q) for q in ((a-.35, s*.86, z0), (b+.2, s*.86, z0), (b-.35, s*.71, z1), (a, s*.71, z1))], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)]) for s in (-1, 1)]
    for wx in (-1.35, 1.35):
        for s in (-1, 1): g.tube('black', [X @ Vector((wx, s*.72, .32)), X @ Vector((wx, s*.92, .32))], .32, 20); g.tube('steel', [X @ Vector((wx, s*.9, .32)), X @ Vector((wx, s*.935, .32))], .19, 14)
    for s in (-1, 1): g.box('trang', (2.08, s*.72-.16, .62), (2.21, s*.72+.16, .76), X); g.box('do', (-2.21, s*.72-.14, .68), (-2.1, s*.72+.14, .82), X)
    g.done('Oto', X0 if False else I)
for s, d, m, pk in ((22.5, 2.4, 'den', True), (18, 2.2, 'plate', False), (93, .2, 'cu', False), (88, .6, 'paintw', False)): e, o = wside(s, d if s < 60 else 1.9); p, t = at(PATH, s); car(e.x, e.y, math.atan2(t.y, t.x), m, pk)
def bikes(L):
    for s, q, pt in L: p, t = at(PATH, s); r = p+Vector((-t.y, t.x, 0))*q; bike(r.x, r.y, math.atan2(t.y, t.x)+random.choice((.25, .5, 2.9, 1.2)), pt, I)
bikes([(27.5, 3.4, 'paintb'), (30, 3.3, 'paintw'), (31, 3.6, 'sign'), (46, 2.9, 'paintb'), (47.4, 2.9, 'sign'), (54, 2.9, 'plate'), (82, 2.8, 'plate'), (83.4, 3.1, 'paintw'), (85.6, 2.7, 'sign'), (102, 2.6, 'sign'), (103.4, 2.7, 'paintb'), (106.6, 2.6, 'paintw')])
# cot dien bo tay
g = B(); PO = [(12.2, 0), (20.4, 0), (40.2, 0), (56, 0), (78.5, 0), (90.2, 0), (105.6, 0), (131.4, 0), (151, 0), (172.8, 0), (184, 0)]; PP = []
for s, _ in PO:
    p, t = at(PATH, s); q = Vector((t.y, -t.x, 0)); r = p+q*2.25; PP.append(r); g.box('pole', (r.x-.13, r.y-.13, 0), (r.x+.13, r.y+.13, 7.6)); [g.tube('iron', [r-q*.7+Vector((0, 0, z)), r+q*.7+Vector((0, 0, z))], .04, 6) for z in (6.9, 7.3)]; [g.box('meter', (r.x-.2-q.x*.25, r.y-.2-q.y*.25, z), (r.x+.2-q.x*.25, r.y+.2-q.y*.25, z+.5)) for z in random.sample((2.3, 2.9, 3.5, 4.1), random.choice((2, 3)))]; g.tube('steel', [r+Vector((0, 0, 6)), r-q*1.4+Vector((0, 0, 6.7))], .03, 6); g.box('xanhla', (r.x-q.x*1.6-.18, r.y-q.y*1.6-.1, 6.65), (r.x-q.x*1.6+.18, r.y-q.y*1.6+.1, 6.77))
    [g.tube('black', [r-q*(.15+.02*k)+Vector((.03*k, 0, 2.6)), r-q*(.2+.03*k)+Vector((0, 0, 4.6)), r+Vector((0, 0, 6.8))], .011, 4) for k in range(6)]; g.tube('black', [r-q*.3+Vector((.3*math.cos(k*.45), 0, 5.9+.3*math.sin(k*.45))) for k in range(15)], .014, 4)
for a, b in zip(PP, PP[1:]):
    for k in range(16): z = random.uniform(5.5, 7.3); dv = Vector((random.uniform(-.4, .4), random.uniform(-.2, .2), 0)); sg = random.uniform(.15, .7); g.tube('black', [a+dv+(b-a)*i/12+Vector((0, 0, z-sg*4*(i/12)*(1-i/12))) for i in range(13)], random.choice((.008, .012, .02)), 4)
g.done('CotDienTay', I)
# cho vang nam giua duong, cho den trong cong
def dog(s, q, yaw, m, lie=True):
    p, t = at(PATH, s); r = p+Vector((-t.y, t.x, 0))*q; X = Matrix.Translation((r.x, r.y, .03)) @ Matrix.Rotation(yaw, 4, 'Z'); z = .13 if lie else .46; g = B(); g.tube(m, [X @ Vector(v) for v in ((-.32, 0, z), (-.1, 0, z+.02), (.2, 0, z+.03), (.36, 0, z+.08))], .125, 12, .1); ball(g, m, X @ Vector((.5, 0, z+.14)), .1); g.tube(m, [X @ Vector((.54, 0, z+.12)), X @ Vector((.68, 0, z+.09))], .05, 8, .035); [g.add(m, [X @ Vector((.45, s*.05, z+.21)), X @ Vector((.53, s*.08, z+.2)), X @ Vector((.48, s*.1, z+.31))], [(0, 1, 2), (2, 1, 0)]) for s in (-1, 1)]; g.tube(m, [X @ Vector((-.34, 0, z+.03)), X @ Vector((-.55, .1, z+(-.05 if lie else .15))), X @ Vector((-.65, .25, z+(-.08 if lie else .28)))], .03, 6, .015)
    for a, b in ((-.25, -1), (-.25, 1), (.26, -1), (.26, 1)): g.tube(m, [X @ Vector((a, b*.08, z)), X @ Vector((a+(.22 if lie else 0), b*.13, .03))], .035, 6, .025)
    g.done('Cho', I, smooth=(m,))
dog(169, .8, 1.1, 'chovang'); dog(165.6, -4.2, 2.2, 'den'); dog(58, 1.2, -1.2, 'chovang', False)
g = B()
for s, q, yw, tp, sit in ((36.5, 1.6, -1.9, 'trang', 0), (38, 2.2, -1.8, 'trang', 0), (52.6, 4.6, 3.4, 'aoxam', 1), (75, 1.2, 1.4, 'hongnhat', 0), (118, 4.6, 3.2, 'lam', 1), (147, 4.2, 1.3, 'vang', 1)): p, t = at(PATH, s); r = p+Vector((-t.y, t.x, 0))*q; person(g, r.x, r.y, yw, tp, False, bool(sit))
g.done('NguoiBoAo', I)
# ================= BO BAC (2023), DONG, NAM =================
def Hn(a, b, f, nm): H(a, b, f, nm, 2.4, NORTH, True)
def cottrang(g, w, X):   # nha xanh nhat cot tron
    body(g, w, 2, 'lamnhat', 12, 'trangt', balc='trangt', nwin=2, win='songgo'); [g.lathe('lamtuong', (x, -.8, 3.6), [(.16, 0), (.12, .2), (.11, 2.8), (.17, 3.2)], 14) for x in (.3, w-.3)]; gate_iron(g, .4, w-.4, 2.6, 'trang'); g.add('ton', [(0, -1.6, 2.9), (w, -1.6, 2.9), (w, 0, 3.2), (0, 0, 3.2)], [(0, 1, 2, 3)]); g.lathe('xanhduong', (.6, -1, 0), [(.3, 0), (.3, .9)], 14); g.box('grey', (1.2, -1.2, 0), (2, -.5, .8))
def trang2(g, w, X): body(g, w, 2, 'trangt', 11, 'trim', nwin=2, win='songgo'); g.box('nau', (.4, -.03, .1), (1.3, 0, 2.4)); window(g, 2.4, w-.5, 1.1, 2.4, 0, 2, 'trim', 'ngoc'); line(g, Vector((.4, -.9, 0)), Vector((w-.4, -.9, 0)), 2.3)
def cap4xanh(g, w, X): body(g, w, 1, 'moc', 9, 'moc', z0=3.3); [gate_fold(g, a, b, 2.7, 'ngocdam') for a, b in ((.5, w/2-.1), (w/2+.1, w-.5))]; g.box('nhalam', (0, 9, 0), (w, 16, 10))
def bacdau(g, w, X): [g.box('steel', (i*.12, 0, .1), (i*.12+.06, .04, 2.4)) for i in range(int(w/.12))]; tarp(g, 'baxanh', .2, w-.2, .2, -2.2, 3.1, 2.5, .15); g.box('moc', (0, 2, 0), (w, 7, 3)); line(g, Vector((.5, -.5, 0)), Vector((w-.5, -.5, 0)), 2.3); g.box('nau', (w-1.6, -.9, .1), (w-.4, -.3, .5))
def thapvang(g, w, X): g.box('kemvang', (0, 0, 0), (w, 12, 20)); [window(g, .7, w-.7, 3.4*k+.9, 3.4*k+2.4, 0, 2, 'trim', 'glass') for k in range(1, 6)]; shut(g, .4, w-.4, 2.8, 'white'); g.box('trim', (-.15, -.2, 20), (w+.15, 12, 20.2)); g.box('xanhla', (.5, 2, 20.2), (w-.5, 6, 22.4)); g.box('ton', (0, -.05, 2.9), (w, 0, 3.5))
def nhakinh(g, w, X): g.box('trangt', (0, 0, 0), (w, 14, 10.6)); [g.box('glass', (.4, -.04, 3.5*k+.6), (w-.4, 0, 3.5*k+2.9)) for k in (1, 2)]; [g.box('songgo', (.4+i*(w-.8)/7-.05, -.12, 3.7), (.4+i*(w-.8)/7+.05, 0, 10.2)) for i in range(8)]; shut(g, .4, w-.4, 2.9, 'steel')
def cuoncap4(g, w, X): body(g, w, 1, 'trangt', 12, 'dodam', z0=3.6); shut(g, .6, 3.8, 2.8, 'white'); g.box('dodam', (0, -.6, 3.3), (w, 0, 4.2)); g.lathe('steel', (w-1.5, 4, 3.8), [(.5, 0), (.5, 1.3), (.1, 1.5)], 14); window(g, w-2.6, w-1.4, 1, 2.2, 0, 2, 'trim', 'glass')
for a, b, f in ((1.5, 8.5, bacdau), (8.8, 14.6, cap4xanh), (14.8, 19.8, trang2), (20, 25.6, cottrang), (27, 31.6, thapvang), (32, 40, nhakinh), (40.6, 51, cuoncap4)): Hn(a, b, f, 'Bac_%02d' % int(a))
def He(a, b, f, nm, off=7.6): H(a, b, f, nm, off, EAST, True)
def quanbun(g, w, X):
    g.box('moc', (0, 0, 0), (w, 6, 3)); g.box('black', (.5, -.03, .1), (w-2.6, 0, 2.6)); g.add('ton', [(-.5, -2.2, 2.7), (w+.3, -2.2, 2.7), (w+.3, 6, 3.6), (-.5, 6, 3.6)], [(0, 1, 2, 3)]); sign(g, .6, w-2.6, -.06, 2.55, 3.1, 'nau', [('BÚN - PHỞ', 'do', 1)], X); g.box('trang', (w-2, -1.4, .1), (w-1, -.8, 1.7)); g.box('glass', (w-1.95, -1.42, .8), (w-1.05, -1.4, 1.6)); umbrella(g, .2, -3.2, 'duxam', 1.5, 2.1)
    for x in (1, 3.2): g.lathe('stone', (x, -2.6, 0), [(.2, 0), (.12, .1), (.12, .62), (.5, .66), (.5, .74)], 18); [bench(g, x+k, -2.6, k*math.pi/2, False) for k in (-.95, .95)]
    return
    c = (w-1.2, 10, 0); [g.lathe('grey', (c[0], c[1], z), [(3.2, 0), (3.2, .25), (3.1, .25), (3.1, 1), (3.2, 1.05)], 24) for z in (3.4, 6.8, 10.2)]; g.box('trangt', (w-6, 8, 0), (w-.6, 16, 13.4)); tileroof(g, w-6.4, w-.2, 7, 16, 13.4, 1.4, 'nau')
def nhaphucay(g, w, X):
    body(g, w, 4, 'trangt', 9, 'trim', balc='trangt', nwin=3, win='glass'); [leaves(g, ((0, w), (-1.2, -.6), (3.6+3.4*k, 4.9+3.4*k)), 1500, s=.13) for k in range(3)]; g.box('nau', (-.6, -1.4, 13.9), (w+.6, 9, 14.1)); leaves(g, ((0, w), (-2, -.3), (.2, 3)), 5000, s=.13)
def lodat(g, w, X): g.box('co', (0, .2, -.02), (w, 22, .1)); leaves(g, ((0, w), (.4, 20), (.1, 1.1)), int(w*1100), s=.15); leaves(g, ((w*.1, w*.6), (9, 16), (1, 2.6)), 5000, s=.15)
def tancodien(g, w, X):
    body(g, w, 4, 'trangt', 14, 'trim', balc=None, nwin=1, win='glass'); [g.tube('trim', [(w/2+.95*math.cos(q*math.pi/12), -.08, 3.5+3.4*k+2.4+.8*math.sin(q*math.pi/12)) for q in range(13)], .08, 6) for k in range(3)]
    for z in (6.9, 10.3): g.box('trim', (w/2-1.4, -.8, z-.05), (w/2+1.4, 0, z+.1)); [g.tube('black', [(w/2-1.35+i*.15, -.72, z+.1), (w/2-1.35+i*.15, -.82, z+.5), (w/2-1.35+i*.15, -.72, z+.95)], .01, 4) for i in range(19)]; g.box('black', (w/2-1.4, -.75, z+.95), (w/2+1.4, -.71, z+1))
    g.box('trim', (.3, -.1, 13.9), (w-.3, .4, 15)); g.box('black', (.5, -.03, .1), (w-.5, 0, 2.8)); g.box('ton', (0, -1.6, 3), (w, 0, 3.1)); sign(g, w+.1, w+1.2, -2.4, .15, 1.7, 'trang', [('GỘI ĐẦU', 'do', 1), ('THƯ GIÃN', 'do', 1), ('DƯỠNG SINH', 'xanhduong', .8)], X)
def nhagian(g, w, X): g.box('nhalam', (1, 1, 0), (5, 9, 2.9)); g.box('black', (1.7, .96, .1), (3.6, 1, 2.3)); leaves(g, ((.4, 5.6), (.2, 3.2), (2.7, 3.5)), 5000, s=.12); leaves(g, ((.6, 5.4), (.2, 2.4), (3.0, 3.6)), 500, 'hoavang', .08); [g.box('nau', (5.4+i*.16, 1.4, 0), (5.52+i*.16, 1.44, 1.7)) for i in range(int((w-5.6)/.16))]; leaves(g, ((5.6, w-.3), (.2, 1.2), (.1, .9)), 1400, s=.15); [g.lathe('trang', (x, .5, 0), [(.16, 0), (.22, .35), (.2, .35)], 12) for x in (1.3, 4.4)]
def gachtho(g, w, X):
    g.box('brick', (0, 1.5, 0), (w, 14, 10.6)); [g.box('moc', (-.05, -.1, z), (w+.05, 14, z+.25)) for z in (3.4, 6.9, 10.4)]; [g.box('moc', (x, 0, 0), (x+.3, .3, 10.4)) for x in (0, w/2-.15, w-.3)]; [g.box('black', (x, 1.46, z+.9), (x+1.3, 1.5, z+2.4)) for x in (1, w-2.4) for z in (3.6, 7.1)]; tarp(g, 'den', .3, w-.3, 1.4, -.5, 3.2, 1.9, .5); sign(g, 0, w, -.6, 2.7, 3.6, 'vang', [('TỔNG KHO PHÂN PHỐI GHẾ MASSAGE', 'nau', 1), ('CHÍNH HÃNG', 'do', .8)], X)
    [g.tube('bia', [(random.uniform(0, w), -.4, 0), (random.uniform(0, w), -.35, 10)], .035, 5) for _ in range(9)]
def lietke(g, w, X):   # lien ke tan co dien 5 tang da xong (2023)
    n = round(w/5); q = w/n; g.box('trangt', (0, 0, 0), (w, 14, 18))
    for i in range(n):
        a = i*q; [g.box('trim', (a-.12, -.22, 3.6), (a+.22, 0, 17.4))]; shut(g, a+.5, a+q-.4, 3, 'white'); g.box('trim', (a, -.7, 3.4), (a+q, 0, 3.7)); [g.box('pave', (a+.2, -.35*(4-k), 0), (a+q, 0, .15*(k+1))) for k in range(4)]
        for k in range(4): z = 3.8+k*3.4; g.box('glass', (a+1.1, -.03, z+.3), (a+q-1, 0, z+2.5)); g.box('trim', (a+.9, -.1, z+2.5), (a+q-.8, 0, z+2.75)); k in (0, 2) and ([g.box('black', (a+1+j*.16, -.5, z+.1), (a+1.02+j*.16, -.48, z+.95)) for j in range(int((q-2)/.16)+1)], g.box('black', (a+.95, -.52, z+.95), (a+q-.9, -.46, z+1)), g.box('trim', (a+.9, -.6, z-.05), (a+q-.8, 0, z+.1)))
    g.box('trim', (-.2, -.5, 17.6), (w+.2, 14, 18.1))
for a, b, f in ((-1, 8.5, quanbun), (24, 27.6, tancodien), (18.5, 23.8, lodat), (30, 40, nhagian), (41, 50, gachtho)): He(a, b, f, 'Dong_%02d' % int(a+2))
He(9.4, 18, nhaphucay, 'Dong_PhuCay')
He(51, 150, lodat, 'Dong_LoCo'); He(152, 172, lambda g, w, X: lietke(g, w, X), 'Dong_LienKeNam', 8.4)
X, w = fr(EAST, 60, 150, 52, True); g = B(); lietke(g, w, X); g.done('Dong_LienKeSau', X)
g = B()
for s in range(12, 176, 11): p, t = at(EAST, s); q = Vector((-t.y, t.x, 0)); r = p+q*5.6; tree(r.x, r.y, 6.4 if s < 60 else 5.4, .11, 9000, I); bed(g, r, 'kerb')
for s in range(6, 180, 28): p, t = at(EAST, s); q = Vector((-t.y, t.x, 0)); r = p+q*4.1; g.tube('steel', [r, r+Vector((0, 0, 7.4)), r-q*.6+Vector((0, 0, 8.1)), r-q*2.2+Vector((0, 0, 8.4))], .07, 8, .04); c = r-q*2.5+Vector((0, 0, 8.4)); g.box('den', (c.x-.3, c.y-.12, c.z-.05), (c.x+.3, c.y+.12, c.z+.05))
p, t = at(EAST, 6); leaves(g, ((56, 62), (52, 55), (.4, 3)), 5000, s=.12); leaves(g, ((56, 62), (52, 55), (.8, 3.2)), 3200, 'hoagiay', .09); g.done('CayDenDong', I, smooth=('bark',))
def Hs(a, b, f, nm): H(a, b, f, nm, 7, SOUTH, True)
def duonghue(g, w, X): g.box('nau', (0, 0, 0), (w, 9, 3.4)); g.box('kemnha', (-.2, -1.2, 3), (w+.2, .2, 5)); text('DƯƠNG HUỆ', w/2, -1.23, 4.35, w*.8, .7, 'vang', X); text('NAIL DESIGN - SPA - EYELASH', w/2, -1.23, 3.5, w*.85, .3, 'vang', X); g.box('glass', (.6, -.05, .2), (w-.6, 0, 2.6)); [g.box('steel', (x, -.08, .1), (x+.08, 0, 2.7)) for x in (.6, w/2-.5, w/2+.5, w-.7)]
def kiot(g, w, X): g.box('moc', (0, 0, 0), (w, 7, 3.2)); gate_fold(g, .4, w/2-.2, 2.6, 'trangt'); shut(g, w/2+.2, w-.4, 2.6, 'steel'); sign(g, 0, w, -.6, 2.9, 4.4, 'plate', [('SỬA CHỮA ĐIỆN NƯỚC', 'vang', 1)], X)
def nhamoc3(g, w, X): g.box('moc', (0, 4, 0), (w, 14, 10.5)); [g.box('moc', (-.2, 3.8, z), (w+.2, 14, z+.2)) for z in (3.6, 7.1, 10.5)]; window(g, w/2, w/2+1.3, 4.6, 6.4, 4, 2, 'moc', 'ngoc'); g.box('brick', (0, 0, 0), (w, 3.4, 1.8)); g.add('baxam', [(-.2, -.4, 1.8), (w+.2, -.4, 1.8), (w+.2, 3.6, 2.6), (-.2, 3.6, 2.6)], [(0, 1, 2, 3)])
def vang3(g, w, X): body(g, w, 3, 'kemvang', 12, 'dao' if 'dao' in M else 'orange', balc='orange', nwin=2, roof='tile'); shut(g, .5, w-.5, 2.7, 'white')
def gach3(g, w, X): body(g, w, 3, 'brick', 12, 'trangt', balc='trangt', nwin=2, roof='tile'); shut(g, .5, w-.5, 2.8, 'white')
def xuongluoi(g, w, X): g.box('brick', (0, .5, 0), (w, 9, 2.8)); g.box('black', (.6, .45, .1), (2.4, .5, 2.6)); [g.box('songgo', (x, .3, 0), (x+.35, .6, 3)) for x in (.2, 2.45)]; g.box('ngocdam', (2.8, .3, 1.6), (w, .34, 4)); [g.box('steel', (i*.14, .3, 2.8), (i*.14+.02, .32, 4)) for i in range(int(2.8/.14))]
for a, b, f in ((3, 11, duonghue), (11.2, 17, kiot), (17.6, 24, nhamoc3), (24.4, 30, vang3), (30.2, 35.4, gach3), (35.6, 42.4, xuongluoi)): Hs(a, b, f, 'Nam_%02d' % int(a))
p, t = at(SOUTH, 38); car(p.x+t.y*-5.2, p.y-5.4, 2.6, 'paintw')
# nen dat trong (khong co khoi nha ngau nhien)
from mathutils.geometry import delaunay_2d_cdt
box = [(-200, -240), (240, -240), (240, 200), (-200, 200)]; V2 = [Vector(p) for p in box]+[Vector((p+n*.25)[:2]) for p, n in zip(RING, OUT)]; v, _, f, _, _, of = delaunay_2d_cdt(V2, [], [[0, 1, 2, 3], list(range(4, 4+N_))], 1, 1e-4); g = B(); g.add('ground', [(*p, -.03) for p in v], [t for t, o in zip(f, of) if o == [0]]); g.done('NenDat', I)
cam = light(); S.cycles.samples = 24; cam.data.lens = 21; bpy.ops.wm.save_as_mainfile(filepath=str(R/'build/vong_ao.blend')); print('FACES', sum(len(o.data.polygons) for o in S.objects if o.type == 'MESH'))
def wp(s, q, z=1.65): p, t = at(PATH, s); r = p+Vector((-t.y, t.x, 0))*q; return Vector((r.x, r.y, z))
SH = {'taybac': (wp(26, -.6), wp(48, .2, 2)), 'hc': (wp(43, 3.4), wp(33, -3, 2.6)), 'giua': (wp(66, 1.2), wp(92, .8, 1.9)), 'nam': (wp(140, .8), wp(168, 1, 1.7)), 'ao': (wp(72, 3.2), Vector((40, 0, 2.5))), 'dong': (Vector((*at(EAST, 62)[0][:2], 1.65)), Vector((*at(EAST, 20)[0][:2], 2.6))), 'bac': (Vector((50, 24, 1.65)), Vector((22, 60, 4)))}
only = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else SH
for n in only: a, b = SH[n]; cam.location = a; cam.rotation_euler = (b-a).to_track_quat('-Z', 'Y').to_euler(); S.render.filepath = str(R/f'build/ao_{n}.png'); bpy.ops.render.render(write_still=True)
