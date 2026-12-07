"""Voz FLUIDA del reel: pre-gancho + gancho + profesor + cierre en UNA sola toma, sin parones.

Uso: python3 voz.py reels/reelNN
- Una sola llamada a ElevenLabs (voz fija Dani) con todo el texto, para que la entonación enlace.
- No añade silencios en los cambios de escena.
- Acorta cualquier silencio de la toma a 0,12 s como máximo (detección por audio), así no hay parones.
- Escribe audio/voz_completa.wav y timeline.json (con "offset" = inicio del gancho del tema).
Sustituye a voz_timeline.py + prehook.py desde el 05/12/2026 (petición del usuario: diálogo fluido, sin parones).
"""
import base64, json, os, re, subprocess, sys, urllib.request, importlib.util

VOICE_ID = "CdAqYBLnsNjmTqYgD5Ha"   # Dani - voz fija del Profesor Pulso
MODEL = "eleven_multilingual_v2"
SETTINGS = {"stability": 0.38, "similarity_boost": 0.8, "style": 0.45,
            "use_speaker_boost": True, "speed": 1.08}
ENV = os.environ.get("PULSO_ENV", "/mnt/user-data/uploads/Pulso capital/.env.txt")
SR = 44100
MAX_SIL = 0.16      # silencio o respiración máxima que se deja entre frases
LEAD = 0.15         # silencio inicial
COLA = 1.4          # silencio final para que el cierre respire


def api_key():
    return open(ENV, encoding="utf-8-sig").read().strip().split("=", 1)[1].strip()


def load(d):
    spec = importlib.util.spec_from_file_location("reel", f"{d}/reel.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def silences(wav):
    out = subprocess.run(["ffmpeg", "-v", "info", "-i", wav, "-af", "silencedetect=noise=-30dB:d=0.15", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return list(zip(st, en))


def main(d):
    R = load(d); A = f"{d}/audio"; os.makedirs(A, exist_ok=True)
    segments = list(getattr(R, "PRE", [])) + list(R.SEGMENTS)
    n_pre = len(getattr(R, "PRE", []))
    full, spans = "", []
    for si, (sid, esc, chunks) in enumerate(segments):
        for ci, (disp, spoken) in enumerate(chunks):
            if full:
                full += " "
            spans.append((si, ci, len(full), len(full) + len(spoken)))
            full += spoken
    if not os.path.exists(f"{A}/toma.json"):
        body = {"text": full, "model_id": MODEL, "voice_settings": SETTINGS}
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128",
            data=json.dumps(body).encode(), method="POST",
            headers={"xi-api-key": api_key(), "Content-Type": "application/json"})
        r = json.loads(urllib.request.urlopen(req, timeout=240).read())
        open(f"{A}/toma.mp3", "wb").write(base64.b64decode(r["audio_base64"]))
        json.dump(r["alignment"], open(f"{A}/toma.json", "w"), ensure_ascii=False)
        print("caracteres:", len(full))
    al = json.load(open(f"{A}/toma.json"))
    st, en = al["character_start_times_seconds"], al["character_end_times_seconds"]
    assert "".join(al["characters"]) == full, "la alineación no coincide con el texto"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/toma.mp3", "-ar", str(SR), "-ac", "1", f"{A}/toma.wav"], check=True)

    # tramos de voz que se conservan (se recorta cada silencio interior a MAX_SIL)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{A}/toma.wav"]).strip())
    first, last = st[0], en[-1]
    cuts = []  # (ini, fin) de audio que se quita
    for s0, s1 in silences(f"{A}/toma.wav"):
        if s1 <= first or s0 >= last:
            continue
        a, b = max(s0, first), min(s1, last)
        if b - a > MAX_SIL:
            cuts.append((a + MAX_SIL / 2, b - MAX_SIL / 2))
    keep, prev = [], max(0.0, first - 0.03)
    for a, b in cuts:
        keep.append((prev, a)); prev = b
    keep.append((prev, min(dur, last + 0.15)))

    def remap(t):
        removed = max(0.0, first - 0.03)
        for a, b in cuts:
            if t >= b: removed += b - a
            elif t > a: removed += t - a
        return LEAD + t - removed

    filt = "".join(f"[0:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS[k{i}];" for i, (a, b) in enumerate(keep))
    filt += "".join(f"[k{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1,adelay={int(LEAD*1000)},apad=pad_dur={COLA}[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/toma.wav", "-filter_complex", filt, "-map", "[o]",
                    "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", f"{A}/voz_completa.wav"], check=True)
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{A}/voz_completa.wav"]).strip())

    segs = []
    for si, (sid, esc, chunks) in enumerate(segments):
        cks = [{"txt": chunks[s[1]][0], "t0": remap(st[s[2]]), "t1": remap(en[s[3] - 1])} for s in spans if s[0] == si]
        for k in range(len(cks) - 1):
            cks[k]["t1"] = cks[k + 1]["t0"]
        segs.append({"id": sid, "escena": esc, "t0": cks[0]["t0"], "t1": cks[-1]["t1"], "chunks": cks})
    for k in range(len(segs) - 1):
        segs[k]["chunks"][-1]["t1"] = segs[k + 1]["t0"]
        segs[k]["t1"] = segs[k + 1]["t0"]
    segs[-1]["chunks"][-1]["t1"] += 0.8
    tl = {"total": total, "segs": segs}
    if n_pre:
        tl["offset"] = (segs[n_pre - 1]["chunks"][-1]["t0"] * 0 + segs[n_pre]["t0"]) - 0.05
    json.dump(tl, open(f"{d}/timeline.json", "w"), ensure_ascii=False, indent=1)
    print(f"{os.path.basename(d)}: total {total:.1f} s · silencios recortados: {len(cuts)}"
          + (f" · gancho del tema en {tl['offset']:.1f} s" if n_pre else ""))


if __name__ == "__main__":
    main(os.path.abspath(sys.argv[1]))
