# 第三輪：深度重建網格＋投影貼圖＋Cycles 重新打光（天光、太陽影、AO、真景深、霧）
# 用法：python build_recon.py -- <prep資料夾> <輸出> <模式 still|dolly|orbit> <格數> <寬> <取樣> [relight 0/1]
import bpy, sys, math, os, numpy as np
a = sys.argv[sys.argv.index('--')+1:]
D, out, mode, NF, RW, SAMP = a[0], a[1], a[2], int(a[3]), int(a[4]), int(a[5]); RELIGHT = int(a[6]) if len(a) > 6 else 1
os.makedirs(out, exist_ok=True)
d = np.load(f'{D}/depth_hi.npy'); bgd = np.load(f'{D}/bgdepth_hi.npy'); H0, W0 = d.shape
RH = int(RW*H0/W0)
NEAR, FAR, TH = 3.0, 40.0, (36/2)/40
Zof = lambda x: 1.0/(1.0/FAR + x*(1.0/NEAR-1.0/FAR))
GX, GY = 640, 480
ys = np.linspace(0, H0-1, GY).astype(int); xs = np.linspace(0, W0-1, GX).astype(int)
def grid(depth):
    dd = depth[np.ix_(ys, xs)]; Z = Zof(dd)
    u = np.linspace(0, 1, GX)[None, :].repeat(GY, 0); v = np.linspace(1, 0, GY)[:, None].repeat(GX, 1)
    X = (u-0.5)*2*Z*TH; Zh = (v-0.5)*2*Z*TH*H0/W0
    return dd, np.stack([X, Z, Zh], -1).reshape(-1, 3), np.stack([u, v], -1).reshape(-1, 2)
def make(name, depth, cut):
    dd, P, UV = grid(depth)
    idx = np.arange(GX*GY).reshape(GY, GX)
    a_, b_, c_, d_ = idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]
    if cut:
        st = np.stack([dd[:-1, :-1], dd[:-1, 1:], dd[1:, 1:], dd[1:, :-1]]); keep = (st.max(0)-st.min(0)) < 0.045
    else: keep = np.ones(a_.shape, bool)
    F = np.stack([a_[keep], b_[keep], c_[keep], d_[keep]], -1)
    me = bpy.data.meshes.new(name); me.from_pydata(P.tolist(), [], F.tolist()); me.update()
    uv = me.uv_layers.new(); loops = np.array([l.vertex_index for l in me.loops])
    uv.data.foreach_set('uv', UV[loops].ravel())
    for p in me.polygons: p.use_smooth = True
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return ob
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP
sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.render.resolution_x = RW; sc.render.resolution_y = RH; sc.view_settings.view_transform = 'Standard'; sc.cycles.max_bounces = 3
def material(path, relight):
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
    t = N('ShaderNodeTexImage'); t.image = bpy.data.images.load(path); t.extension = 'EXTEND'
    em = N('ShaderNodeEmission'); df = N('ShaderNodeBsdfDiffuse'); add = N('ShaderNodeAddShader'); out_ = N('ShaderNodeOutputMaterial')
    L(t.outputs['Color'], em.inputs['Color']); L(t.outputs['Color'], df.inputs['Color'])
    em.inputs['Strength'].default_value = 0.78 if relight else 1.0
    cam = N('ShaderNodeCameraData'); 
    mapr = N('ShaderNodeMapRange'); mapr.inputs[1].default_value = 4; mapr.inputs[2].default_value = 45; mapr.inputs[3].default_value = 0; mapr.inputs[4].default_value = 0.10; mapr.clamp = True
    L(cam.outputs['View Z Depth'], mapr.inputs[0])
    mix = N('ShaderNodeMixRGB'); mix.inputs['Color2'].default_value = (0.74, 0.82, 0.92, 1); L(mapr.outputs[0], mix.inputs['Fac']); L(t.outputs['Color'], mix.inputs['Color1'])
    L(mix.outputs[0], em.inputs['Color']); L(mix.outputs[0], df.inputs['Color'])
    if relight:
        L(em.outputs[0], add.inputs[0]); L(df.outputs[0], add.inputs[1]); L(add.outputs[0], out_.inputs['Surface'])
    else: L(em.outputs[0], out_.inputs['Surface'])
    return m
fg = make('fg', d, True); bg = make('bg', bgd, False)
fg.data.materials.append(material(f'{D}/tex.png', RELIGHT)); bg.data.materials.append(material(f'{D}/bgtex.png', RELIGHT))
bg.location = (0, 0.02, 0)   # 背景略往後，避免共面
bg.scale = (1, 1, 1)
# 太陽（左上後方）＋天光
if RELIGHT:
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    sky = nt.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'SINGLE_SCATTERING'; sky.sun_elevation = math.radians(38); sky.sun_rotation = math.radians(-35)
    bgn = nt.nodes.new('ShaderNodeBackground'); bgn.inputs['Strength'].default_value = 0.22; o = nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(sky.outputs[0], bgn.inputs[0]); nt.links.new(bgn.outputs[0], o.inputs[0])
    sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 0.9; sun.angle = math.radians(2.5); sun.color = (1.0, 0.93, 0.82)
    so = bpy.data.objects.new('sun', sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(52), 0, math.radians(125))
else:
    w = bpy.data.worlds.new('w'); sc.world = w; w.color = (0, 0, 0)
cd = bpy.data.cameras.new('c'); cd.lens = 48; cd.sensor_width = 36; cd.sensor_fit = 'HORIZONTAL'
cd.dof.use_dof = bool(RELIGHT); cd.dof.aperture_fstop = 2.0
mid = d[int(H0*0.55):int(H0*0.7), int(W0*0.35):int(W0*0.65)]; ZF = float(Zof(np.median(mid))); cd.dof.focus_distance = ZF
cam = bpy.data.objects.new('cam', cd); sc.collection.objects.link(cam); sc.camera = cam
ease = lambda u: u*u*u*(u*(6*u-15)+10)
def pose(u):
    if mode == 'dolly':
        e = ease(min(u/0.85, 1)); th = math.radians(-1.2+2.4*e); return (ZF*math.sin(th)*0.5, 0.9*e, th*0.5)
    if mode == 'orbit':
        e = ease(min(u/0.8, 1)); th = math.radians(-2.5+5.0*e); return (ZF*math.sin(th), ZF*(1-math.cos(th)), th)
    return (0, 0, 0)
for n in range(NF):
    u = n/max(NF-1, 1); x, y, th = pose(u); cam.location = (x, y, 0); cam.rotation_euler = (math.pi/2, 0, th)
    sc.render.filepath = f'{out}/f{n:03d}.png'; bpy.ops.render.render(write_still=True)
print('ZF', ZF)
