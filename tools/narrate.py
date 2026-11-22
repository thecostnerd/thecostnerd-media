"""Narrated cut: beats timed to Kokoro lines, music ducked under voice, -14 LUFS, plus a small web copy (<3.6 MB) for browser uploads.
usage: python3 narrate.py cuts.json voice_dir outdir [slug]   (each cut: reel2 JSON + "voice": [line ids per beat])"""
import sys, os, json, subprocess, wave, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageDraw
import reel2 as R
from reel import music, write_wav, SR

def vlen(p):
    w = wave.open(p); return w.getnframes() / w.getframerate()

def render(cut, vdir, root, k, maxlen=39.5):
    out = os.path.join(root, cut["slug"]); os.makedirs(out, exist_ok=True)
    beats = cut["beats"]; ids = cut["voice"]
    paths = [os.path.join(vdir, f"line-{i}.wav") for i in ids]
    vl = [vlen(p) for p in paths]
    lead, gap, hold = 0.10, 0.20, 1.0
    raw = [lead + v + gap for v in vl]; raw[-1] = lead + vl[-1] + hold
    tempo = min(1.12, max(1.0, sum(raw) / maxlen))
    vl2 = [v / tempo for v in vl]
    lens = [lead + v + gap for v in vl2]; lens[-1] = lead + vl2[-1] + hold
    starts = np.cumsum([0] + lens[:-1]); total = float(sum(lens))
    W, H = 1080, 1920; vid = os.path.join(out, "v.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(R.FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for fi in range(int(round(total * R.FPS))):
        t = fi / R.FPS; bi = int(np.searchsorted(starts, t, side="right") - 1); lt = t - starts[bi]
        prev = beats[bi - 1].get("bg") if bi > 0 else None
        im = R.frame(beats[bi], W, H, lt + (0.9 if bi == 0 else 0), lens[bi], "reel", prev)
        d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 12], fill=(45, 43, 40)); d.rectangle([0, 0, int(W * t / total), 12], fill=(247, 196, 49))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    R.frame(dict(cut["cover"], is_cover=True), W, H, None, 3, "reel").save(os.path.join(out, "cover.jpg"), "JPEG", quality=90)
    mw = os.path.join(out, "m.wav"); write_wav(mw, music(total, list(starts), seed=k + 11, key=[0, 2, -2, 3, -3][k % 5]))
    inputs, filt = ["-i", mw], []
    for j, (pth, st) in enumerate(zip(paths, starts)):
        inputs += ["-i", pth]; ms = int((st + lead) * 1000)
        filt.append(f"[{j+1}:a]aresample={SR},atempo={tempo:.4f},adelay={ms}|{ms},apad[v{j}]")
    n = len(paths)
    filt.append("".join(f"[v{j}]" for j in range(n)) + f"amix=inputs={n}:normalize=0:duration=longest,atrim=0:{total:.3f},asplit=2[voice][sc]")
    filt.append(f"[0:a]aresample={SR},volume=0.55[mus];[mus][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[duck]")
    filt.append(f"[voice][duck]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    aud = os.path.join(out, "a.m4a")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt), "-map", "[a]", "-c:a", "aac", "-b:a", "160k", aud], check=True)
    final = os.path.join(out, "reel.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", aud, "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", final], check=True)
    # small web copy for browser uploads (<= 3.6 MB): 2-pass at a target bitrate
    vbr = int((3.1 * 8 * 1024 * 1024 / total - 128000) / 1000)
    web = os.path.join(out, "web.mp4"); pl = os.path.join(out, "pass")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", final, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{vbr}k", "-pass", "1", "-passlogfile", pl, "-an", "-f", "mp4", "/dev/null"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", final, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{vbr}k", "-pass", "2", "-passlogfile", pl, "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", web], check=True)
    for f in (vid, mw, aud): os.remove(f)
    for f in os.listdir(out):
        if f.startswith("pass"): os.remove(os.path.join(out, f))
    return total, tempo, os.path.getsize(web) / 1e6

if __name__ == "__main__":
    cuts = json.load(open(sys.argv[1])); vdir, root = sys.argv[2], sys.argv[3]; only = sys.argv[4] if len(sys.argv) > 4 else None
    for k, c in enumerate(cuts):
        if only and only not in c["slug"]: continue
        t, tp, mb = render(c, vdir, root, k); print(f"{c['slug']}  {t:.1f}s  tempo {tp:.3f}  web {mb:.2f} MB", flush=True)
