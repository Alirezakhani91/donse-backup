"""Extend DONSE's seed data using a local Iran OSM PBF and the supplied article.
No API key or persistent server. Review ambiguous matches; never invent coordinates.
"""
import argparse, csv, json, math, re, unicodedata
from pathlib import Path
from urllib.parse import urljoin, urlparse
from collections import defaultdict
HERE=Path(__file__).resolve().parent
HOTEL=(37.18282,49.67972)
ARTICLE='https://www.eghamat24.com/blog/67467/gilan-attractions'
def norm(s):
    s=unicodedata.normalize('NFKC',str(s)).translate(str.maketrans('يىك','ییک'))
    return re.sub(r'[\W_\u200c]+','',s).casefold()
def km(lat,lon):
    a,b=map(math.radians,HOTEL);c,d=map(math.radians,(lat,lon));v=math.sin((c-a)/2)**2+math.cos(a)*math.cos(c)*math.sin((d-b)/2)**2
    return round(6371*2*math.asin(min(1,math.sqrt(v))),3)
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def write(p,x):
    tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8');tmp.replace(p)
def article_update(items):
    import requests
    from bs4 import BeautifulSoup
    r=requests.get(ARTICLE,timeout=45,headers={'User-Agent':'DONSE guest guide data update/1.0'});r.raise_for_status()
    soup=BeautifulSoup(r.text,'html.parser'); heads={norm(h.get_text(' ',strip=True)):h for h in soup.select('h3,h4')}; count=0
    for x in items:
        h=heads.get(norm(x['name']))
        if h is None: continue
        for el in h.next_elements:
            if getattr(el,'name',None) in ('h1','h2','h3','h4'): break
            if getattr(el,'name',None)=='img' and not x.get('image'):
                for key in ('data-lazy-src','data-src','src'):
                    u=urljoin(ARTICLE,el.get(key,'')); q=urlparse(u)
                    if q.scheme=='https' and q.netloc in ('www.eghamat24.com','eghamat24.com') and '/uploads/' in q.path and re.search(r'\.(jpg|jpeg|png|webp)$',q.path,re.I):
                        x['image']=u;x['imageCredit']='اقامت۲۴';x['imageReview']='matched article heading; verify photo before production';count+=1;break
            if getattr(el,'name',None)=='p':
                t=el.get_text(' ',strip=True);m=re.match(r'^\s*(آدرس|نشانی|ساعت کاری|ساعت بازدید)\s*[:：]\s*(.+)$',t)
                if m:
                    k='address' if m[1] in ('آدرس','نشانی') else 'openingHours'
                    if not x.get(k): x[k]=m[2][:250]
    print('Additional article images:',count)
def scan(pbf, attractions, services, radius):
    import osmium
    keys=defaultdict(list)
    for i,x in enumerate(attractions):
        name=x['name'];region=x.get('region','');alias={norm(name)}
        if region and name.endswith(' '+region):alias.add(norm(name[:-len(region)].strip()))
        for k in alias:
            if len(k)>=5:keys[k].append(i)
    found=defaultdict(list); new=[]
    def service(t):
        if t.get('amenity') in ('atm','bank','pharmacy'):return t['amenity']
        if t.get('shop') in ('supermarket','convenience','grocery'):return 'grocery'
    def candidate(t):return t.get('tourism') not in (None,'hotel','guest_house','hostel','motel') or bool(t.get('historic')) or t.get('leisure') in ('park','nature_reserve','garden','water_park','amusement_arcade') or t.get('natural') in ('peak','water','wood','beach','cave_entrance','waterfall') or t.get('waterway')=='waterfall' or t.get('place') in ('village','hamlet','town') or t.get('amenity') in ('place_of_worship','marketplace')
    class H(osmium.SimpleHandler):
        def process(self,t,lat,lon,typ,id):
            if not (36.2<=lat<=38.6 and 48.3<=lon<=50.7):return
            name=t.get('name:fa') or t.get('name') or ''
            distance=km(lat,lon); source=f'https://www.openstreetmap.org/{typ}/{id}'
            cat=service(t)
            if cat and distance<=radius:
                default={'atm':'خودپرداز','bank':'بانک','pharmacy':'داروخانه','grocery':'فروشگاه مواد غذایی'}[cat]; address='، '.join(t[k] for k in ('addr:city','addr:street','addr:housenumber') if t.get(k))
                new.append(dict(category=cat,name=name or default,lat=lat,lon=lon,km=distance,address=address,phone=t.get('contact:phone') or t.get('phone') or '',openingHours=t.get('opening_hours',''),source=source,locationType='نقطه ثبت‌شده در OSM' if typ=='node' else 'مرکز هندسی حدود عارضه در OSM؛ نه ورودی'))
            if name and candidate(t):
                for i in keys.get(norm(name),[]):found[i].append(dict(name=name,lat=lat,lon=lon,km=distance,locationSource=source,locationType='نقطه ثبت‌شده در OSM' if typ=='node' else 'مرکز حدود عارضه در OSM؛ نه ورودی',tags={k:t[k] for k in ('tourism','historic','natural','place','leisure','amenity') if k in t}))
        def node(self,n):
            if n.location.valid():self.process(dict(n.tags),n.location.lat,n.location.lon,'node',n.id)
        def way(self,w):
            t=dict(w.tags)
            if not service(t) and not candidate(t):return
            pos=[(n.lat,n.lon) for n in w.nodes if n.location.valid()]
            if pos:
                la,lo=zip(*pos);self.process(t,(min(la)+max(la))/2,(min(lo)+max(lo))/2,'way',w.id)
    H().apply_file(str(pbf),locations=True,idx='flex_mem')
    # No automatic publishing of unreviewed name matches. Exact names may recur in different towns.
    review=[]
    for i,a in found.items():
        if attractions[i].get('lat') is not None:continue
        for c in a:review.append({'id':attractions[i]['id'],'article_name':attractions[i]['name'],'candidate':c['name'],'lat':c['lat'],'lon':c['lon'],'distance_km':c['km'],'source':c['locationSource'],'type':c['locationType'],'tags':json.dumps(c['tags'],ensure_ascii=False)})
    # preserve prior curated entries; spatial duplicate for same named category only
    for x in sorted(new,key=lambda z:z['km']):
        if any(y['category']==x['category'] and norm(y['name'])==norm(x['name']) and y.get('lat') is not None and abs(y['lat']-x['lat'])<.0005 and abs(y['lon']-x['lon'])<.0006 for y in services):continue
        services.append(x)
    return review

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--pbf',type=Path);ap.add_argument('--website',type=Path,default=HERE);ap.add_argument('--radius',type=float,default=25);ap.add_argument('--no-web',action='store_true');a=ap.parse_args()
    p=a.website/'gilan-attractions.json';q=a.website/'gilan-services.json'; d=read(p);s=read(q)
    if not a.no_web:
        try:article_update(d['places']);write(p,d)
        except Exception as e:print('Article access failed; keeping existing seed:',e)
    if a.pbf:
        if not a.pbf.is_file():ap.error('PBF not found: '+str(a.pbf))
        review=scan(a.pbf,d['places'],s['places'],a.radius);write(q,s)
        out=a.website/'gilan-location-review.csv';fields=['id','article_name','candidate','lat','lon','distance_km','source','type','tags']
        with out.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(review)
        print('Location candidates for manual review:',len(review),out)
    print('Attractions:',len(d['places']),'with coordinates:',sum(x.get('lat') is not None for x in d['places']),'with images:',sum(bool(x.get('image')) for x in d['places']),'services:',len(s['places']))
if __name__=='__main__':main()
