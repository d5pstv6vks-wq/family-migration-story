# Batch English TTS with Kokoro-82M (Apache-2.0, runs locally; the model downloads once from Hugging Face).
# usage: python -I tts_kokoro.py lines.json outdir voice [speed]
#   lines.json: [{"base": "intro-1", "text": "..."}, ...]
#   British voices (lang 'b'): bf_emma, bf_isabella, bf_alice, bf_lily, bm_george, bm_lewis, bm_daniel, bm_fable
#   American voices (lang 'a'): af_heart, af_bella, am_michael, ...  The first letter of the voice picks the accent.
import json
import os
import sys
import time

import numpy as np
import soundfile as sf
from kokoro import KPipeline

RATE = 24000
lines = json.load(open(sys.argv[1], encoding="utf-8"))
out, voice = sys.argv[2], sys.argv[3]
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 0.95
pipe = KPipeline(lang_code=voice[0])
for L in lines:
    t = time.time()
    parts = [np.asarray(a) for _, _, a in pipe(L["text"], voice=voice, speed=speed, split_pattern=r"\n+")]
    a = np.concatenate(parts) if parts else np.zeros(RATE // 2, dtype=np.float32)
    sf.write(os.path.join(out, L["base"] + ".wav"), a, RATE)
    print(f'{L["base"]}\t{len(a) / RATE:.2f}s\t({time.time() - t:.1f}s)', flush=True)
