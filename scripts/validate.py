#!/usr/bin/env python3
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check_python():
    paths = [
        ROOT / "scripts/validate.py",
        ROOT / "examples/render_frames.py",
        ROOT / "examples/blender_scene.py",
    ]
    for path in paths:
        compile(path.read_text(encoding="utf-8"), str(path), "exec")


def check_javascript():
    with tempfile.TemporaryDirectory() as directory:
        temporary = Path(directory)
        for name in ["canvas_fallback.html", "threejs_offline.html"]:
            html = (ROOT / "examples" / name).read_text(encoding="utf-8")
            scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
            if len(scripts) != 1:
                raise RuntimeError(f"{name}: expected one inline script")
            target = temporary / f"{name}.js"
            target.write_text(scripts[0], encoding="utf-8")
            subprocess.run(["node", "--check", str(target)], check=True)
        subprocess.run(["node", "--check", str(ROOT / "vendor/three.min.js")], check=True)


def check_svg():
    ET.parse(ROOT / "examples/fallback.svg")


def check_offline_assets():
    html = (ROOT / "examples/threejs_offline.html").read_text(encoding="utf-8")
    if "../vendor/three.min.js" not in html:
        raise RuntimeError("Three.js local reference missing")
    if "http://" in html or "https://" in html:
        raise RuntimeError("External URL found in offline HTML")
    if (ROOT / "vendor/three.min.js").stat().st_size < 600000:
        raise RuntimeError("Three.js vendor file is incomplete")
    if "MIT" not in (ROOT / "vendor/three.LICENSE").read_text(encoding="utf-8"):
        raise RuntimeError("Three.js license missing")


def check_png():
    with tempfile.TemporaryDirectory() as directory:
        output = Path(directory)
        subprocess.run(
            [
                sys.executable,
                str(ROOT / "examples/render_frames.py"),
                "--output-dir",
                str(output),
                "--width",
                "90",
                "--height",
                "160",
                "--fps",
                "5",
                "--duration",
                "1",
                "--no-encode",
            ],
            cwd=ROOT,
            check=True,
        )
        frames = sorted((output / "frames").glob("frame_*.png"))
        if len(frames) != 5:
            raise RuntimeError(f"Expected 5 PNG frames, found {len(frames)}")
        for frame in frames:
            data = frame.read_bytes()
            if not data.startswith(b"\x89PNG\r\n\x1a\n") or len(data) <= 100:
                raise RuntimeError(f"Invalid PNG frame: {frame}")


def main():
    check_python()
    check_javascript()
    check_svg()
    check_offline_assets()
    check_png()
    print("Validation réussie : Python, JavaScript, SVG, assets hors ligne et PNG.")


if __name__ == "__main__":
    main()
