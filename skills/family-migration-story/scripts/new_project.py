# Copy the Remotion template into a new project folder and install it.
# usage: python -I new_project.py <dir>
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fms_env import need  # noqa: E402

if len(sys.argv) != 2:
    sys.exit("usage: python -I new_project.py <dir>")
dst = Path(sys.argv[1]).expanduser().resolve()
if (dst / "package.json").exists():
    sys.exit(f"{dst} already has a project")
npm = need("npm", "Install Node.js 20 or newer from https://nodejs.org (it includes npm).")
src = Path(__file__).resolve().parent.parent / "assets" / "template"
shutil.copytree(src, dst, dirs_exist_ok=True)
subprocess.run([npm, "ci", "--loglevel=error", "--no-audit", "--no-fund"], cwd=dst, check=True)
print(f"project ready: {dst}  (fill src/data/*.json, then: npm run geo && npm run check)")
