#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

import bpy


def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("blender_output"))
    parser.add_argument("--animation", action="store_true")
    parser.add_argument("--cpu", action="store_true")
    return parser.parse_args(argv)


def reset_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def make_material(name, color):
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1.0)
    material.use_nodes = True
    bsdf = material.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    return material


def point_at(obj, target):
    direction = target - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def configure_render(scene, args, output):
    scene.render.resolution_x = 540
    scene.render.resolution_y = 960
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.fps = 24
    if args.cpu:
        scene.render.engine = "CYCLES"
        scene.cycles.device = "CPU"
        scene.cycles.samples = 16
    else:
        try:
            scene.render.engine = "BLENDER_EEVEE_NEXT"
        except (TypeError, ValueError):
            scene.render.engine = "BLENDER_EEVEE"
    scene.render.filepath = str(output / "frame_")


def main():
    args = parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    reset_scene()
    scene = bpy.context.scene
    bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, -1))
    plane = bpy.context.object
    plane.data.materials.append(make_material("Floor", (0.04, 0.07, 0.12)))
    bpy.ops.mesh.primitive_cube_add(size=1.5, location=(0, 0, 0))
    cube = bpy.context.object
    cube.data.materials.append(make_material("Blue", (0.2, 0.55, 1.0)))
    bpy.ops.mesh.primitive_cube_add(size=0.55, location=(1.8, 0, -0.4))
    accent = bpy.context.object
    accent.data.materials.append(make_material("Orange", (1.0, 0.45, 0.1)))
    camera_data = bpy.data.cameras.new("Camera")
    camera = bpy.data.objects.new("Camera", camera_data)
    bpy.context.collection.objects.link(camera)
    camera.location = (4, -6, 4)
    point_at(camera, cube.location)
    scene.camera = camera
    light_data = bpy.data.lights.new("Key", type="AREA")
    light_data.energy = 800
    light = bpy.data.objects.new("Key", light_data)
    bpy.context.collection.objects.link(light)
    light.location = (3, -4, 6)
    point_at(light, cube.location)
    configure_render(scene, args, output)
    if args.animation:
        scene.frame_start = 1
        scene.frame_end = 48
        cube.rotation_euler = (0, 0, 0)
        cube.keyframe_insert(data_path="rotation_euler", frame=1)
        cube.rotation_euler = (0.4, 0.8, 1.2)
        cube.keyframe_insert(data_path="rotation_euler", frame=48)
        accent.location = (1.8, 0, -0.4)
        accent.keyframe_insert(data_path="location", frame=1)
        accent.location = (-1.8, 0, -0.4)
        accent.keyframe_insert(data_path="location", frame=48)
        bpy.ops.wm.save_as_mainfile(filepath=str(output / "scene.blend"))
        bpy.ops.render.render(animation=True)
    else:
        cube.rotation_euler = (0.4, 0.6, 0.2)
        scene.render.filepath = str(output / "scene.png")
        bpy.ops.wm.save_as_mainfile(filepath=str(output / "scene.blend"))
        bpy.ops.render.render(write_still=True)
    print(f"Sortie Blender : {output}")


if __name__ == "__main__":
    main()
