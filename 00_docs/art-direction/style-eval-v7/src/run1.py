import sys; sys.path.insert(0,'/tmp/w/src')
from styles import *
im=load('/mnt/project-files/collage-style/avatar-kit/style-refs/pier2.jpg',640)
im.save('/tmp/w/out/0_orig.png')
for n,f in [('A',A_collage),('B',B_papercut),('C',C_lowpoly),('D',D_halftone),('E',E_flat_illus),('F',F_pixel)]:
    f(im).save(f'/tmp/w/out/v1_{n}.png'); print(n)
