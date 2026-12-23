"""Shared export settings for the original PowerPoint animations."""
from pathlib import Path
import os
import subprocess

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".local/video-review"
SOURCE = ROOT / ".local/source_material/UKTC_Dec_2026"
WIDTH, HEIGHT = 3840, 2160
# Preserve the source frame cadence for the GIFs and pressure-case movies.
SLOW_FPS = "5/3"
ENV = dict(os.environ, TMPDIR=str(ROOT / ".local/tmp"),
           TMP=str(ROOT / ".local/tmp"), TEMP=str(ROOT / ".local/tmp"))

def render_slide(page, number):
    """Render vector slide annotations at export size, without enlarging a preview."""
    stem = WORK / f"slide-{number}-4k"
    subprocess.run(["pdftocairo", "-png", "-singlefile", "-f", str(page),
                    "-l", str(page), "-scale-to-x", str(WIDTH),
                    "-scale-to-y", str(HEIGHT),
                    str(SOURCE / "review/selected-slides/Presentation_UKTC_Dec_2026.pdf"),
                    str(stem)], env=ENV, check=True)
    return stem.with_suffix(".png")

def publish(video, poster, name):
    """Replace complete exports atomically; keep the previous files privately."""
    target = ROOT / "videos" / (name + ".mp4")
    previous = WORK / (name + "-previous.mp4")
    if target.exists() and not previous.exists():
        import shutil
        shutil.copyfile(target, previous)
    video.replace(target)
    poster.replace(ROOT / "images/video" / (name + ".png"))
