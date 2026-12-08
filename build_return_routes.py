#!/usr/bin/env python3
"""Optional static routes from Gil Khatoon to settlement centres. Use ONLY your own/authorized OSRM endpoint."""
import argparse,json,math,time
from pathlib import Path
from urllib.request import urlopen,Request
from urllib.parse import urlsplit
H=(49.67972,37.18282)
def hav(a,b):
 x,y,z,w=map(math.radians,[*a,*b]);return 12742*math.asin(min(1,math.sqrt(math.sin((w-y)/2)**2+math.cos(y)*math.cos(w)*math.sin((z-x)/2)**2)))
p=argparse.ArgumentParser();p.add_argument('--cities',type=Path,default=Path('iran-cities.json'));p.add_argument('--api',default='http://127.0.0.1:5000/route/v1/driving');p.add_argument('--out',type=Path,default=Path('return-routes'));p.add_argument('--include-villages',action='store_true');p.add_argument('--limit',type=int,default=0);a=p.parse_args()
if urlsplit(a.api).hostname in ('router.project-osrm.org','routing.openstreetmap.de','test.project-osrm.org'):p.error('Do not use public demo endpoints for bulk or commercial routing.')
rows=json.loads(a.cities.read_text(encoding='utf-8'))['cities'];rows=[c for c in rows if a.include_villages or c['kind'] in ('city','town')];a.out.mkdir(parents=True,exist_ok=True);errors=[];success=0
for i,c in enumerate(rows[:a.limit or None]):
 f=a.out/(c['id']+'.json');start=[c['lon'],c['lat']]
 try:
  if f.exists():success+=1;continue
  u=a.api.rstrip('/')+'/'+','.join(map(str,H))+';'+','.join(map(str,start))+'?overview=full&geometries=geojson&steps=false&alternatives=false';req=Request(u,headers={'User-Agent':'DONSE-Return-Route-Builder/32'})
  with urlopen(req,timeout=60) as resp:j=json.load(resp)
  r=j['routes'][0];g=r['geometry']['coordinates']
  if j['code']!='Ok' or len(g)<2 or hav(g[0],H)>1 or hav(g[-1],start)>2:raise ValueError('Route or snap invalid')
  tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps({'geometry':g,'distance_km':r['distance']/1000,'duration_min':r['duration']/60},separators=(',',':')),encoding='utf-8');tmp.replace(f);success+=1
 except Exception as e:errors.append({'id':c['id'],'name':c['name'],'error':str(e)})
 if (i+1)%25==0:print(f'{i+1}/{len(rows[:a.limit or None])}: {success} saved; {len(errors)} errors',flush=True)
(a.out.parent/'return-route-report.json').write_text(json.dumps({'success':success,'errors':errors},ensure_ascii=False,indent=2),encoding='utf-8');print(f'{success} routes ready; {len(errors)} failed.')
