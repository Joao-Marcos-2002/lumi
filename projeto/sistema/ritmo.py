"""Ritmo da previa: mede os planos e trava o P3 quando estao parados (METODO_LUME.md, secao 3.9, regra 1).
Usado por lume.py (portao P3) e ferramentas/piso.py. Uso direto: ritmo.py PASTA_DO_VIDEO
Explicacao aceita em logs/direcao.md, uma linha por plano:
- 15.6 a 26.3 | muda: o que muda na tela | motivo: por que nao cortar"""
import json, re, subprocess, sys
from pathlib import Path
from conf import FF
LIMITE = 2.7      # segundos por plano, em media
FOLGA = .6        # diferenca aceita entre o tempo escrito e o medido
LINHA = re.compile(r"^\s*[-*]\s*(\d+(?:[.,]\d+)?)\s*s?\s*(?:a|-|–)\s*(\d+(?:[.,]\d+)?)\s*s?\s*\|\s*muda:\s*(.+?)\s*\|\s*motivo:\s*(.+?)\s*$", re.I | re.M)


def planos(video, dur):
    """Lista de (inicio, fim) de cada plano, pelos cortes que o FFmpeg enxerga. Erro de leitura para tudo: nunca vira 'sem problema'."""
    r = subprocess.run([str(FF), "-hide_banner", "-i", str(video), "-vf", "scale=180:-1,select='gt(scene,0.22)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: raise SystemExit("ERRO: nao consegui ler " + str(video))
    k = []
    for x in map(float, re.findall(r"pts_time:([\d.]+)", r.stderr)):
        if not k or x - k[-1] > .25: k.append(x)
    b = [0.] + k + [dur]; return list(zip(b, b[1:]))
def duracao(p): return sum(c["dur"] for c in json.loads((p / "audio/voz/tempos.json").read_text(encoding="utf-8")).values())
def explicacoes(p):
    """Linhas validas de logs/direcao.md. 'muda' e 'motivo' precisam de 20 letras, e o mesmo texto nao serve para dois planos."""
    f = p / "logs/direcao.md"; vistas, boas = set(), []
    for a, b, muda, motivo in LINHA.findall(f.read_text(encoding="utf-8") if f.exists() else ""):
        t = " ".join(re.findall(r"\w+", f"{muda} {motivo}".lower()))
        if len(muda) < 20 or len(motivo) < 20 or t in vistas: continue
        vistas.add(t); boas.append((float(a.replace(",", ".")), float(b.replace(",", "."))))
    return boas
def trava(p):
    """'' se o ritmo passa; senao, a mensagem. Plano explicado sai da conta, e o resto precisa ficar no limite."""
    G = planos(p / "renders/previa.mp4", duracao(p)); media = lambda g: sum(b - a for a, b in g) / len(g) if g else 0
    if media(G) <= LIMITE: return ""
    E = explicacoes(p); falta = [(a, b) for a, b in G if not any(abs(a - x) <= FOLGA and abs(b - y) <= FOLGA for x, y in E)]
    if media(falta) <= LIMITE: return ""
    pede, resto = [], sorted(falta, key=lambda g: g[1] - g[0])
    while media(resto) > LIMITE: pede.append(resto.pop())
    return (f"P3 bloqueado: plano medio de {media(G):.1f}s, limite {LIMITE}s (METODO_LUME.md, 3.9). Corrija a imagem e refaca a previa, ou explique em logs/direcao.md, uma linha por plano:\n"
            + "\n".join(f"- {a:.1f} a {b:.1f} | muda: ... | motivo: ..." for a, b in sorted(pede)))


if __name__ == "__main__": m = trava(Path(sys.argv[1])); print(m or "ritmo ok"); sys.exit(bool(m))
