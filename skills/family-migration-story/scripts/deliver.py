# Encode the delivery copies from the Remotion master with broadcast loudness (-16 LUFS, -1.5 dBTP):
#   <name>.mp4       1080p, for desktop / YouTube
#   <name>-720p.mp4  small enough for messaging apps (aim under ~30 MB for a 10-minute film)
# loudnorm resamples internally (to 192 kHz); -ar 48000 brings the audio back to a rate that every
# player and upload site accepts.
#
# usage: python -I deliver.py out/master.mp4 out/<name>
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fms_env import need  # noqa: E402

if len(sys.argv) != 3:
    sys.exit("usage: python -I deliver.py out/master.mp4 out/<name>")
src, base = sys.argv[1], sys.argv[2]
ff = need("ffmpeg", "Install ffmpeg (Windows: winget install Gyan.FFmpeg).")
loud = "loudnorm=I=-16:TP=-1.5:LRA=11"
common = ["-c:v", "libx264", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-af", loud, "-ar", "48000", "-c:a", "aac"]
subprocess.run([ff, "-y", "-v", "error", "-nostats", "-i", src, *common, "-crf", "20", "-b:a", "160k", f"{base}.mp4"], check=True)
subprocess.run([ff, "-y", "-v", "error", "-nostats", "-i", src, "-vf", "scale=1280:720:flags=lanczos", *common,
                "-crf", "27", "-b:a", "96k", f"{base}-720p.mp4"], check=True)
for f in (f"{base}.mp4", f"{base}-720p.mp4"):
    print(f"{f}  {Path(f).stat().st_size / 1e6:.1f} MB")
