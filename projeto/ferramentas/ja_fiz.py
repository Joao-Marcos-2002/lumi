"""Tema repetido? Procura palavras em todos os roteiros entregues. Uso: ja_fiz.py palavra [palavra...]  (raiz da palavra: "dent", "fio dental")
Mostra os videos por numero de palavras achadas, com a fala. So aponta: quem decide se repete e quem le os roteiros."""
import glob, os, re, sys, unicodedata
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../entregas")).replace("\\", "/") + "/"
n = lambda s: unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()
P = [n(p) for p in sys.argv[1:]]
if not P: sys.exit(__doc__)
sem, L = [], []
for d in sorted(glob.glob(R + "video_*") + glob.glob(R + "piloto_*")):
    nome = os.path.basename(d); T = ""
    for a in ("roteiro.md", "legendas.srt"):
        if os.path.exists(f"{d}/{a}"): T = open(f"{d}/{a}", encoding="utf8", errors="ignore").read(); break
    if not T: sem.append(nome)
    alvo = n(T + " " + nome.replace("_", " ")); ach = [p for p in P if re.search(r"\b" + re.escape(p), alvo)]
    if ach: L.append((-len(ach), nome, ach, [x.strip() for x in T.splitlines() if any(re.search(r"\b" + re.escape(p), n(x)) for p in P)][:4]))
for _, nome, ach, F in sorted(L)[:12]:
    print(f"{nome}: {', '.join(ach)}"); [print("   ", f[:150]) for f in F]
print(f"{len(L)} de {len(glob.glob(R + 'video_*'))} videos com alguma palavra. Sem texto para buscar (conferir pelo nome): {', '.join(sem) or 'nenhum'}")
