"""Chamada unica ao Gemini TTS com a voz aprovada. A chave nunca e impressa nem gravada. Resultado em cache por texto+voz+modelo+estilo."""
import base64, csv, hashlib, io, json, os, time, urllib.error, urllib.request, wave
from datetime import datetime, timedelta, timezone
from conf import C, RAIZ
URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
CACHE = RAIZ / "cache/voz"


def _chave():
    k = os.environ.get("GEMINI_API_KEY", "").strip(); a = RAIZ / "segredos/gemini.key"
    k = k or (a.read_text(encoding="utf-8").strip() if a.exists() else "")
    if not k: raise SystemExit("SEM CHAVE: rode ferramentas/verificar_voz.py --guardar-chave")
    return k


def _audio(o):
    """Procura o bloco de audio na resposta, seja qual for o nivel em que venha."""
    if isinstance(o, dict):
        if isinstance(o.get("data"), str) and ("audio" in str(o.get("mime_type", "")) + str(o.get("type", ""))): return o
        o = list(o.values())
    if isinstance(o, list):
        for x in o:
            r = _audio(x)
            if r: return r


def pedidos_hoje():
    """Pedidos desde a meia-noite do Pacifico, quando a cota gratuita diaria recomeca."""
    a = CACHE / "pedidos.csv"
    if not a.exists(): return 0
    try: from zoneinfo import ZoneInfo; z = ZoneInfo("America/Los_Angeles")
    except Exception: z = timezone(timedelta(hours=-8))
    ini = datetime.now(z).replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
    return sum(time.mktime(time.strptime(r["quando"], "%Y-%m-%d %H:%M:%S")) >= ini for r in csv.DictReader(a.open(encoding="utf-8"), delimiter=";"))


def caminho(texto, estilo=None, variante=0):
    v = C["voz"]; estilo = v["estilo"] if estilo is None else estilo
    return CACHE / (hashlib.sha256(json.dumps([texto, v["id"], v["modelo"], estilo, variante], ensure_ascii=False).encode()).hexdigest()[:16] + ".wav")


def falar(texto, estilo=None, variante=0):
    """Devolve o caminho do WAV. variante>0 forca outra geracao do mesmo texto."""
    v = C["voz"]; estilo = v["estilo"] if estilo is None else estilo
    CACHE.mkdir(parents=True, exist_ok=True); arq = caminho(texto, estilo, variante); cod = arq.stem
    if arq.exists(): return arq
    if pedidos_hoje() >= v["pedidos_por_dia"]: raise SystemExit("Cota diaria de voz usada; ela recomeca a meia-noite do Pacifico. Nada foi pedido.")
    bloco = {"type": "text", "text": texto}
    if estilo: bloco["annotations"] = [{"type": "speech_metadata", "style": estilo}]
    corpo = {"model": v["modelo"], "input": [{"type": "user_input", "content": [bloco]}], "response_format": {"type": "audio"},
             "generation_config": {"speech_config": [{"voice": v["id"]}]}}
    k = _chave(); t0 = time.time()
    for tent in (1, 2):
        try:
            req = urllib.request.Request(URL, json.dumps(corpo).encode(), {"x-goog-api-key": k, "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=180) as r: d = json.load(r)
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace").replace(k, "***")[:900]
            if e.code == 429 and tent == 1 and "PerDay" not in msg and "per day" not in msg.lower(): time.sleep(62); continue
            raise SystemExit(f"ERRO DO GEMINI {e.code}: {msg}")
    a = _audio(d)
    if not a: raise SystemExit("Resposta sem audio; campos: " + ", ".join(d))
    dados = base64.b64decode(a["data"])
    if dados[:4] != b"RIFF":
        b = io.BytesIO()
        with wave.open(b, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(dados)
        dados = b.getvalue()
    tmp = arq.with_suffix(".tmp"); tmp.write_bytes(dados); os.replace(tmp, arq)
    arq.with_suffix(".json").write_text(json.dumps(dict(texto=texto, voz=v["id"], modelo=v["modelo"], estilo=estilo, variante=variante, uso=d.get("usage")), ensure_ascii=False, indent=1), encoding="utf-8")
    reg = CACHE / "pedidos.csv"; novo = not reg.exists()
    with reg.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        if novo: w.writerow(["quando", "codigo", "caracteres", "segundos_espera"])
        w.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), cod, len(texto), round(time.time() - t0, 1)])
    return arq
