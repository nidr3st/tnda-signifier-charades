import sys, json, urllib.request, urllib.parse
q=sys.argv[1]
u='https://collectionapi.metmuseum.org/public/collection/v1.1/search?isOpenAccess=true&hasImages=true&q='+urllib.parse.quote(q)
r=json.load(urllib.request.urlopen(u,timeout=30))
ids=r.get('objectIDs') or []
print(q,r.get('total'))
for i in ids[:int(sys.argv[2]) if len(sys.argv)>2 else 8]:
    try:
        o=json.load(urllib.request.urlopen(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}',timeout=30))
        print(i,o['title'][:60],'|',o['artistDisplayName'][:30],'|',o['objectDate'],'|',o['classification'],'|',o['isPublicDomain'],'|',o['primaryImageSmall'][-40:])
    except Exception as e: print(i,'err',e)
