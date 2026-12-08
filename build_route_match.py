#!/usr/bin/env python3
"""Build a compact spatial lookup from existing OSRM route files; no network."""
import json, math, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
CELL = .01
H = (49.67972,37.18282)
def main():
    paths=sorted((ROOT/'city-routes').glob('*.json'))
    if not paths: raise SystemExit('ERROR: No files in city-routes. Extract this package into donse-publish.')
    cells={}; ids=[]; rejected=[]
    for i,f in enumerate(paths,1):
        try:
            if not re.fullmatch(r'(node|way|relation)-\d+',f.stem): raise ValueError('invalid id')
            r=json.loads(f.read_text(encoding='utf-8')); g=r['geometry']
            if len(g)<2 or any(len(p)!=2 or not all(isinstance(v,(int,float)) and math.isfinite(v) for v in p) or not (43<=p[0]<=64 and 24<=p[1]<=40.5) for p in g): raise ValueError('invalid geometry')
            if math.hypot((g[-1][0]-H[0])*.8,g[-1][1]-H[1])>.009: raise ValueError('wrong destination')
            if any(not isinstance(r[k],(int,float)) or not math.isfinite(r[k]) or r[k]<0 for k in ('distance_km','duration_min')): raise ValueError('invalid metrics')
        except Exception as e:
            rejected.append((f.name,str(e))); continue
        idx=len(ids); ids.append(f.stem)
        # Sample long segments as well as existing vertices. Four representatives per cell
        # (one per quadrant), chosen nearest to its centre; route files remain authoritative.
        def add(x,y):
            ix,iy=math.floor(x/CELL),math.floor(y/CELL)
            qx,qy=int(x/CELL-ix>=.5),int(y/CELL-iy>=.5)
            q=qx+2*qy; cx=(ix+.25+.5*qx)*CELL; cy=(iy+.25+.5*qy)*CELL
            score=((x-cx)*.82)**2+(y-cy)**2
            k=(ix,iy); a=cells.get(k)
            if a is None: a=[None]*4; cells[k]=a
            if a[q] is None or score<a[q][0]: a[q]=(score,idx,round(x,6),round(y,6))
        add(*g[0])
        for (x,y),(xx,yy) in zip(g,g[1:]):
            n=max(1,math.ceil(max(abs(xx-x),abs(yy-y))/.003))
            for j in range(1,n+1):
                t=j/n; add(x+(xx-x)*t,y+(yy-y)*t)
        if i%100==0: print(f'{i}/{len(paths)} routes indexed',flush=True)
    if not ids: raise SystemExit('ERROR: No valid routes')
    compact={f'{x},{y}':[[v[1],v[2],v[3]] for v in a if v is not None] for (x,y),a in cells.items()}
    target=ROOT/'route-match-index.json'; temp=target.with_suffix('.tmp')
    temp.write_text(json.dumps({'schema':1,'cell':CELL,'ids':ids,'cells':compact},separators=(',',':'),allow_nan=False),encoding='utf-8'); temp.replace(target)
    print(f'{len(ids)} valid routes; {len(rejected)} rejected; {len(cells)} cells; {target.stat().st_size/1e6:.2f} MB')
    for name,e in rejected: print('SKIPPED:',name,e)
    print('Route matching index ready:',target.name)
if __name__=='__main__': main()
