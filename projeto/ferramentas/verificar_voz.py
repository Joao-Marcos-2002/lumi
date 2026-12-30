"""Confirma se uma voz existe no catalogo do Gemini TTS para a SUA chave. Nao gera audio e nao ativa cobranca.

Uso (Python 3.10+; nenhuma dependencia):
  python verificar_voz.py --guardar-chave     pede a chave sem mostra-la na tela e salva no arquivo local
  python verificar_voz.py                     procura "Ludo"
  python verificar_voz.py --idioma pt-BR      lista as vozes pt-BR, se Ludo nao servir

A chave vem de GEMINI_API_KEY ou de segredos/gemini.key (mude com LUME_ARQUIVO_CHAVE).
Saida: 0 = existe em pt-BR | 2 = nao encontrada | 3 = existe, mas nao em pt-BR | 4 = sem chave | 5 = erro da API
"""
import argparse, getpass, json, os, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

URL = "https://generativelanguage.googleapis.com/v1beta/voices"
ARQ = Path(os.environ.get("LUME_ARQUIVO_CHAVE", Path(__file__).resolve().parents[2] / "segredos/gemini.key"))


def chave():
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    return k or (ARQ.read_text(encoding="utf-8").strip() if ARQ.exists() else "")


def listar(k, **filtros):
    vozes, token = [], ""
    while True:
        q = {**filtros, "page_size": 1000, **({"page_token": token} if token else {})}
        req = urllib.request.Request(f"{URL}?{urllib.parse.urlencode(q)}", headers={"x-goog-api-key": k})
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.load(r)
        vozes += d.get("voices", [])
        token = d.get("next_page_token") or d.get("nextPageToken") or ""
        if not token:
            return vozes


def campo(v, nome):
    camel = nome.split("_")[0] + "".join(p.title() for p in nome.split("_")[1:])
    for d in (v, v.get("prompted") or {}):
        if d.get(nome) or d.get(camel):
            return d.get(nome) or d.get(camel)
    return ""


def linha(v):
    return " | ".join(f"{n}={campo(v, n) or '?'}" for n in
                      ("id", "display_name", "type", "language_code", "accent", "gender", "pitch", "persona", "description"))


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--voz", default="Ludo"); a.add_argument("--idioma"); a.add_argument("--guardar-chave", action="store_true")
    a = a.parse_args(argv)
    if a.guardar_chave:
        k = getpass.getpass("Cole a chave (ela nao aparece na tela): ").strip()
        if not k:
            print("Nada foi salvo."); return 4
        ARQ.parent.mkdir(parents=True, exist_ok=True); ARQ.write_text(k, encoding="utf-8")
        print("Chave salva em", ARQ); return 0
    k = chave()
    if not k:
        print("SEM CHAVE: rode com --guardar-chave ou defina GEMINI_API_KEY."); return 4
    try:
        if a.idioma:
            vs = listar(k, language_code=a.idioma)
            print(len(vs), "vozes em", a.idioma); [print(" ", linha(v)) for v in vs]; return 0 if vs else 2
        achadas = listar(k, search=a.voz)
    except urllib.error.HTTPError as e:
        try: msg = json.load(e).get("error", {}).get("message", "")
        except Exception: msg = ""
        print(f"ERRO DA API {e.code}: {msg.replace(k, '***')[:300]}"); return 5
    except (urllib.error.URLError, TimeoutError) as e:
        print("SEM CONEXAO:", e); return 5
    alvo = a.voz.casefold()
    exatas = [v for v in achadas if alvo in (str(campo(v, "id")).casefold(), str(campo(v, "display_name")).casefold())]
    for v in exatas: print("EXATA  ", linha(v))
    for v in achadas:
        if v not in exatas: print("parecida", linha(v))
    if not exatas:
        print(f'NAO ENCONTRADA: nenhuma voz se chama "{a.voz}". Nao troque a voz: decida com o usuario.'); return 2
    if any(str(campo(v, "language_code")).lower() == "pt-br" for v in exatas):
        print("OK: voz encontrada em pt-BR. Use o id acima. A qualidade ainda depende de escuta."); return 0
    print("ATENCAO: a voz existe, mas o catalogo nao a marca como pt-BR. Ouca uma amostra e decida."); return 3


if __name__ == "__main__":
    sys.exit(main())
