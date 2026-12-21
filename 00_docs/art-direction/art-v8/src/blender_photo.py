"""2.5D 照片紙片：每層是一張真實照片的切片，放在不同景深的平面上，相機左右移動產生視差，太陽光在層間投下柔影。
用法：python blender_photo.py layers.json out_prefix [samples]  → out_prefix_L/C/R.png"""
import sys, json, math, os, bpy
cfg = json.load(open(sys.argv[1])); pre = sys.argv[2]; SAMP = int(sys.argv[3]) if len(sys.argv) > 3 else 48
W, H = cfg['W'], cfg['H']; D = 2000.0
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP
sc.cycles.transparent_max_bounces = 1500; sc.cycles.use_denoising = True
sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100
sc.view_settings.view_transform = 'Standard'
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True
bg = wd.node_tree.nodes['Background']; bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = float(os.environ.get('AMB', 0.68))
def plane(name, file, cx, cy, pw, ph, depth, bump=0.0):
    s = (D + depth) / D
    img = bpy.data.images.load(file); img.alpha_mode = 'STRAIGHT'
    bpy.ops.mesh.primitive_plane_add(size=1, location=((cx - W / 2) * s, -(cy - H / 2) * s, -depth))
    o = bpy.context.active_object; o.scale = (pw * s, ph * s, 1); o.name = name
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); pb = nt.nodes.new('ShaderNodeBsdfPrincipled'); tx = nt.nodes.new('ShaderNodeTexImage')
    tx.image = img; tx.extension = 'CLIP'; pb.inputs['Roughness'].default_value = 0.95
    nt.links.new(tx.outputs['Color'], pb.inputs['Base Color']); nt.links.new(tx.outputs['Alpha'], pb.inputs['Alpha']); nt.links.new(pb.outputs['BSDF'], out.inputs['Surface'])
    o.data.materials.append(m)
for L in cfg['layers']:
    if L.get('full'): plane(L['name'], L['file'], W / 2, H / 2, W * 1.5, H * 1.5, L['depth'])   # 天空放大，避免視差露邊
    else: plane(L['name'], L['file'], L.get('cx', W / 2), L.get('cy', H / 2), L.get('pw', W), L.get('ph', H), L['depth'])
sun = bpy.data.lights.new('s', 'SUN'); sun.energy = float(os.environ.get('SUN', 1.25)); sun.angle = math.radians(float(os.environ.get('SOFT', 7))); sun.color = (1, 0.96, 0.88)
so = bpy.data.objects.new('s', sun); sc.collection.objects.link(so)
t = math.radians(float(os.environ.get('TILT', 11))); so.rotation_euler = (-t, -t, 0)
cam = bpy.data.cameras.new('c'); cam.lens = D * 36 / W; cam.sensor_width = 36; cam.clip_start = 10; cam.clip_end = 40000
co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co
PAR = float(os.environ.get('PAR', 70))
for tag, (cx, cy) in dict(L=(-PAR, 14), C=(0, 0), R=(PAR, 14)).items():
    CZ = float(os.environ.get('CONV', 450)); co.location = (cx, cy, D); co.rotation_euler = (-math.atan(cy / (D + CZ)), math.atan(cx / (D + CZ)), 0)
    sc.render.filepath = f'{pre}_{tag}.png'; bpy.ops.render.render(write_still=True)
print('done')
