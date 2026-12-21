import sys, os, re, importlib.util
sys.path.insert(0,'/mnt/project-files/art-v8/src')
import paper_real as R
def load(name, subs):
    src=open(f'/mnt/project-files/art-v8/src/{name}.py').read()
    for a,b in subs: assert a in src, a; src=src.replace(a,b)
    spec=importlib.util.spec_from_loader(name+'_v', loader=None); m=importlib.util.module_from_spec(spec)
    m.__file__=f'/mnt/project-files/art-v8/src/{name}.py'; exec(compile(src,name,'exec'), m.__dict__); return m
K_SUN={'m':(150,380),'n':(800,110),'e':(300,300),'d':(250,560)}
A_SUN={'n':(1220,240),'d':(1290,380),'e':(1220,240),'z':(800,110)}
for tag,(x,y) in K_SUN.items():
    m=load('scene_khh',[("ellipse_pts(300, 300, r, r, n=72","ellipse_pts(%d, %d, r, r, n=72"%(x,y))])
    m.sheet=R.sheet_real; m.ROOT='/mnt/project-files/art-v8/avatar-kit-v9'; m.build(f'/tmp/td3/work/bg_khh_{tag}.png',avatar=False)
for tag,(x,y) in A_SUN.items():
    m=load('scene_ams',[("ellipse_pts(1220, 240, 80, 80, n=60)","ellipse_pts(%d, %d, 80, 80, n=60)"%(x,y))])
    m.sheet=R.sheet_real; m.ROOT='/mnt/project-files/art-v8/avatar-kit-v9'; m.build(f'/tmp/td3/work/bg_ams_{tag}.png',avatar=False)
print('ok')
