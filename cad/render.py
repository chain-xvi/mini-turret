"""blender -b -t 6 -P cad/render.py"""
import bpy as b, math
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=24
s.cycles.use_denoising=False
s.render.resolution_x=1440
s.render.resolution_y=1280
s.render.film_transparent=True
s.world=b.data.worlds.new("Sky")
s.world.color=(.65,.68,.73)
wood='be8551'
card='e9ae69'
ink='152128'
blue='1554b8'
silver='c1ced3'
red='ff4728'
cream='fff1cc'
def part(p,d,c,r=(0,0,0),tube=False):
    if tube: b.ops.mesh.primitive_cylinder_add(vertices=64,location=p)
    else: b.ops.mesh.primitive_cube_add(location=p)
    o=b.context.object
    o.dimensions=d
    b.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.rotation_euler=r
    bevel=o.modifiers.new('Edges','BEVEL')
    bevel.width=min(.055,min(d)*.15)
    bevel.segments=3
    m=b.data.materials.get(c) or b.data.materials.new(c)
    m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(c)]+[1]
    m.metallic=.67 if c==silver else 0
    o.data.materials.append(m)
def wire(points,c):
    curve=b.data.curves.new('Harness','CURVE')
    curve.dimensions='3D'
    curve.bevel_depth=.046
    path=curve.splines.new('BEZIER')
    path.bezier_points.add(len(points)-1)
    for pt,p in zip(path.bezier_points,points):
        pt.co=p
        pt.handle_left_type=pt.handle_right_type='AUTO'
    o=b.data.objects.new('Wire',curve)
    b.context.collection.objects.link(o)
    curve.materials.append(b.data.materials[c])
for i in range(3): part((0,0,.16+i*.32),(11,7,.31),[wood,card,wood][i])
for x in [-4.6,4.6]:
    for y in [-2.9,2.9]:
        part((x,y,.98),(.44,.44,.1),silver,tube=True)
        part((x,y,1.04),(.28,.06,.02),ink)
part((0,0,2.15),(2.5,1.35,2.4),blue)
for x in [-.84,.84]:part((x,0,2.14),(.21,1.45,2.45),ink)
part((0,0,3.54),(1.2,1.2,.46),cream,tube=True)
part((0,0,3.9),(6,2.4,.32),card)
for x in [-2.8,2.8]:
    part((x,0,5.48),(.34,2.4,3.4),wood)
    part((x,0,4.54),(.4,2.48,.5),cream)
part((3.7,0,6.17),(1.5,1.38,2.36),blue)
part((3.7,0,5.7),(1.59,1.46,.18),ink)
part((0,0,6.7),(6.7,.6,.62),cream)
part((0,-.55,7),(10.7,2.4,.32),card)
part((0,-.55,7.23),(10.7,2.4,.13),wood)
part((0,-1.35,8.35),(.22,.6,2.1),red)
for side in [-1,1]:
    a=side*.20944
    def head(x,y,z,d,c,t=False):
        part((side*2.88+x*math.cos(a)-y*math.sin(a),-.65+x*math.sin(a)+y*math.cos(a),z),d,c,(math.pi/2 if t else 0,0,a),t)
    head(0,0,8.48,(4.56,.16,2.36),'156477')
    for x in [-1.23,1.23]:
        for y,w,h,c in [(-.7,1.68,1.28,silver),(-1.35,1.41,.03,ink),(-1.38,.85,.04,'384047')]:
            head(x,y,8.52,(w,w,h),c,True)
        for k in range(-5,6):
            head(x+.118*k,-1.41,8.52,(.022,.025,2*math.sqrt(.46-(k*.118)**2)),silver)
        for z in [7.56,9.42]:head(x*1.65,-.11,z,(.15,.15,.06),silver,True)
    head(0,-.12,8.38,(.37,.14,.8),ink)
    head(0,.35,7.4,(.25,1.35,1.2),cream)
part((-3.1,-.95,1.1),(2.2,3.1,.2),ink)
part((-3.1,-.55,1.32),(1.38,1.5,.3),silver)
part((-3.1,-2.36,1.3),(1,.65,.36),silver)
part((-3.1,-2.7,1.3),(.77,.06,.18),ink)
for i in range(10):
    for x in [-4,-2.2]:part((x,.36-.28*i,1.27),(.16,.16,.22),cream)
for i,c in enumerate([red,ink,cream]):
    wire([(4,.55,6+i*.15),(5.2,1,4+i*.18),(4,1,1.2+i*.15),(2,-2,1.2+i*.15),(-2.2,-1+i*.28,1.37)],c)
    wire([(-3,0,8),(-4.3,1,6),(-3.9+i*.21,1.5,3),(-4,.36-.28*i,1.36)],c)
def look(o):o.rotation_euler=(Vector((0,0,4.85))-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add(location=(11,-26,14))
s.camera=b.context.object
look(s.camera)
s.camera.data.type='ORTHO'
s.camera.data.ortho_scale=16.5
for p in [(-6,-9,16),(7,5,14)]:
    b.ops.object.light_add(type='AREA',location=p)
    o=b.context.object
    o.data.energy=1700
    o.data.size=8
    look(o)
s.render.filepath=str(Path(__file__).with_name('turret.png'))
b.ops.render.render(write_still=True)
