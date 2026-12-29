"""Khung nha, cua, cong, tuong, mai ngoi, la: tach tu vong_ao.py."""
from dovat import *
for n, c, c2, st in (('ngoc', (.16, .42, .36), (.12, .3, .26), .6), ('lamnhat', (.42, .55, .72), None, .4), ('lamtuong', (.33, .47, .68), None, .4), ('chuoi', (.60, .66, .48), None, .5), ('kemvang', (.76, .63, .42), None, .35), ('cu', (.60, .45, .24), (.42, .35, .24), .8), ('moc', (.36, .34, .30), (.24, .23, .20), .9), ('trangt', (.74, .73, .69), None, .35), ('kemnha', (.72, .66, .54), None, .4)): M[n] = mat('T_'+n, c, c2, stain=st)
M['vang_o'] = mat('OVang', (.66, .47, .24)); M['gachhoa'] = mat('GachHoaHong', (.44, .30, .27), (.34, .25, .23), scale=14, stain=.35); M['dagranit'] = mat('DaXam', (.40, .40, .39), (.33, .33, .32), scale=30); M['nhua'] = mat('Nhua', (.085, .085, .09), (.065, .065, .068), scale=60, bump=.3); M['gocvoi'] = mat('GocVoi', (.62, .60, .55), stain=.5)
M['co'] = mat('Co', (.10, .15, .035), (.16, .15, .06), scale=2.5, bump=.4); M['songgo'] = mat('SongGo', (.36, .09, .04), rough=.5); M['ngocdam'] = mat('CuaNgoc', (.02, .30, .25), rough=.4); M['hoagiay'] = mat('HoaGiay', (.75, .04, .25)); M['hoavang'] = mat('HoaVang', (.75, .30, .03)); M['chovang'] = mat('ChoVang', (.50, .27, .09)); M['nau'] = mat('SatNau', (.16, .07, .05), rough=.6, stain=.4)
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
