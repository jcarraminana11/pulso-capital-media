"""Añade el pre-gancho (PRE) a un reel sin regenerar el resto de la voz.

Uso: python3 prehook.py reel05
- Genera solo el audio del pre-gancho (con next_text para que enlace con naturalidad).
- Lo antepone a la voz existente y desplaza la línea de tiempo.
"""
import base64, json, os, shutil, subprocess, sys, urllib.request, importlib.util
from voz_timeline import VOICE_ID, MODEL, SETTINGS, SR, api_key

PAUSA_PRE = 0.4


def load(d):
    spec = importlib.util.spec_from_file_location("reel", f"{d}/reel.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())


def main(d):
    R = load(d); A = f"{d}/audio"
    if not os.path.exists(f"{A}/voz_base.wav"):
        shutil.copy(f"{A}/voz_completa.wav", f"{A}/voz_base.wav")
        shutil.copy(f"{d}/timeline.json", f"{d}/timeline_base.json")
    base = json.load(open(f"{d}/timeline_base.json"))
    full, spans = "", []
    for si, (sid, esc, chunks) in enumerate(R.PRE):
        for ci, (disp, spoken) in enumerate(chunks):
            if full: full += " "
            spans.append((si, ci, len(full), len(full) + len(spoken))); full += spoken
    nxt = " ".join(s for _, s in R.SEGMENTS[0][2])
    if not os.path.exists(f"{A}/pre.json"):
        body = {"text": full, "model_id": MODEL, "voice_settings": SETTINGS, "next_text": nxt}
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128",
            data=json.dumps(body).encode(), method="POST", headers={"xi-api-key": api_key(), "Content-Type": "application/json"})
        r = json.loads(urllib.request.urlopen(req, timeout=180).read())
        open(f"{A}/pre.mp3", "wb").write(base64.b64decode(r["audio_base64"]))
        json.dump(r["alignment"], open(f"{A}/pre.json", "w"), ensure_ascii=False)
        print("caracteres:", len(full))
    al = json.load(open(f"{A}/pre.json"))
    st, en = al["character_start_times_seconds"], al["character_end_times_seconds"]
    assert "".join(al["characters"]) == full
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/pre.mp3", "-ar", str(SR), "-ac", "1", f"{A}/pre.wav"], check=True)
    fin = en[-1] + 0.08
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/pre.wav", "-t", str(fin), f"{A}/pre_cut.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", str(PAUSA_PRE), f"{A}/pre_sil.wav"], check=True)
    lead = 0.2
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", str(lead), f"{A}/pre_ini.wav"], check=True)
    open(f"{A}/pre_lista.txt", "w").write("".join(f"file '{A}/{x}'\n" for x in ["pre_ini.wav", "pre_cut.wav", "pre_sil.wav", "voz_base.wav"]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{A}/pre_lista.txt",
                    "-c:a", "pcm_s16le", f"{A}/voz_completa.wav"], check=True)
    offset = lead + fin + PAUSA_PRE
    segs = []
    for si, (sid, esc, chunks) in enumerate(R.PRE):
        cks = [{"txt": chunks[s[1]][0], "t0": lead + st[s[2]], "t1": lead + en[s[3] - 1]} for s in spans if s[0] == si]
        for k in range(len(cks) - 1): cks[k]["t1"] = cks[k + 1]["t0"]
        cks[-1]["t1"] = offset + 0.15
        segs.append({"id": sid, "escena": esc, "t0": cks[0]["t0"], "t1": cks[-1]["t1"], "chunks": cks})
    for s in base["segs"]:
        s = json.loads(json.dumps(s))
        s["t0"] += offset; s["t1"] += offset
        for c in s["chunks"]: c["t0"] += offset; c["t1"] += offset
        segs.append(s)
    total = dur(f"{A}/voz_completa.wav")
    json.dump({"total": total, "offset": offset, "segs": segs}, open(f"{d}/timeline.json", "w"), ensure_ascii=False, indent=1)
    print(f"{os.path.basename(d)}: gancho {offset:.1f} s · total {total:.1f} s")


if __name__ == "__main__":
    main(os.path.abspath(sys.argv[1]))
