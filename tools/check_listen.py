"""Check that the spoken long reads really say every word: a speech recogniser writes down what each file says, and
the result is lined up against the words of the long read (src/listen.py spoken()). Any run of words in the text that
the recording does not seem to contain is listed in _research/listen/check-SHARD.txt.

Runs on GitHub (.github/workflows/listen-check.yml): python3 tools/check_listen.py SHARD SHARDS [name ...], where a name
is like "druids-en"; with no names it checks every file in src/listen.json, this shard's share of them.
Uses faster-whisper ("small" model). Its Welsh is weaker than its English, so for Welsh a low score means "listen to
this part", not "this is missing".
"""
import difflib, json, os, re, subprocess, sys, unicodedata, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import features as F  # noqa: E402
import listen as L  # noqa: E402

OUT = os.path.join(ROOT, "_research", "listen")


def words(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", t)


def main():
    shard, shards = int(sys.argv[1]), int(sys.argv[2])
    names = sys.argv[3:] or [f"{k}-{lang}" for k in sorted(L.MANIFEST) for lang in ("en", "cy") if lang in L.MANIFEST[k]]
    names = names[shard::shards]
    global np
    import numpy as np
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    by_id = {x["id"]: x for x in F.STORIES}
    os.makedirs(OUT, exist_ok=True)
    report = []
    for name in names:
        xid, lang = name.rsplit("-", 1)
        m = L.MANIFEST[xid][lang]
        path = os.path.join("/tmp", m["file"])
        urllib.request.urlretrieve("https://github.com/Tywysog85/historyofwales/releases/download/listen/" + m["file"], path)
        # decoded by ffmpeg here (faster-whisper's own decoder breaks with newer PyAV releases)
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                             capture_output=True, check=True).stdout
        audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
        segs, _ = model.transcribe(audio, language=lang, beam_size=1, vad_filter=False)
        heard = words(" ".join(s.text for s in segs))
        text = words(" ".join(t for s in L.spoken(by_id[xid], lang) for _, t in s["parts"]))
        sm = difflib.SequenceMatcher(None, text, heard, autojunk=False)
        matched = sum(b.size for b in sm.get_matching_blocks())
        gaps = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag in ("delete", "replace") and i2 - i1 >= 6:
                gaps.append(" ".join(text[i1:i2]))
        report.append(f"== {name}: {len(text)} words in the text, {len(heard)} heard, {matched / len(text):.1%} matched")
        report += [f"   not heard as written: {g}" for g in gaps[:40]]
        print(report[-1 - len(gaps[:40])], flush=True)
    with open(os.path.join(OUT, f"check-{shard}.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main()
