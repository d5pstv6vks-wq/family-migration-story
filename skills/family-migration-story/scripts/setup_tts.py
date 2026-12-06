# One-time set-up of the local speech tools in a durable venv (~/.cache/family-migration-story/venv):
#   kokoro          English text-to-speech, Apache-2.0, ~82M parameters; the model downloads from
#                   Hugging Face on first use (about 330 MB, plus PyTorch)
#   faster-whisper  local speech recognition, used to check every narrated line
#
# usage: python -I setup_tts.py        (needs uv: https://docs.astral.sh/uv/)
#
# Kokoro also needs espeak-ng for words that are not in its dictionary (names, places):
#   Windows: install the .msi from https://github.com/espeak-ng/espeak-ng/releases
#   macOS:   brew install espeak-ng      Linux: sudo apt install espeak-ng
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fms_env import CACHE, VENV, need, venv_python  # noqa: E402

py = venv_python()
check = "import kokoro, faster_whisper, soundfile; print('ok')"
if py.exists() and subprocess.run([str(py), "-c", check], capture_output=True).returncode == 0:
    print(f"already set up: {VENV}")
    sys.exit(0)

uv = need("uv", "Install it from https://docs.astral.sh/uv/ (Windows: winget install astral-sh.uv).")
CACHE.mkdir(parents=True, exist_ok=True)
# Kokoro supports Python 3.10 to 3.12.
subprocess.run([uv, "venv", "--python", "3.12", str(VENV)], check=True)
subprocess.run([uv, "pip", "install", "--python", str(py), "kokoro>=0.9.4", "soundfile", "faster-whisper", "numpy"], check=True)
subprocess.run([str(py), "-c", check], check=True)
print(f"venv ready: {VENV}   (the first synthesis downloads the voice model)")
if not (shutil.which("espeak-ng") or Path("C:/Program Files/eSpeak NG").exists()):
    print("NOTE: espeak-ng was not found. Install it so that Kokoro can say unusual names and places.")
