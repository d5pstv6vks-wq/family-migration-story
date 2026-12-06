# Technical checks on a rendered video: duration, loudness, long silences, and text jitter.
# usage: python -I qa_video.py out/<name>.mp4 [t1 t2 ...]   (t = seconds to sample for the jitter check; default 20 60)
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fms_env import need  # noqa: E402

if len(sys.argv) < 2:
    sys.exit("usage: python -I qa_video.py out/<name>.mp4 [t1 t2 ...]")
f = sys.argv[1]
ts = sys.argv[2:] or ["20", "60"]
ff = need("ffmpeg", "Install ffmpeg (Windows: winget install Gyan.FFmpeg).")
fp = need("ffprobe", "ffprobe comes with ffmpeg.")


def err(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace").stderr


print(f"== {Path(f).name}")
print(subprocess.run([fp, "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate",
                      "-of", "compact=p=0", f], capture_output=True, text=True).stdout.strip())

print("== loudness (target: integrated -16 LUFS, true peak below -1 dBTP)")
lines = [ln for ln in err([ff, "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"]).splitlines()
         if re.match(r"^\s+(I:|Peak:)", ln)]
print("\n".join(lines[-2:]))

print("== silences over 3.5 s (expected only at chapter cards and the end)")
for s in re.findall(r"silence_start: ([0-9.]+)", err([ff, "-nostats", "-i", f, "-af", "silencedetect=n=-45dB:d=3.5", "-f", "null", "-"])):
    print(f"  at {s}")

print("== jitter: subtitle band of consecutive frames (inf or > 45 dB = steady text)")
with tempfile.TemporaryDirectory() as tmp:
    for t in ts:
        subprocess.run([ff, "-v", "error", "-y", "-ss", t, "-i", f, "-frames:v", "2", "-vf",
                        "crop=iw*0.78:ih*0.14:iw*0.11:ih*0.79", str(Path(tmp) / "f%d.png")], check=True)
        out = err([ff, "-hide_banner", "-i", str(Path(tmp) / "f1.png"), "-i", str(Path(tmp) / "f2.png"), "-lavfi", "psnr", "-f", "null", "-"])
        m = re.search(r"average:[a-z0-9.]+", out)
        print(f"  t={t}s  {m.group(0) if m else '?'}")
