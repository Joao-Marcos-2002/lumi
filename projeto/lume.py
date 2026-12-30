"""Comando unico do sistema. Uso: lume.py <acao> <video> [opcoes]

  novo NOME            cria a pasta do video com os modelos
  voz V [simular]      narra com a Ludo; so pede as cenas cujo texto mudou. simular = mostra o gasto sem pedir
  folha V [C1 ...]     8 quadros por cena, para conferir imagem
  checa V [V2 V3]      antes da previa, ~15 s: faixa ou legenda sobre peca pequena, cena que comeca vazia
  previa V             video inteiro em 360x640, com voz, legenda e som
  olha V [INI FIM]     UMA imagem com 24 quadros da previa (ou do trecho, em segundos)
  qualidade V [final]  mede claroes, tela vazia, leitura de titulo e som sobre palavra (so texto)
  economia V           pedidos de voz e tempo por etapa
  validar V            afirmacoes, storyboard e area segura
  portao V P1|P2|P3 "evidencia"    registra um portao conferido: P1 fontes, P2 roteiro e storyboard, P3 previa em dia e folha feita (olha)
  final V              render final; exige validador e portoes P1, P2 e P3
  montar V             (re)monta a partir dos quadros prontos
  conferir V           exame tecnico do master e folha de 24 quadros
  fila V1 V2 ...       final em sequencia
  estado               situacao de todos os videos e do disco"""
import json, os, re, shutil, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "sistema"))
from conf import AMB, BL, FF, FP, PROJ, PY, RAIZ
SIS = PROJ / "sistema"; VID = RAIZ / "videos"; SUB = "pesquisa roteiro fontes storyboard assets audio cenas renders legendas final metricas logs".split()


def pasta(v):
    p = VID / v
    if not re.fullmatch(r"[\w-]+", v) or not p.is_dir(): raise SystemExit(f"video nao encontrado: {v}")
    return p
def py(nome, *a): return subprocess.run([PY, "-X", "utf8", "-B", str(SIS / nome), *map(str, a)], env=AMB).returncode
def cenas(p): return [c["id"] for c in json.loads((p / "roteiro/episodio.json").read_text(encoding="utf-8"))["cenas"]]
def anota(p, *c):
    a = p / "logs/custos.csv"; novo = not a.exists()
    with a.open("a", encoding="utf-8") as f: f.write(("quando;etapa;segundos;detalhe\n" if novo else "") + ";".join([time.strftime("%Y-%m-%d %H:%M:%S"), *map(str, c)]) + "\n")
def blender(p, modo, *a, n=1):
    """n processos dividem os quadros entre si."""
    t = time.time(); ps = []
    for k in range(n):
        log = open(p / f"logs/{modo}_{k}.log", "w", encoding="utf-8"); ex = [f"-p{k}/{n}"] if n > 1 else []
        if plano2d(p): ps.append((subprocess.Popen(["node", str(SIS / "render2d.mjs"), p.as_posix(), modo, f"{k}/{n}"], env=AMB, stdout=log, stderr=subprocess.STDOUT), log)); continue
        ps.append((subprocess.Popen([BL, "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(p / "cenas/cena.py"), "--", modo, *a, *ex], env=AMB, stdout=log, stderr=subprocess.STDOUT), log))
    r = [q.wait() for q, _ in ps]; [l.close() for _, l in ps]
    for k in range(n):
        for l in (p / f"logs/{modo}_{k}.log").read_text(encoding="utf-8", errors="replace").splitlines():
            if re.match(r"FOLHA|PREVIA|QUADROS|AVISO|Traceback|\w*Error", l): print(" ", l)
    anota(p, modo, round(time.time() - t), " ".join(a) or "todas"); print(f"{modo}: {time.time() - t:.0f}s"); return max(map(abs, r))
def plano2d(p): return (p / "cenas/cena.js").exists()      # video desenhado em 2D (sistema/render2d.mjs) em vez de Blender
def modulos(p):
    """Arquivos do sistema que a cena usa, direta ou indiretamente, e as funcoes de origem."""
    if plano2d(p): return [p / "cenas/cena.js", SIS / "desenho2d.js", SIS / "render2d.mjs", SIS / "palco.js", SIS / "boneco.js", SIS / "elenco.js", SIS / "elenco2.js", SIS / "lugares3d.js"]
    v, fila = {}, [p / "cenas/cena.py"]
    while fila:
        for l in re.findall(r"^\s*(?:from|import)\s+([\w, ]+)|;\s*(?:from|import)\s+([\w, ]+)", fila.pop().read_text(encoding="utf-8"), re.M):
            for n in re.findall(r"\w+", " ".join(l)):
                f = SIS / f"{n}.py"
                if f.exists() and f not in v: v[f] = 1; fila.append(f)
    return sorted(v) + sorted((SIS / "origem").glob("*.py"))
def assinatura(p):
    """Muda quando cena, voz ou motor mudam; evita aproveitar quadros velhos."""
    import hashlib; h = hashlib.sha256()
    for f in [p / "cenas/cena.py", p / "audio/voz/tempos.json", *modulos(p)]: h.update(f.read_bytes() if f.exists() else b"")
    return h.hexdigest()[:16]
def prova(p, qual):
    """O que cada portao aprovou. P3: cena, voz e motor. P1: falas e fontes. P2: isso mais o storyboard. Se mudar, o portao cai."""
    if qual == "P3": return assinatura(p)
    import hashlib; le = lambda f: f.read_bytes() if f.exists() else b""
    t = json.dumps([[c["id"], c["texto"], c.get("fala"), c.get("afirmacoes")] for c in json.loads((p / "roteiro/episodio.json").read_text(encoding="utf-8"))["cenas"]])
    return hashlib.sha256(t.encode() + le(p / "fontes/afirmacoes.csv") + (le(p / "storyboard/storyboard.md") if qual == "P2" else b"")).hexdigest()[:16]
def por_cena(p):
    """Assinatura de cada cena: motor + mundo comum + funcao dela + tempos dela. Mudar a C5 nao invalida os quadros da C1."""
    import hashlib; s = (p / "cenas/cena.py").read_text(encoding="utf-8"); fn = dict((m[1].upper(), m[0]) for m in re.finditer(r"^def (c\d+)\(.*?(?=^\S|\Z)", s, re.M | re.S))
    for x in fn.values(): s = s.replace(x, "")
    s = re.sub(r"^(#|Episodio\().*$|\s+$", "", s, flags=re.M).strip(); base = s.encode() + b"".join(x.read_bytes() for x in modulos(p)); T = json.loads((p / "audio/voz/tempos.json").read_text(encoding="utf-8"))
    return {c: hashlib.sha256(base + fn.get(c, "").strip().encode() + json.dumps([T[c]["dur"], T[c]["palavras"]]).encode()).hexdigest()[:16] for c in cenas(p)}
def confere_quadros(p, sub):
    if plano2d(p): return                        # 2D redesenha tudo em segundos; nao ha o que reaproveitar
    d = p / "renders" / sub; m = d / "_origem.txt"; novas = por_cena(p)
    try: antes = json.loads(m.read_text())
    except (OSError, ValueError): antes = {}
    velho = d.with_name(f"{sub}_antigo_{time.strftime('%m%d_%H%M%S')}"); mud = [c for c in novas if (d / c).exists() and antes.get(c) != novas[c]]
    for c in mud: velho.mkdir(exist_ok=True); (d / c).rename(velho / c)
    if mud: print("cenas a conferir quadro a quadro:", *mud, f"(quadros anteriores em {velho.name}); so o que mudou na imagem e renderizado")
    d.mkdir(parents=True, exist_ok=True); m.write_text(json.dumps(novas))
def vivo(pid): return f'"{pid}"' in subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/FO", "CSV", "/NH"], capture_output=True, text=True, errors="replace").stdout
class Trava:
    """Criar pasta e atomico: so um processo consegue."""
    def __init__(s, p): s.d = p / "renders/.trava"
    def __enter__(s):
        s.d.parent.mkdir(exist_ok=True)
        for _ in range(2):
            try: s.d.mkdir(); (s.d / "pid").write_text(str(os.getpid())); return s
            except FileExistsError:
                time.sleep(.3); a = s.d / "pid"; pid = a.read_text() if a.exists() else "0"
                if vivo(pid): raise SystemExit(f"este video ja esta sendo renderizado (processo {pid})")
                shutil.rmtree(s.d, ignore_errors=True)
        raise SystemExit("nao consegui a trava")
    def __exit__(s, *_): shutil.rmtree(s.d, ignore_errors=True)
def portoes(p): a = p / "logs/portoes.json"; return json.loads(a.read_text(encoding="utf-8")) if a.exists() else {}


def novo(v):
    if not re.fullmatch(r"[\w-]+", v): raise SystemExit("use so letras sem acento, numeros, _ e -")
    p = VID / v
    if p.exists(): raise SystemExit("ja existe")
    for s in SUB: (p / s).mkdir(parents=True)
    for m, d in dict(episodio="roteiro/episodio.json", conceito="roteiro/conceito.md", ganchos="roteiro/ganchos.md", afirmacoes="fontes/afirmacoes.csv", storyboard="storyboard/storyboard.md", cena="cenas/cena.py", publicacao="final/publicacao.md", rubrica="logs/rubrica.md", estado="logs/estado.md").items():
        o = next((RAIZ / "templates").glob(m + ".*")); (p / d).write_text(o.read_text(encoding="utf-8").replace("@VIDEO@", v), encoding="utf-8", newline="\n")
    print("criado", p); return 0
def checa(*vs):
    """Sem renderizar: faixa ou legenda cobrindo peca pequena e cena que comeca vazia. Ate 3 videos ao mesmo tempo."""
    if len(vs) > 3: raise SystemExit("no maximo 3 videos por vez")
    P = [pasta(v) for v in vs]; L = [open(p / "logs/checa.log", "w", encoding="utf-8") for p in P]
    Q = [subprocess.Popen([BL, "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(p / "cenas/cena.py"), "--", "checa"], env=AMB, stdout=l, stderr=subprocess.STDOUT) for p, l in zip(P, L)]; r = [q.wait() for q in Q]; [l.close() for l in L]
    for p, x in zip(P, r): print("==", p.name, flush=True); x = x and print("falhou; veja logs/checa.log") or py("sobrepoe.py", p)
    return max(map(abs, r))
def previa(v):
    p = pasta(v)
    with Trava(p):
        m = p / "renders/previa.assinatura"; m.unlink(missing_ok=True); a = assinatura(p); confere_quadros(p, "previa")
        r = blender(p, "previa", n=3) or py("montar.py", p, "previa") or py("qualidade.py", p)
        if not r: m.write_text(a)          # o P3 so aceita a previa feita com a cena e a voz atuais
        return r
def final(v):
    p = pasta(v); g = portoes(p); falta = [k for k in ("P1", "P2", "P3") if k not in g]
    if py("validar.py", p): return 1
    if falta: print("faltam portoes:", *falta); return 1
    velho = [k for k in ("P1", "P2", "P3") if g[k].get("assinatura") != prova(p, k)]
    if velho: print("mudou depois da conferencia:", *velho, "| confira de novo e registre (P1 falas e fontes, P2 roteiro e storyboard, P3 cena ou voz: refaca a previa)"); return 1
    livre = shutil.disk_usage(RAIZ).free / 2**30, shutil.disk_usage((os.environ.get("SystemDrive", "C:") + "/")).free / 2**30
    if livre[0] < 20 or livre[1] < .5: print(f"pouco espaco: projeto: {livre[0]:.1f} GB, C: {livre[1]:.1f} GB"); return 1
    if (p / "logs/SEGURAR").exists(): print("SEGURADO: apague logs/SEGURAR quando o texto novo estiver pronto"); return 1
    with Trava(p): confere_quadros(p, "quadros"); return blender(p, "final", n=3) or py("montar.py", p) or (plano2d(p) and "function capa(" in (p / "cenas/cena.js").read_text(encoding="utf-8") and blender(p, "capa")) or conferir(v) or py("qualidade.py", p, "final")
def portao(v, qual, evid=""):
    p = pasta(v); g = portoes(p)
    if qual not in ("P1", "P2", "P3") or len(evid) < 10: raise SystemExit("uso: portao V P1|P2|P3 \"evidencia do que foi conferido\"")
    igual = lambda t: " ".join(re.findall(r"[a-z]+", t.lower())); usadas = {igual(x["evidencia"]): f"{d.name} {k}" for d in VID.iterdir() if d.is_dir() for k, x in portoes(d).items() if (d.name, k) != (v, qual)}
    if igual(evid) in usadas: raise SystemExit(f"evidencia repetida ({usadas[igual(evid)]}): escreva o que foi conferido neste video e neste portao")
    if qual == "P1" and py("validar.py", p): raise SystemExit("P1 exige o validador limpo")
    if qual == "P3":
        m, o, s = p / "renders/previa.assinatura", p / "renders/previa.mp4", p / "renders/previas/olha.png"
        if not o.exists() or not m.exists() or m.read_text() != assinatura(p): raise SystemExit("P3 exige previa sem GRAVE feita com a cena e a voz atuais: rode previa")
        if not s.exists() or s.stat().st_mtime < o.stat().st_mtime: raise SystemExit("P3 exige a folha desta previa: rode olha e olhe a imagem")
        from ritmo import trava
        if x := trava(p): raise SystemExit(x)
    g[qual] = dict(quando=time.strftime("%Y-%m-%d %H:%M"), evidencia=evid, assinatura=prova(p, qual)); (p / "logs/portoes.json").write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8"); print(qual, "registrado"); return 0
def conferir(v):
    p = pasta(v); f = p / "final" / f"{v}_master.mp4"; run = lambda *a: subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace", env=AMB)
    d = json.loads(run(FP, "-v", "error", "-count_packets", "-show_entries", "stream=codec_name,profile,width,height,pix_fmt,color_space,r_frame_rate,avg_frame_rate,nb_read_packets,sample_rate:format=duration", "-of", "json", str(f)).stdout)
    a, b = d["streams"]; dur = float(d["format"]["duration"]); tot = sum(c["dur"] for c in json.loads((p / "audio/voz/tempos.json").read_text(encoding="utf-8")).values())
    r = run(FF, "-hide_banner", "-nostats", "-i", str(f), "-vf", "blackdetect=d=0.1,freezedetect=n=0.0002:d=2", "-af", "ebur128=peak=true:framelog=verbose", "-f", "null", "-").stderr
    lufs, pico = float(re.findall(r"I:\s+(-[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+)", r)[-1])
    erros = run(FF, "-v", "error", "-i", str(f), "-f", "null", "-").stderr.strip()
    T = {"formato 1080x1920, 30 fps": (a["width"], a["height"], a["r_frame_rate"], a["avg_frame_rate"]) == (1080, 1920, "30/1", "30/1"), "H.264 High, yuv420p, bt709": (a["codec_name"], a["profile"], a["pix_fmt"], a.get("color_space")) == ("h264", "High", "yuv420p", "bt709"),
         "AAC 48 kHz": (b["codec_name"], b["sample_rate"]) == ("aac", "48000"), f"quadros ({a['nb_read_packets']}) e duracao ({dur:.2f}s)": int(a["nb_read_packets"]) == round(tot * 30) and abs(dur - tot) < .1,
         f"volume {lufs} LUFS (-15 a -13)": -15 <= lufs <= -13, f"pico {pico} dBTP (ate -1)": pico <= -1, "sem tela preta": "black_start" not in r, "sem imagem parada >2 s": "freeze_start" not in r, "abre ate o fim sem erro": not erros,
         "SRT, capa e versao sem legenda": all((p / "final" / f"{v}_{x}").exists() for x in ("pt-BR.srt", "capa.png", "sem_legenda.mp4"))}
    for k, o in T.items(): print("OK   " if o else "FALHA", k)
    (p / "renders/previas").mkdir(exist_ok=True); run(FF, "-v", "error", "-y", "-i", str(f), "-vf", f"fps=24/{dur},scale=250:-1,tile=8x3:padding=4", "-frames:v", "1", str(p / "renders/previas/final.png"))
    (p / "logs/tecnica.md").write_text("# Verificação técnica\n\n" + "\n".join(f"- {'OK' if o else 'FALHA'}: {k}" for k, o in T.items()) + "\n", encoding="utf-8"); return int(not all(T.values()))
def olha(v, ini=0, fim=None):
    p = pasta(v); f = p / "renders/previa.mp4"; ini = float(ini); d = float(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout); fim = min(float(fim or d), d)
    s = p / "renders/previas/olha.png"; s.parent.mkdir(exist_ok=True); r = subprocess.run([FF, "-v", "error", "-y", "-ss", str(ini), "-t", str(fim - ini), "-i", str(f), "-vf", f"fps=24/{fim - ini:.3f},scale=200:-1,tile=12x2:padding=3", "-frames:v", "1", str(s)]).returncode
    print(f"{s}  de {ini:.1f} a {fim:.1f}s, um quadro a cada {(fim - ini) / 24:.2f}s"); return r
def economia(v):
    import csv; p = pasta(v); S = {}; T = json.loads((p / "audio/voz/tempos.json").read_text(encoding="utf-8")); org = {c["chave"]["origem"] for c in T.values()}
    for r in csv.DictReader((p / "logs/custos.csv").open(encoding="utf-8"), delimiter=";"): x = S.setdefault(r["etapa"], [0, 0]); x[0] += 1; x[1] += int(r["segundos"])
    print(f"{len(org)} gravacoes usadas nas {len(T)} cenas"); [print(f"{k}: {n} vezes, {s / 60:.1f} min") for k, (n, s) in S.items()]; return 0
def estado():
    for d in sorted(VID.iterdir()):
        if d.is_dir(): print(f"{d.name:32s} portoes={','.join(portoes(d)) or '-':9s} previa={'sim' if (d / 'renders/previa.mp4').exists() else '-':4s} master={'sim' if any((d / 'final').glob('*_master.mp4')) else '-'}")
    print(f"livre: projeto: {shutil.disk_usage(RAIZ).free / 2**30:.0f} GB | C: {shutil.disk_usage(os.environ.get('SystemDrive', 'C:') + '/').free / 2**30:.0f} GB"); return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("novo", "voz", "folha", "previa", "checa", "validar", "portao", "final", "montar", "conferir", "fila", "estado", "olha", "economia", "qualidade"): print(__doc__); sys.exit(2)
    c, r = a[0], a[1:]
    if c == "voz": p = pasta(r[0]); t = time.time(); x = py("voz.py", p, *r[1:]); anota(p, "voz", round(time.time() - t), " ".join(r[1:]))
    elif c == "folha": p = pasta(r[0]); (p / "renders/previas").mkdir(parents=True, exist_ok=True); x = blender(p, "folha", *r[1:])
    elif c in ("montar", "validar", "qualidade"): x = py(c + ".py", pasta(r[0]), *r[1:])
    elif c == "fila":
        R = {}
        for v in r:
            try: R[v] = final(v)
            except SystemExit as e: R[v] = str(e)
        print("FILA", R); x = int(any(R.values()))
    else: x = globals()[c](*r)
    sys.exit(x or 0)
