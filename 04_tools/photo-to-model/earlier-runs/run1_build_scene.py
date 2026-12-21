# 在 Blender(bpy) 組裝並渲染視差畫面。用法：python build_scene.py -- <mode> <相機x座標逗號分隔> <輸出資料夾>
# mode: layers(分層紙片) / mesh(整張照片依深度做成起伏網格) / meshcut(網格在深度落差處切開＋背景補洞層)
import bpy, sys, math, json, numpy as np, os, cv2
argv = sys.argv[sys.argv.index('--') + 1:]
mode = argv[0]; xs = [float(v) for v in argv[1].split(',')]; outdir = argv[2]
R = '/mnt/project-files/tech-checks/photo-to-model/run1/'
os.makedirs(outdir, exist_ok=True)
W0, H0 = 1170, 867; RW = 800; RH = int(RW * H0 / W0)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 6; sc.cycles.use_denoising = False
sc.render.resolution_x = RW; sc.render.resolution_y = RH
sc.view_settings.view_transform = 'Standard'; sc.cycles.max_bounces = 2; sc.cycles.transparent_max_bounces = 16
cam_d = bpy.data.cameras.new('c'); cam_d.lens = 44; cam_d.sensor_width = 36; cam_d.sensor_fit = 'HORIZONTAL'
cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam.rotation_euler = (math.pi / 2, 0, 0)
tanh = (36 / 2) / 40  # 場景以 40mm 建立；相機用 44mm 等於放大約 10% 以遮住邊緣
NEAR, FAR = 3.0, 40.0
def Zof(d): return 1.0 / (1.0 / FAR + d * (1.0 / NEAR - 1.0 / FAR))
def mat(path, alpha=True):
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path); t.interpolation = 'Linear'; t.extension = 'EXTEND'
    e = nt.nodes.new('ShaderNodeEmission'); o = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(t.outputs['Color'], e.inputs['Color'])
    if alpha:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(t.outputs['Alpha'], mx.inputs['Fac']); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs['Surface'])
    else:
        nt.links.new(e.outputs[0], o.inputs['Surface'])
    return m
def plane(name, Z, path, alpha=True):
    w = 2 * Z * tanh; h = w * H0 / W0
    me = bpy.data.meshes.new(name); me.from_pydata([(-w/2, Z, -h/2), (w/2, Z, -h/2), (w/2, Z, h/2), (-w/2, Z, h/2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.data.materials.append(mat(path, alpha)); return ob
if mode == 'layers':
    for m in json.load(open(R + '03_layers/layers.json')):
        Z = Zof(m['depth']) if m['k'] > 0 else FAR
        plane(f"L{m['k']}", Z, R + f"03_layers/layer_{m['k']}.png")
else:
    d = np.load(R + '02_depth/da2s_depth.npy'); d8 = cv2.medianBlur((d * 255).astype(np.uint8), 7).astype(np.float32) / 255
    d8 = cv2.bilateralFilter(d8, 9, 0.08, 9)
    GW, GH = 300, 222
    dd = cv2.resize(d8, (GW + 1, GH + 1), interpolation=cv2.INTER_AREA); Z = Zof(dd)
    cut = (mode == 'meshcut')
    if cut: plane('BG', FAR, R + '03_layers/layer_0.png', alpha=False)
    verts = []; uvs = []
    for j in range(GH + 1):
        for i in range(GW + 1):
            u = i / GW; v = 1 - j / GH; z = Z[j, i]; w = 2 * z * tanh; h = w * H0 / W0
            verts.append(((u - .5) * w, z, (v - .5) * h)); uvs.append((u, v))
    faces = []
    for j in range(GH):
        for i in range(GW):
            a = j * (GW + 1) + i; b = a + 1; c = a + GW + 2; e_ = a + GW + 1
            if cut:
                zs = [Z[j, i], Z[j, i+1], Z[j+1, i+1], Z[j+1, i]]
                if max(zs) / min(zs) > 1.12: continue
            faces.append((a, b, c, e_))
    me = bpy.data.meshes.new('mesh'); me.from_pydata(verts, [], faces); uv = me.uv_layers.new()
    for p in me.polygons:
        for li, vi in zip(p.loop_indices, p.vertices): uv.data[li].uv = uvs[vi]
    ob = bpy.data.objects.new('mesh', me); sc.collection.objects.link(ob)
    ob.data.materials.append(mat(R + '01_photos/A_200317231_crop.png', False))
for n, x in enumerate(xs):
    cam.location = (x, 0, 0); sc.render.filepath = f"{outdir}/f{n:02d}.png"; bpy.ops.render.render(write_still=True)
print('done')
