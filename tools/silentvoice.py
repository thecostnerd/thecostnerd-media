"""Silent placeholder narration for draft renders: one silent WAV per Kokoro line, timed at ~2.45 spoken words/s.
python3 silentvoice.py <lines.json> <out_dir>"""
import json, sys, os, wave
L = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
for l in L:
    n = int(48000 * max(1.2, len(l["text"].split()) / 2.45))
    with wave.open(f"{out}/line-{l['id']:02d}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(b"\x00\x00" * n)
print(len(L))
