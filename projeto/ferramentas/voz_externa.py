"""EXCECAO: narracao fora da Ludo, so quando o usuario mandar. O padrao continua sendo a Ludo.
  voz_externa.py guardar-chave              pede a chave do ElevenLabs sem mostra-la e grava em segredos/eleven.key
  voz_externa.py saldo                      creditos que restam (so consulta, nao gasta)
  voz_externa.py vozes                      lista as vozes da conta
  voz_externa.py gerar VIDEO ID [MODELO]    um pedido com o roteiro inteiro
  voz_externa.py usar VIDEO ARQUIVO         usa um audio baixado do site
  voz_externa.py tirar VIDEO                volta o video para a Ludo
Depois: lume.py voz VIDEO; lume.py previa VIDEO"""
import getpass, json, shutil, sys, urllib.error, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "sistema")); from conf import RAIZ
K, D, API = RAIZ / "segredos/eleven.key", RAIZ / "cache/voz/externa", "https://api.elevenlabs.io"
def pede(cam, corpo=None):
    if not K.exists(): raise SystemExit("SEM CHAVE: rode voz_externa.py guardar-chave")
    k = K.read_text(encoding="utf-8").strip(); q = urllib.request.Request(API + cam, json.dumps(corpo).encode() if corpo else None, {"xi-api-key": k, "Content-Type": "application/json"})
    try: return urllib.request.urlopen(q, timeout=180).read()
    except urllib.error.HTTPError as e: raise SystemExit(f"ERRO DO ELEVENLABS {e.code}: " + e.read().decode("utf-8", "replace").replace(k, "***")[:600])
def video(v): p = RAIZ / "videos" / v; assert (p / "roteiro/episodio.json").exists(), f"video inexistente: {v}"; return p
def marca(p, arq): (p / "roteiro/voz_externa.txt").write_text(str(arq), encoding="utf-8"); print("voz externa:", arq)
a = sys.argv[1:]
if a == ["guardar-chave"]:
    k = getpass.getpass("Cole a chave do ElevenLabs e tecle Enter (ela nao aparece): ").strip()
    if len(k) < 20: raise SystemExit("chave curta demais; nada gravado")
    K.write_text(k, encoding="utf-8"); print("chave gravada em", K)
elif a == ["saldo"]:
    s = json.loads(pede("/v1/user/subscription")); print(f"plano {s.get('tier')}: restam {s['character_limit'] - s['character_count']} de {s['character_limit']} creditos; excedente cobravel ligado: {s.get('can_extend_character_limit')}, limite extra: {s.get('max_credit_limit_extension')}; renova em {s.get('next_character_count_reset_unix')}")
elif a == ["vozes"]:
    for v in json.loads(pede("/v1/voices"))["voices"]: print(v["voice_id"], "|", v["name"], "|", v.get("category"), "|", v.get("labels"))
elif len(a) >= 3 and a[0] == "gerar":
    p = video(a[1]); t = " ".join(c.get("fala", c["texto"]).replace("~", " ") for c in json.loads((p / "roteiro/episodio.json").read_text(encoding="utf-8"))["cenas"]); D.mkdir(parents=True, exist_ok=True); arq = D / f"{a[1]}_{a[2]}.mp3"
    if arq.exists(): raise SystemExit(f"ja existe, nada pedido: {arq}")
    from validar import validar; E, _ = validar(p)
    if E: raise SystemExit("NADA PEDIDO, o roteiro nao passou no validador:\n  " + "\n  ".join(E))
    print(len(t), "caracteres"); arq.write_bytes(pede(f"/v1/text-to-speech/{a[2]}?output_format=mp3_44100_128", dict(text=t, model_id=a[3] if len(a) > 3 else "eleven_multilingual_v2"))); marca(p, arq)
elif len(a) == 3 and a[0] == "usar":
    p = video(a[1]); o = Path(a[2]); D.mkdir(parents=True, exist_ok=True); arq = D / (a[1] + "_site" + o.suffix.lower()); shutil.copy2(o, arq); marca(p, arq)
elif len(a) == 2 and a[0] == "tirar": (video(a[1]) / "roteiro/voz_externa.txt").unlink(missing_ok=True); print("voltou para a Ludo")
else: print(__doc__)
