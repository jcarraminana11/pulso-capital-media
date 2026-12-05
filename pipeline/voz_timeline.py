"""Voz en UNA sola toma por reel (diálogo fluido) + línea de tiempo.

Uso: python3 voz_timeline.py reel05
- Genera toda la locución en una sola llamada a ElevenLabs con marcas de tiempo.
- Solo añade silencio extra en los cambios de escena (gancho -> profesor, profesor -> cierre).
- La clave se lee de PULSO_ENV (por defecto la copia del .env.txt del ordenador). Nunca se muestra.
"""
import base64, json, os, subprocess, sys, urllib.request, importlib.util

VOICE_ID = "CdAqYBLnsNjmTqYgD5Ha"   # Dani - voz fija del Profesor Pulso
MODEL = "eleven_multilingual_v2"
SETTINGS = {"stability": 0.32, "similarity_boost": 0.8, "style": 0.5,
            "use_speaker_boost": True, "speed": 1.05}
ENV = os.environ.get("PULSO_ENV", "/mnt/user-data/uploads/Pulso capital/.env.txt")
SR = 44100
PAUSA_ESCENA = {"profe": 0.45, "cierre": 0.35}   # silencio extra al entrar en cada escena
COLA = 1.4


def api_key():
    return open(ENV, encoding="utf-8-sig").read().strip().split("=", 1)[1].strip()


def load(reel_dir):
    spec = importlib.util.spec_from_file_location("reel", f"{reel_dir}/reel.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def main(reel_dir):
    R = load(reel_dir)
    A = f"{reel_dir}/audio"; os.makedirs(A, exist_ok=True)
    full, spans = "", []
    for si, (sid, esc, chunks) in enumerate(R.SEGMENTS):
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
        d = json.loads(urllib.request.urlopen(req, timeout=180).read())
        open(f"{A}/toma.mp3", "wb").write(base64.b64decode(d["audio_base64"]))
        json.dump(d["alignment"], open(f"{A}/toma.json", "w"), ensure_ascii=False)
        print("caracteres:", len(full))
    al = json.load(open(f"{A}/toma.json"))
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    assert "".join(chars) == full, "la alineación no coincide con el texto"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/toma.mp3", "-ar", str(SR), "-ac", "1", f"{A}/toma.wav"], check=True)

    def t_ini(i): return st[i]
    def t_fin(j): return en[j - 1]

    cortes = []
    for si in range(1, len(R.SEGMENTS)):
        if R.SEGMENTS[si][1] != R.SEGMENTS[si - 1][1]:
            a = [s for s in spans if s[0] == si - 1][-1]; b = [s for s in spans if s[0] == si][0]
            cortes.append(((t_fin(a[3]) + t_ini(b[2])) / 2, PAUSA_ESCENA.get(R.SEGMENTS[si][1], 0.4)))
    def shift(t):
        return t + 0.2 + sum(p for c, p in cortes if t >= c)

    partes, prev = [], 0.0
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", "0.2", f"{A}/ini.wav"], check=True)
    partes.append(f"{A}/ini.wav")
    for k, (c, p) in enumerate(cortes + [(None, COLA)]):
        trozo = f"{A}/trozo{k}.wav"
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", f"{A}/toma.wav", "-ss", str(prev)]
        if c is not None:
            cmd += ["-to", str(c)]
        subprocess.run(cmd + [trozo], check=True)
        sil = f"{A}/sil{k}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", str(p), sil], check=True)
        partes += [trozo, sil]
        prev = c if c is not None else prev
    open(f"{A}/lista.txt", "w").write("".join(f"file '{x}'\n" for x in partes))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{A}/lista.txt",
                    "-c:a", "pcm_s16le", f"{A}/voz_completa.wav"], check=True)
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                           "-of", "csv=p=0", f"{A}/voz_completa.wav"]).strip())
    segs = []
    for si, (sid, esc, chunks) in enumerate(R.SEGMENTS):
        cks = []
        for s in [s for s in spans if s[0] == si]:
            cks.append({"txt": chunks[s[1]][0], "t0": shift(t_ini(s[2])), "t1": shift(t_fin(s[3]))})
        for k in range(len(cks) - 1):
            cks[k]["t1"] = cks[k + 1]["t0"]
        segs.append({"id": sid, "escena": esc, "t0": cks[0]["t0"], "t1": cks[-1]["t1"], "chunks": cks})
    for k in range(len(segs) - 1):
        segs[k]["chunks"][-1]["t1"] = min(segs[k + 1]["t0"], segs[k]["t1"] + 0.5)
    segs[-1]["chunks"][-1]["t1"] += 0.6
    json.dump({"total": total, "segs": segs}, open(f"{reel_dir}/timeline.json", "w"), ensure_ascii=False, indent=1)
    print(f"{os.path.basename(reel_dir)}: {total:.1f} s")


if __name__ == "__main__":
    main(os.path.abspath(sys.argv[1]))
