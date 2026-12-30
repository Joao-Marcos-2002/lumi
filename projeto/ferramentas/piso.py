"""Piso de qualidade, depois da previa e antes do P3. Uso: piso.py VIDEO [final]
Compara com os videos aprovados pelo dono (24, 30, 33 e piloto do enjoo). Passar aqui nao prova que o video ficou bom."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "sistema")); from conf import RAIZ; from ritmo import LIMITE, planos
p = RAIZ / "videos" / sys.argv[1]; ruim = []
f = next((p / "final").glob("*_master.mp4")) if "final" in sys.argv else p / "renders/previa.mp4"
T = json.loads((p / "audio/voz/tempos.json").read_text(encoding="utf-8")); dur = sum(c["dur"] for c in T.values()); pal = sum(len(c["palavras"]) for c in T.values())
G = planos(f, dur); g = [j - i for i, j in G]; medio = dur / len(g); m = max(g); quando = G[g.index(m)][0]
print(f"{dur:.1f}s, {pal} palavras, {len(g)} planos, media {medio:.1f}s, maior {m:.1f}s aos {quando:.1f}s")
if medio > LIMITE: ruim.append(f"plano medio {medio:.1f}s; nos aprovados, 2,1 a 2,4s: faltam planos ou acoes novas")
if m > 8: ruim.append(f"plano de {m:.1f}s a partir de {quando:.1f}s: conferir se algo muda dentro dele")
if dur > 52: ruim.append(f"{dur:.0f}s: mais longo que todos os aprovados")
e = p / "logs/espectador.md"; s = e.read_text(encoding="utf-8") if e.exists() else ""
for t in ("## Roteiro", "## Pr\u00e9via"):
    c = s.split(t + "\n", 1)[1].split("\n## ")[0].strip() if t + "\n" in s else ""
    if len(c) < 80: ruim.append(f"espectador cego sem registro em logs/espectador.md: {t}")
print("\n".join("ABAIXO DO PISO: " + x for x in ruim) or "piso ok"); sys.exit(bool(ruim))
