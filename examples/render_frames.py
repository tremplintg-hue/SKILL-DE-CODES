#!/usr/bin/env python3
import argparse
import math
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path


def png_chunk(kind, data):
    checksum = zlib.crc32(kind + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", checksum)


def write_png(path, width, height, pixels):
    stride = width * 3
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        raw.extend(pixels[y * stride:(y + 1) * stride])
    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    data = b"\x89PNG\r\n\x1a\n"
    data += png_chunk(b"IHDR", header)
    data += png_chunk(b"IDAT", zlib.compress(bytes(raw), 6))
    data += png_chunk(b"IEND", b"")
    path.write_bytes(data)


def fill_rect(pixels, width, height, x0, y0, x1, y1, color):
    x0 = max(0, int(x0))
    y0 = max(0, int(y0))
    x1 = min(width, int(x1))
    y1 = min(height, int(y1))
    if x0 >= x1 or y0 >= y1:
        return
    row = bytes(color) * (x1 - x0)
    for y in range(y0, y1):
        start = (y * width + x0) * 3
        pixels[start:start + len(row)] = row


def fill_circle(pixels, width, height, cx, cy, radius, color):
    y0 = max(0, int(cy - radius))
    y1 = min(height, int(cy + radius + 1))
    for y in range(y0, y1):
        dy = y - cy
        remaining = radius * radius - dy * dy
        if remaining < 0:
            continue
        span = int(math.sqrt(remaining))
        fill_rect(pixels, width, height, cx - span, y, cx + span + 1, y + 1, color)


def make_frame(width, height, index, total):
    background = (10, 16, 30)
    pixels = bytearray(bytes(background) * (width * height))
    progress = index / max(1, total - 1)
    wave = math.sin(progress * math.tau * 2)
    cx = int(width * (0.18 + 0.64 * progress))
    cy = int(height * (0.42 + 0.07 * wave))
    radius = max(2, int(min(width, height) * 0.16))
    fill_circle(pixels, width, height, cx, cy, radius, (70, 180, 255))
    size = max(2, int(min(width, height) * 0.12))
    sx = int(width * (0.82 - 0.64 * progress))
    sy = int(height * (0.68 + 0.04 * math.cos(progress * math.tau * 2)))
    fill_rect(pixels, width, height, sx, sy, sx + size, sy + size, (255, 180, 70))
    bar_y = int(height * 0.86)
    fill_rect(pixels, width, height, 0, bar_y, width, bar_y + max(1, height // 100), (40, 55, 80))
    fill_rect(pixels, width, height, 0, bar_y, int(width * progress), bar_y + max(1, height // 100), (70, 180, 255))
    return pixels


def encode_mp4(ffmpeg, frames_dir, output, fps):
    command = [
        ffmpeg,
        "-y",
        "-framerate",
        str(fps),
        "-i",
        str(frames_dir / "frame_%04d.png"),
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "20",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        str(output),
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        return False
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--width", type=int, default=540)
    parser.add_argument("--height", type=int, default=960)
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--duration", type=float, default=4.0)
    parser.add_argument("--no-encode", action="store_true")
    args = parser.parse_args()
    width = max(2, args.width - args.width % 2)
    height = max(2, args.height - args.height % 2)
    fps = max(1, args.fps)
    total = max(1, round(args.duration * fps))
    frames_dir = args.output_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    for index in range(total):
        pixels = make_frame(width, height, index, total)
        write_png(frames_dir / f"frame_{index:04d}.png", width, height, pixels)
    print(f"{total} frames PNG créées dans {frames_dir}")
    if args.no_encode:
        return
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("FFmpeg absent : la suite PNG est conservée.")
        return
    output = args.output_dir / "animation.mp4"
    if encode_mp4(ffmpeg, frames_dir, output, fps):
        print(f"MP4 créé : {output}")
    else:
        print("Encodage MP4 impossible : la suite PNG est conservée.")


if __name__ == "__main__":
    main()
