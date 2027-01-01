"""Makes geo.json (map shapes) from the us-atlas files states-albers-10m.json and states-10m.json.
Usage: python3 _src/make_geo.py <folder with the two files>. Needs shapely. Only run it to change the map's shapes."""
import json, math, sys
from pathlib import Path
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely.affinity import affine_transform, translate
from shapely import coverage_simplify
SRC = Path(sys.argv[1])
F = {'1': 'ME MA NH RI PR', '2': 'CT NY VT', '3': 'DE NJ PA VI', '4': 'MD NC SC VA WV', '5': 'LA MS TX', '6': 'KY MI OH TN', '7': 'IL IN WI', '8': 'AR IA MN MO NE ND SD', '9': 'AK AZ CA HI ID MT NV OR WA GU MP', '10': 'CO KS NM OK UT WY', '11': 'AL FL GA', 'DC': 'DC'}
FIPS = dict(zip('AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR VI GU MP'.split(),
    '01 02 04 05 06 08 09 10 11 12 13 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 44 45 46 47 48 49 50 51 53 54 55 56 72 78 66 69'.split()))


def load(f):
    t = json.load(open(SRC / f)); tr = t.get('transform'); arcs = []
    for a in t['arcs']:
        x = y = 0; o = []
        for dx, dy in a:
            x += dx; y += dy; o.append((x * tr['scale'][0] + tr['translate'][0], y * tr['scale'][1] + tr['translate'][1]))
        arcs.append(o)
    def ring(r):
        o = []
        for i in r:
            p = arcs[i] if i >= 0 else arcs[~i][::-1]; o += p if not o else p[1:]
        return o
    out = {}
    for g in t['objects']['states']['geometries']:
        ps = g.get('arcs') or []
        ps = ps if g['type'] == 'MultiPolygon' else [ps]
        out[str(g['id']).zfill(2)] = unary_union([Polygon(ring(p[0]), [ring(h) for h in p[1:]]).buffer(0) for p in ps if p])
    return out


def d(g, small=1.5):
    o = ''
    for p in (g.geoms if g.geom_type == 'MultiPolygon' else [g]):
        if p.area < small and g.area > 50: continue
        for r in [p.exterior] + [i for i in p.interiors if Polygon(i).area > 3]:
            o += 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in list(r.coords)[:-1]) + 'Z'
    return o


al, ll = load('states-albers-10m.json'), load('states-10m.json')
S = {a: al[FIPS[a]] for a in FIPS if a not in ('HI', 'PR', 'VI', 'GU', 'MP')}
k = list(S)
def simp(tol):
    return dict(zip(k, coverage_simplify([S[a] for a in k], tol)))
fine, rough = simp(0.6), simp(2.6)
# Territories: drawn from their real shapes, each fitted into its own box (x, y, width, height)
BOX = {'HI': (20, 661, 160, 62), 'GU': (282, 661, 60, 62), 'MP': (474, 661, 100, 62), 'PR': (651, 666, 170, 52), 'VI': (878, 663, 140, 58)}
for a, (x, y, w, h) in BOX.items():
    g = ll[FIPS[a]]; c = math.cos(math.radians(g.centroid.y))
    g = affine_transform(g, [c, 0, 0, -1, 0, 0]); b = g.bounds
    if a == 'HI':  # the main islands
        g = unary_union([p for p in g.geoms if p.centroid.x > -161 * c]); b = g.bounds
    if a == 'PR':  # leave out the far-off islet of Mona
        g = max(g.geoms, key=lambda p: p.area) if g.geom_type == 'MultiPolygon' else g; b = g.bounds
    if a == 'MP':  # the three main southern islands, with Rota moved closer; the rest of the chain is long and thin
        g = unary_union([p if -p.centroid.y > 14.5 else translate(p, 0, -0.55) for p in g.geoms if -p.centroid.y < 15.5]); b = g.bounds
    if a == 'VI':  # St. Croix is moved closer to the other islands so that all can be seen
        ps = sorted(g.geoms, key=lambda p: p.centroid.y); cut = (b[1] + b[3]) / 2
        g = unary_union([p if p.centroid.y < cut else translate(p, 0, -0.34) for p in ps]); b = g.bounds
    z = min(w / (b[2] - b[0]), h / (b[3] - b[1]))
    g = affine_transform(g, [z, 0, 0, z, x + w / 2 - z * (b[0] + b[2]) / 2, y + h / 2 - z * (b[1] + b[3]) / 2])
    fine[a] = g.simplify(0.5); rough[a] = g.simplify(1.5)
out = {'circuits': {c: v.split() for c, v in F.items()}, 'shape': {a: d(g, 0) if a in BOX else d(g) for a, g in fine.items()},
       'outline': {c: d(unary_union([fine[s] for s in v.split() if s not in BOX]).buffer(0.3, join_style=2).buffer(-0.3, join_style=2).simplify(0.3)) for c, v in F.items()},
       'rough': {a: d(g, 0 if a in BOX else 12) for a, g in rough.items()},
       'label': {a: [round(z) for z in g.centroid.coords[0]] for a, g in fine.items()}}
json.dump(out, open(Path(__file__).parent / 'geo.json', 'w'))
print({n: len(json.dumps(v)) for n, v in out.items()}, [round(z) for z in S['AK'].bounds], [round(z) for z in S['TX'].bounds])
