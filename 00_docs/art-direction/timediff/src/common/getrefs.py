import json, urllib.request, os, sys
ids=[int(x) for x in sys.argv[1:]]
meta={}
for i in ids:
    o=json.load(urllib.request.urlopen(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}',timeout=30))
    u=o['primaryImageSmall'] or o['primaryImage']
    fn=f'refs/met_{i}.jpg'
    if not os.path.exists(fn):
        open(fn,'wb').write(urllib.request.urlopen(u,timeout=60).read())
    meta[i]=dict(title=o['title'],artist=o['artistDisplayName'],date=o['objectDate'],pd=o['isPublicDomain'],url=o['objectURL'],credit=o['creditLine'][:80])
    print(i,o['isPublicDomain'],o['title'][:50],o['objectDate'])
json.dump(meta,open('refs/meta.json','w'),ensure_ascii=False) if not os.path.exists('refs/meta.json') else (lambda m:(m.update(meta),json.dump(m,open('refs/meta.json','w'),ensure_ascii=False)))(json.load(open('refs/meta.json')))
