"""OSM -> layout.json: duong, ao, lo nha tam (khoi tho). Don vi met, x=dong, y=bac."""
import json, math, random, collections
from pathlib import Path
R = Path(__file__).resolve().parent.parent
LA0, LO0 = 21.1148, 105.9709
BOX = (-175, -160, 235, 190)
WIDTH = dict(primary=9, secondary=8, tertiary=6.5, residential=4, service=2.6, living_street=4, footway=1.6, path=1.6)
random.seed(7)

def xy(p): return ((p['lon']-LO0)*111320*math.cos(math.radians(LA0)), (p['lat']-LA0)*110750)
def inbox(p, m=0): return BOX[0]-m <= p[0] <= BOX[2]+m and BOX[1]-m <= p[1] <= BOX[3]+m
def pip(p, poly):
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:]+poly[:1]):
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < (x2-x1)*(p[1]-y1)/(y2-y1)+x1: c = not c
    return c
def segd(p, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]; q = dx*dx+dy*dy
    t = max(0, min(1, ((p[0]-a[0])*dx+(p[1]-a[1])*dy)/q)) if q else 0
    return math.dist(p, (a[0]+t*dx, a[1]+t*dy))
def sat(A, B):
    for P in (A, B):
        for a, b in zip(P, P[1:]+P[:1]):
            n = (b[1]-a[1], a[0]-b[0])
            pa = [n[0]*x+n[1]*y for x, y in A]; pb = [n[0]*x+n[1]*y for x, y in B]
            if max(pa) <= min(pb)+1e-6 or max(pb) <= min(pa)+1e-6: return False
    return True

roads, water, areas, blds = [], [], [], []
for e in json.loads((R/'data/osm.json').read_text())['elements']:
    t, g = e.get('tags', {}), e.get('geometry')
    if not g: continue
    P = [xy(p) for p in g]
    if not any(inbox(p, 40) for p in P): continue
    closed = P[0] == P[-1] and len(P) > 3
    if t.get('highway') in WIDTH: roads.append(dict(id=e['id'], name=t.get('name', ''), kind=t['highway'], w=WIDTH[t['highway']], pts=P))
    elif closed and t.get('natural') == 'water': water.append(dict(id=e['id'], name=t.get('name', ''), pts=P[:-1]))
    elif closed and 'building' in t: blds.append(dict(id=e['id'], name=t.get('name', ''), pts=P[:-1], floors=int(t.get('building:levels', 2))))
    elif closed and t.get('amenity') in ('place_of_worship', 'marketplace', 'townhall', 'school'): areas.append(dict(id=e['id'], name=t.get('name', ''), kind=t['amenity'], pts=P[:-1]))

lots, grid = [], collections.defaultdict(list)
def ok(q, own):
    c = (sum(p[0] for p in q)/4, sum(p[1] for p in q)/4)
    if not inbox(c): return False
    test = q+[c]+[((a[0]+b[0])/2, (a[1]+b[1])/2) for a, b in zip(q, q[1:]+q[:1])]
    if any(pip(p, z['pts']) for z in water+areas+blds for p in test): return False
    # chua 3 m bo ao cho ke, lan can, cay
    if any(segd(p, a, b) < 3 for w in water for a, b in zip(w['pts'], w['pts'][1:]+w['pts'][:1]) for p in test): return False
    for r in roads:
        lim = r['w']/2 + (0.2 if r['id'] == own else 0.4)
        if any(segd(p, a, b) < lim for a, b in zip(r['pts'], r['pts'][1:]) for p in test): return False
    k = (int(c[0]//25), int(c[1]//25))
    return not any(sat(q, o) for i in (-1, 0, 1) for j in (-1, 0, 1) for o in grid[k[0]+i, k[1]+j])
for r in sorted(roads, key=lambda r: -r['w']):
    if r['kind'] in ('footway', 'path'): continue
    for a, b in zip(r['pts'], r['pts'][1:]):
        L = math.dist(a, b)
        if L < 3: continue
        u = ((b[0]-a[0])/L, (b[1]-a[1])/L)
        for s in (1, -1):
            n = (-u[1]*s, u[0]*s); d = 0
            while d < L-2.5:
                w = min(random.choice((4, 4.5, 5, 5, 6, 7)), L-d)
                for dep in (15, 11, 7):
                    o = r['w']/2+0.3
                    q = [(a[0]+u[0]*i+n[0]*j, a[1]+u[1]*i+n[1]*j) for i, j in ((d, o), (d+w, o), (d+w, o+dep), (d, o+dep))]
                    if ok(q, r['id']):
                        c = (sum(p[0] for p in q)/4, sum(p[1] for p in q)/4)
                        grid[int(c[0]//25), int(c[1]//25)].append(q)
                        lots.append(dict(pts=q, floors=random.choices((1, 2, 3, 4, 5), (1, 3, 5, 4, 1))[0], road=r['name'], guess=True)); break
                d += w
out = dict(origin=[LA0, LO0], box=BOX, roads=roads, water=water, areas=areas, buildings=blds, lots=lots)
(R/'data/layout.json').write_text(json.dumps(out, ensure_ascii=False))
print('roads', len(roads), 'water', len(water), 'areas', [(a['name'], a['kind']) for a in areas], 'buildings', len(blds), 'lots', len(lots))
