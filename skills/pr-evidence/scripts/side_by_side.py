#!/usr/bin/env python3
"""Merge a before and an after recording into one side-by-side video, synced on the trigger.

Usage:
  side_by_side.py BEFORE@TRIGGER AFTER@TRIGGER -o compare.mp4 [--lead 1] [--crop W:H:X:Y] [--no-timer]
  side_by_side.py --changes RECORDING

TRIGGER is the second in that recording where the action happens (the click, tap or keypress).
Each side is cut to start --lead seconds before its trigger, so both triggers land on the same
frame. The shorter side holds its last frame until the longer one ends. Each side gets a header
with its label and, unless --no-timer, the seconds since the trigger. --crop cuts the same
region, in source pixels, out of both recordings first.

--changes lists the seconds where a recording's picture changes, to help find the trigger.
Needs ffmpeg built with drawtext (libfreetype) and ffprobe.
"""

import argparse
import pathlib
import re
import shutil
import subprocess
import sys

HEADER = 72  # pixels of label band above each side, at the output height
GAP = 8  # pixels of grey between the two sides
FONTS = [
    "/System/Library/Fonts/Helvetica.ttc",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/dejavu/DejaVuSans.ttf",
]


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
        check=True, capture_output=True, text=True,
    ).stdout
    return float(out.strip())


def changes(path):
    err = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", path, "-vf", "select='gt(scene,0.002)',showinfo",
         "-an", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    for t in re.findall(r"pts_time:([0-9.]+)", err):
        print(t)


def side(arg):
    path, sep, trigger = arg.rpartition("@")
    if not sep:
        raise argparse.ArgumentTypeError(f"{arg}: expected FILE@SECONDS")
    return path, float(trigger)


def escape(text):
    return text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def font():
    found = next((f for f in FONTS if pathlib.Path(f).exists()), None)
    return f"fontfile='{escape(found)}':" if found else ""


def chain(i, start, length, lead, height, label, timer, crop):
    pad_h = HEADER * height // 720
    text = font() + f"fontsize={pad_h * 4 // 9}:y=({pad_h}-th)/2"
    f = [
        f"trim=start={start:.3f}",
        "setpts=PTS-STARTPTS",
        "fps=30",
        *([f"crop={crop}"] if crop else []),
        f"scale=-2:{height}",
        f"tpad=stop_mode=clone:stop_duration={length:.3f}",
        f"trim=duration={length:.3f}",
        f"pad=iw:ih+{pad_h}:0:{pad_h}:white",
        f"drawtext=text='{escape(label)}':x={pad_h // 3}:{text}:fontcolor=black",
    ]
    if timer:
        since = f"max(0\\,t-{lead:.3f})"
        f.append(
            "drawtext=text='+%{eif\\:trunc(" + since + ")\\:d}.%{eif\\:mod(trunc(" + since
            + "*10)\\,10)\\:d}s':"
            f"x=w-tw-{pad_h // 3}:{text}:fontcolor=0x555555"
        )
    if i:
        f.append(f"pad=iw+{GAP}:ih:{GAP}:0:0xdddddd")
    return f"[{i}:v]" + ",".join(f) + f"[v{i}]"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("before", nargs="?", type=side, help="BEFORE@TRIGGER_SECONDS")
    p.add_argument("after", nargs="?", type=side, help="AFTER@TRIGGER_SECONDS")
    p.add_argument("-o", "--out", default="compare.mp4")
    p.add_argument("--lead", type=float, default=1.0, help="seconds kept before the trigger")
    p.add_argument("--height", type=int, default=720, help="height of each side, before the header")
    p.add_argument("--crop", metavar="W:H:X:Y", help="region of both recordings to keep, in source pixels")
    p.add_argument("--labels", nargs=2, default=["Before", "After"], metavar=("LEFT", "RIGHT"))
    p.add_argument("--no-timer", action="store_true", help="leave out the time since the trigger")
    p.add_argument("--changes", metavar="RECORDING", help="list the seconds where the picture changes")
    a = p.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"{tool} not found")
    if a.changes:
        changes(a.changes)
        return
    if not (a.before and a.after):
        p.error("give BEFORE@TRIGGER and AFTER@TRIGGER")

    sides = [a.before, a.after]
    lead = min([a.lead] + [t for _, t in sides])
    length = lead + max(duration(path) - t for path, t in sides)
    height = a.height - a.height % 2

    graph = ";".join(
        chain(i, t - lead, length, lead, height, label, not a.no_timer, a.crop)
        for i, ((_, t), label) in enumerate(zip(sides, a.labels))
    )
    graph += ";[v0][v1]hstack=inputs=2:shortest=1[out]"
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    for path, _ in sides:
        cmd += ["-i", path]
    cmd += ["-filter_complex", graph, "-map", "[out]", "-an", "-c:v", "libx264", "-crf", "23",
            "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)
    print(f"{a.out}: {length:.1f}s, triggers at {lead:.1f}s")


if __name__ == "__main__":
    main()
