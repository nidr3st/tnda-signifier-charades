"""用 Blender（bpy 模組、Cycles CPU）把紙層疊成真實 3D 打光：太陽光（有柔邊）＋環境光，陰影由層間距自然產生。
用法：python blender_stack.py layers_dir out.png [width]"""
import sys, json, math, os
import bpy, mathutils
layers_dir, out = sys.argv[1], sys.argv[2]
RW = int(sys.argv[3]) if len(sys.argv) > 3 else 960
W, H = 1600, 900
rec = json.load(open(layers_dir + '/layers.json'))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'; sc.cycles.samples = int(os.environ.get('SAMPLES', 48))
sc.cycles.transparent_max_bounces = 1500; sc.cycles.use_denoising = True; sc.cycles.denoising_input_passes = os.environ.get('DN', 'RGB')
sc.render.resolution_x = RW; sc.render.resolution_y = int(RW * H / W); sc.render.resolution_percentage = 100
sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -0.35
sc.render.film_transparent = False
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (1, 0.97, 0.92, 1); bg.inputs[1].default_value = 0.8
DZ = float(os.environ.get('DZ', 0.8))
def add_layer(i, file, x, y, lw, lh, text=False, z=0.0, core=False):
    img = bpy.data.images.load(file); img.alpha_mode = 'STRAIGHT'
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x + lw / 2 - W / 2, -(y + lh / 2 - H / 2), z))
    o = bpy.context.active_object; o.scale = (lw, lh, 1)
    m = bpy.data.materials.new(f'm{i}'); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out_n = nt.nodes.new('ShaderNodeOutputMaterial'); pb = nt.nodes.new('ShaderNodeBsdfPrincipled')
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img; tx.interpolation = 'Linear'; tx.extension = 'CLIP'
    pb.inputs['Roughness'].default_value = 0.92
    if core:
        pb.inputs['Base Color'].default_value = (0.93, 0.89, 0.80, 1)
    else:
        nt.links.new(tx.outputs['Color'], pb.inputs['Base Color'])
    nt.links.new(tx.outputs['Alpha'], pb.inputs['Alpha'])
    if not text and not core:
        bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.8; bump.inputs['Distance'].default_value = 0.5
        bw = nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(tx.outputs['Color'], bw.inputs['Color']); nt.links.new(bw.outputs['Val'], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], pb.inputs['Normal'])
    nt.links.new(pb.outputs['BSDF'], out_n.inputs['Surface'])
    o.data.materials.append(m)
    # UV 預設 0-1 滿版，OK
ZS = float(os.environ.get('ZS', 0.05)); Z0 = float(os.environ.get('Z0', 0.22))
def add_core(i, file, x, y, lw, lh, z):
    # 紙厚：在本層下方放兩張同形、偏白的「紙芯」，透視相機下會露出一圈切口側面
    for j, (dz, tint) in enumerate(((0.28, 0.0), (0.56, 0.0))):
        add_layer(f'{i}c{j}', file, x, y, lw, lh, False, z - dz, core=True)
add_layer(0, layers_dir + '/base.png', 0, 0, W, H, False, 0.0)
z = 0.0
for k, r in enumerate(rec, 1):
    z += Z0 + ZS * float(r.get('elev', 4))
    if os.environ.get('CORE', '1') == '1' and not r.get('text', False): add_core(k, r['file'], r['x'], r['y'], r['w'], r['h'], z)
    add_layer(k, r['file'], r['x'], r['y'], r['w'], r['h'], r.get('text', False), z)
cam = bpy.data.cameras.new('c'); cam.type = 'PERSP'; cam.lens = 120; cam.sensor_width = 36; cam.clip_start = 10; cam.clip_end = 30000
co = bpy.data.objects.new('c', cam); D = 1600 * 120 / 36 * 0.98; co.location = (-90, 60, D); sc.collection.objects.link(co); sc.camera = co
co.rotation_euler = (-math.atan(60 / D), -math.atan(90 / D), 0)
sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 2.6; sun.angle = math.radians(5); sun.color = (1, 0.95, 0.86)
so = bpy.data.objects.new('s', sun); sc.collection.objects.link(so)
# 光從左上來、離垂直 25 度：指向右下
so.rotation_euler = (math.radians(14), math.radians(-14), 0)
so.rotation_euler = mathutils.Euler((math.radians(-14), math.radians(-14), 0))
sc.render.filepath = out; sc.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
print('done')
