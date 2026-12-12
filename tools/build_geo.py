"""Build NZ_LAND_GEO for the kiwi guide from Natural Earth 1:10m admin-1 (public domain).
Usage: python3 -I build_geo.py <nz_adm1.json> <out.json> [tolerance_deg] [round_dp]"""
import json, sys, math
src, out = sys.argv[1], sys.argv[2]
TOL = float(sys.argv[3]) if len(sys.argv) > 3 else 0.005
DP  = int(sys.argv[4]) if len(sys.argv) > 4 else 3
KEEP = {'NZ-NTL':'NTL','NZ-AUK':'AUK','NZ-WKO':'WKO','NZ-BOP':'BOP','NZ-GIS':'GIS','NZ-HKB':'HKB',
        'NZ-TKI':'TKI','NZ-MWT':'MWT','NZ-WGN':'WGN','NZ-TAS':'TAS','NZ-NSN':'NSN','NZ-MBH':'MBH',
        'NZ-WTC':'WTC','NZ-CAN':'CAN','NZ-OTA':'OTA','NZ-STL':'STL'}
def dp(pts, tol):
    if len(pts) < 3: return pts
    keep = [False]*len(pts); keep[0] = keep[-1] = True
    stack = [(0, len(pts)-1)]
    while stack:
        a, b = stack.pop()
        ax, ay = pts[a]; bx, by = pts[b]
        dx, dy = bx-ax, by-ay; L = math.hypot(dx, dy)
        best, bi = -1, -1
        for i in range(a+1, b):
            px, py = pts[i]
            d = abs(dy*(px-ax) - dx*(py-ay))/L if L else math.hypot(px-ax, py-ay)
            if d > best: best, bi = d, i
        if best > tol:
            keep[bi] = True; stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]
def area(r):
    return abs(sum(r[i][0]*r[i+1][1]-r[i+1][0]*r[i][1] for i in range(len(r)-1)))/2
feats = []; npts = 0
for f in json.load(open(src))['features']:
    code = KEEP.get(f['properties'].get('iso_3166_2'))
    if not code: continue
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    outp = []
    for poly in polys:
        rings = []
        for i, r in enumerate(poly):
            if area(r) < (0.0008 if i == 0 else 0.002): continue   # drop specks of islet / tiny holes
            s = dp(r, TOL)
            s = [[round(x, DP), round(y, DP)] for x, y in s]
            if len(s) >= 4: rings.append(s)
        if rings and len(rings[0]) >= 4: outp.append(rings)
    npts += sum(len(r) for p in outp for r in p)
    feats.append({'type':'Feature','id':code,'properties':{'k':'nz'},
                  'geometry':{'type':'MultiPolygon','coordinates':outp}})
json.dump({'type':'FeatureCollection','features':feats}, open(out,'w'), separators=(',',':'))
print(len(feats), 'regions', npts, 'points')
