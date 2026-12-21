# 第二輪 Blender 組裝：分層 + 景深(真實鏡頭模糊) + 三種運鏡
# 用法：python build_scene2.py -- <資料夾> <運鏡> <格數> <取樣數> <輸出>
# 運鏡：dolly(緩慢推進) / orbit_once(繞焦點單次短弧後停) / orbit_loop(慢速繞焦點來回) / slide_fast(第一輪的快速左右，當對照)
import bpy, sys, math, json, os
a = sys.argv[sys.argv.index('--') + 1:]
D, path, NF, SAMP, outdir = a[0], a[1], int(a[2]), int(a[3]), a[4]
os.makedirs(outdir, exist_ok=True)
meta = json.load(open(f'{D}/layers.json')); W0, H0 = meta['W'], meta['H']
RW = 800; RH = int(RW * H0 / W0)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = False
sc.render.resolution_x = RW; sc.render.resolution_y = RH; sc.view_settings.view_transform = 'Standard'
sc.cycles.max_bounces = 2; sc.cycles.transparent_max_bounces = 16
cd = bpy.data.cameras.new('c'); cd.lens = 48; cd.sensor_width = 36; cd.sensor_fit = 'HORIZONTAL'
cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.0
cam = bpy.data.objects.new('cam', cd); sc.collection.objects.link(cam); sc.camera = cam
TH = (36 / 2) / 40
NEAR, FAR = 3.0, 40.0
Zof = lambda d: 1.0 / (1.0 / FAR + d * (1.0 / NEAR - 1.0 / FAR))
def mat(p):
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p); t.extension = 'EXTEND'
    e = nt.nodes.new('ShaderNodeEmission'); o = nt.nodes.new('ShaderNodeOutputMaterial'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(t.outputs['Color'], e.inputs['Color']); nt.links.new(t.outputs['Alpha'], mx.inputs['Fac'])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs['Surface']); return m
zs = {}
for m in meta['layers']:
    Z = Zof(m['depth']) if m['k'] > 0 else FAR; zs[m['k']] = Z
    w = 2 * Z * TH; h = w * H0 / W0
    me = bpy.data.meshes.new('p'); me.from_pydata([(-w/2, Z, -h/2), (w/2, Z, -h/2), (w/2, Z, h/2), (-w/2, Z, h/2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    ob = bpy.data.objects.new(f"L{m['k']}", me); sc.collection.objects.link(ob); ob.data.materials.append(mat(f"{D}/layer_{m['k']}.png"))
# 對焦在「主體」層：取覆蓋率最大的非天空層
focus_k = max([m for m in meta['layers'] if m['k'] > 0], key=lambda m: m['cover'])['k']
ZF = zs[focus_k]; cd.dof.focus_distance = ZF
def ease(u): return u * u * u * (u * (6 * u - 15) + 10)  # smootherstep
def pose(u):
    # 回傳 (x, y, yaw)
    if path == 'dolly':
        e = ease(min(u / 0.85, 1)); return (0.04 * math.sin(e * math.pi), 0.9 * e, 0.0)
    if path == 'orbit_once':
        e = ease(min(u / 0.8, 1)); th = math.radians(-2.5 + 5.0 * e)
        return (ZF * math.sin(th), ZF * (1 - math.cos(th)), th)
    if path == 'orbit_loop':
        th = math.radians(1.6 * math.sin(2 * math.pi * u)); return (ZF * math.sin(th), ZF * (1 - math.cos(th)), th)
    if path == 'slide_fast':
        return (0.25 * math.sin(2 * math.pi * u), 0, 0)
for n in range(NF):
    u = n / NF if path in ('orbit_loop', 'slide_fast') else n / (NF - 1)
    x, y, th = pose(u); cam.location = (x, y, 0); cam.rotation_euler = (math.pi / 2, 0, th)
    sc.render.filepath = f'{outdir}/f{n:03d}.png'; bpy.ops.render.render(write_still=True)
print('focusZ', ZF, 'done')
