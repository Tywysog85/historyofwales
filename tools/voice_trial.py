"""Voice trial (Ifan, 28 Nov 2026): the same short passage, full of Welsh names, read by each paid service's FREE
allowance, so the voices can be compared by ear. Never spends money: each service is skipped unless its key is set,
and ElevenLabs is skipped when the account has fewer free characters left than the trial needs.

    python tools/voice_trial.py <out folder>

Keys (Windows user environment on the PC, read by the PC job "voicetrial"):
    ELEVENLABS_API_KEY          ElevenLabs (free plan: 10,000 characters a month)
    AZURE_F0_KEY [+ AZURE_F0_REGION, default uksouth]   a FREE (F0) Azure Speech resource, never the paid one
    GOOGLE_TTS_KEY              Google Cloud Text-to-Speech API key (free 1 million WaveNet characters a month)
    POLLY_ACCESS_KEY_ID / POLLY_SECRET_ACCESS_KEY [+ POLLY_REGION, default eu-west-2]   Amazon Polly (free tier, 12 months)
The passage: tools/voice_trial_en.txt and tools/voice_trial_cy.txt (about 1,000 characters together).
"""
import base64, json, os, subprocess, sys, urllib.error, urllib.request
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN = open(os.path.join(ROOT, "tools", "voice_trial_en.txt"), encoding="utf-8").read().strip()
CY = open(os.path.join(ROOT, "tools", "voice_trial_cy.txt"), encoding="utf-8").read().strip()
# Ifan, 28 Nov: Welsh names must be said right in English. Besides the plain passage, each service also reads a
# version with the names spelt out the way an English reader would say them ("respelt"), and Azure and Polly a
# version with each name marked as Cymraeg (<lang xml:lang="cy-GB">), the way the site's Ada recordings did it.
NAMES = {"Owain Glyndŵr": "Oh-wine Glin-doer", "Machynlleth": "Mah-hun-thleth", "Dolgellau": "Dol-geth-lie",
         "Pwllheli": "Pooth-hell-ee", "Harlech": "Har-lekh", "Llywelyn ap Gruffudd": "Thluh-well-in ap Griff-ith",
         "Aberffraw": "Abber-frow", "Garth Celyn": "Garth Kel-in", "Cwmhir": "Koom-heer",
         "Llanfairpwllgwyngyll": "Thlan-vire-pooth-gwin-gith", "Ynys Môn": "Un-iss Morn", "Tywi": "Tuh-wee",
         "Ystrad-ffin": "Uss-trad-feen", "Dinas Emrys": "Dee-nas Em-riss", "Beddgelert": "Beth-gel-ert",
         "Gwenllian ferch Gruffudd": "Gwen-thlee-an vairkh Griff-ith", "Dafydd ap Gwilym": "Dav-ith ap Gwil-im",
         "Hywel Dda": "Huh-well Thah", "Caernarfon": "Kyre-nar-von", "Llanymddyfri": "Thlan-um-thuv-ree",
         "Ceredigion": "Keh-reh-dig-yon"}


def respelt(t):
    for k, v in NAMES.items():
        t = t.replace(k, v)
    return t


def cy_marked(t):
    t = escape(t)
    for k in NAMES:
        t = t.replace(escape(k), f'<lang xml:lang="cy-GB">{escape(k)}</lang>')
    return t


OUT = sys.argv[1] if len(sys.argv) > 1 else "_research/voice-trial"
os.makedirs(OUT, exist_ok=True)
REPORT = []


def say(msg):
    print(msg, flush=True)
    REPORT.append(msg)


def call(url, data=None, headers=None, method=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method or ("POST" if data else "GET"))
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()


def have(name):  # made on an earlier run (kept on the branch): never paid for twice
    return os.path.exists(os.path.join(OUT, name))


def save(name, audio):
    with open(os.path.join(OUT, name), "wb") as f:
        f.write(audio)
    say(f"  made {name} ({len(audio) // 1024} KB)")


def elevenlabs():
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        return say("ElevenLabs: skipped (no ELEVENLABS_API_KEY)")
    h = {"xi-api-key": key}
    try:
        sub = json.loads(call("https://api.elevenlabs.io/v1/user/subscription", headers=h))
    except urllib.error.HTTPError as ex:
        return say(f"ElevenLabs: could not read the account ({ex.code})")
    left = sub.get("character_limit", 0) - sub.get("character_count", 0)
    # two voices, English and Cymraeg each, on two models
    jobs = [(m, v, n, lang, text) for m in ("eleven_multilingual_v2", "eleven_v3")
            for v, n in (("JBFqnCBsd6RMkjVDRZzb", "george"), ("Xb7hH8MSUJpSbSDYk0k2", "alice"))
            for lang, text in (("english", EN), ("cymraeg", CY))]
    jobs += [(m, "JBFqnCBsd6RMkjVDRZzb", "george", "english-respelt", respelt(EN)) for m in ("eleven_multilingual_v2", "eleven_v3")]
    name = lambda m, n, lang: f"elevenlabs-{lang}-{n}-{m.replace('eleven_', '').replace('_', '-')}.mp3"
    jobs = [j for j in jobs if not have(name(j[0], j[2], j[3]))]
    need = sum(len(t) for *_, t in jobs)
    say(f"ElevenLabs: plan '{sub.get('tier')}', {left:,} characters left this month; the trial needs {need:,}")
    if left < need:
        return say("ElevenLabs: SKIPPED, not enough free characters left (nothing spent)")
    for model, vid, vname, lang, text in jobs:
        body = {"text": text, "model_id": model}
        if model == "eleven_v3" and lang.startswith("cymraeg"):
            body["language_code"] = "cy"
        try:
            audio = call(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                         json.dumps(body).encode(), {**h, "Content-Type": "application/json"})
            save(name(model, vname, lang), audio)
        except urllib.error.HTTPError as ex:
            say(f"  {model} {vname} {lang}: refused ({ex.code}) {ex.read()[:200]!r}")


def azure_f0():
    key = os.environ.get("AZURE_F0_KEY")
    if not key:
        return say("Azure free (F0): skipped (no AZURE_F0_KEY)")
    region = os.environ.get("AZURE_F0_REGION", "uksouth")
    say("Azure free (F0) resource:")
    for name, lang, voice, text in (("english-ada", "en-GB", "en-GB-AdaMultilingualNeural", EN),
                                    ("english-sonia", "en-GB", "en-GB-SoniaNeural", EN),
                                    ("cymraeg-nia", "cy-GB", "cy-GB-NiaNeural", CY),
                                    ("cymraeg-aled", "cy-GB", "cy-GB-AledNeural", CY),
                                    ("english-ada-names-marked-cymraeg", "en-GB", "en-GB-AdaMultilingualNeural", None),
                                    ("english-sonia-respelt", "en-GB", "en-GB-SoniaNeural", respelt(EN))):
        if have(f"azure-free-{name}.mp3"):
            continue
        body = cy_marked(EN) if text is None else escape(text)
        ssml = (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{lang}">'
                f'<voice name="{voice}">{body}</voice></speak>')
        try:
            audio = call(f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1", ssml.encode(),
                         {"Ocp-Apim-Subscription-Key": key, "Content-Type": "application/ssml+xml",
                          "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3", "User-Agent": "historyofwales-trial"})
            save(f"azure-free-{name}.mp3", audio)
        except urllib.error.HTTPError as ex:
            say(f"  {name}: refused ({ex.code})")


def google():
    key = os.environ.get("GOOGLE_TTS_KEY") or os.environ.get("GOOGLE_TTS_API_KEY")
    if not key:
        return say("Google: skipped (no GOOGLE_TTS_KEY)")
    say("Google Cloud Text-to-Speech (free allowance; it has no Welsh voice, so English only):")
    for name, text, tag in (("en-GB-Neural2-B", EN, ""), ("en-GB-Wavenet-F", EN, ""), ("en-GB-Chirp3-HD-Charon", EN, ""),
                            ("en-GB-Neural2-B", respelt(EN), "-respelt")):
        if have(f"google-english-{name.lower()}{tag}.mp3"):
            continue
        body = {"input": {"text": text}, "voice": {"languageCode": "en-GB", "name": name}, "audioConfig": {"audioEncoding": "MP3"}}
        try:
            r = json.loads(call(f"https://texttospeech.googleapis.com/v1/text:synthesize?key={key}",
                                json.dumps(body).encode(), {"Content-Type": "application/json"}))
            save(f"google-english-{name.lower()}{tag}.mp3", base64.b64decode(r["audioContent"]))
        except urllib.error.HTTPError as ex:
            say(f"  {name}: refused ({ex.code}) {ex.read()[:200]!r}")


def polly():
    kid, sec = os.environ.get("POLLY_ACCESS_KEY_ID"), os.environ.get("POLLY_SECRET_ACCESS_KEY")
    if not (kid and sec):  # its own names, so no other AWS keys on a machine are ever used
        return say("Amazon Polly: skipped (no AWS keys)")
    try:
        import boto3
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "boto3"], check=False)
        import boto3
    p = boto3.client("polly", region_name=os.environ.get("POLLY_REGION", "eu-west-2"), aws_access_key_id=kid, aws_secret_access_key=sec)
    say("Amazon Polly (free tier):")
    # the shape of the keys only, never the keys: an access key ID is 20 characters starting AKIA, a secret 40
    say(f"  key ID {'starts AKIA' if kid.strip().startswith('AKIA') else 'does NOT start AKIA'}, {len(kid.strip())} characters; "
        f"secret {len(sec.strip())} characters{'; key ID has spaces or quotes' if kid != kid.strip(' \"') else ''}")
    for name, voice, engine, text in (("english-amy-neural", "Amy", "neural", EN), ("english-arthur-neural", "Arthur", "neural", EN),
                                      ("english-geraint-welsh-english", "Geraint", "standard", EN),
                                      ("cymraeg-gwyneth", "Gwyneth", "standard", CY),
                                      ("english-amy-respelt", "Amy", "neural", respelt(EN)),
                                      ("english-brian-names-marked-cymraeg", "Brian", "standard", None)):
        if have(f"polly-{name}.mp3"):
            continue
        try:
            if text is None:
                r = p.synthesize_speech(Text=f"<speak>{cy_marked(EN)}</speak>", TextType="ssml", VoiceId=voice, Engine=engine, OutputFormat="mp3")
            else:
                r = p.synthesize_speech(Text=text, VoiceId=voice, Engine=engine, OutputFormat="mp3")
            save(f"polly-{name}.mp3", r["AudioStream"].read())
        except Exception as ex:  # noqa: BLE001
            code = getattr(ex, "response", {}).get("Error", {}).get("Code", type(ex).__name__)
            say(f"  {name}: refused ({code})")  # only the error's name: AWS messages can quote the key


# tools/voice_trial_only.txt (one service name a line, e.g. "polly") runs just those, so nothing else is redone
_only = os.path.join(ROOT, "tools", "voice_trial_only.txt")
ONLY = set(open(_only, encoding="utf-8").read().split()) if os.path.exists(_only) else None
for f in (elevenlabs, azure_f0, google):  # Amazon Polly dropped (Ifan, 28 Nov 2026: refused on the AWS free plan)
    if ONLY and f.__name__ not in ONLY:
        continue
    try:
        f()
    except Exception as ex:  # noqa: BLE001  one service failing must not stop the others
        say(f"{f.__name__}: failed ({ex})")
with open(os.path.join(OUT, "report.txt"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(REPORT) + "\n")
