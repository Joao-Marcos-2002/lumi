"""Textos de um video em formato de historia (personagem 2D em palco 3D). from historia import *; ver 2026-12_olho_abandonado/logs/textos.py
  C(id, texto, afirmacoes|None, sons, cauda, **extras)   Q(funcao, compreensao, imagem, animacao, cores, titulos, som, afirmacao, pronto, camera)
  conta(__file__, ..., titulo_na_cena=, creditos=)       aplica ritmo 1.08, pausa .22, legenda por frase em y 1450 e a data de hoje"""
import json, re, time
from pathlib import Path
import lote, textos
HOJE = time.strftime("%Y-%m-%d")
def C(i, t, af=None, sons=(), cauda=.3, **k): return textos.c(i, t, af, {}, [], [list(s) for s in sons], cauda=cauda, **{"frase": True, "leg_y": 1450, **k})
def A(*x, **k): r = textos.a(*x, **k); r[7] = HOJE; return r
def Q(*x): return lote.sb(*x[:9], comp="Não definido", cam=x[9], tec="Personagem 2D em palco 3D (sistema/palco.js e elenco.js)")
def conta(arq, titulo_na_cena, segredo, *a):
    lote.faz(arq, *a); P = Path(arq).resolve().parents[1]
    p = P / "roteiro/episodio.json"; e = json.loads(p.read_text(encoding="utf-8")); e.update(ritmo=1.08, pausa_max=.22, titulo_na_cena=titulo_na_cena); p.write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
    p = P / "final/publicacao.md"
    if a[-1] is None or not p.exists(): return          # sem textos de publicacao
    t = p.read_text(encoding="utf-8"); p.write_text(re.sub(r"\*\*Créditos:\*\*.*", lambda m: "**Créditos:** personagens, cenários, animação, música e efeitos feitos por código para este vídeo.\n\n" + segredo, t), encoding="utf-8")
def S(funcao, entende, imagem, anima, som, af="sem fato", tit="Sem título"): return Q(funcao, entende, imagem, anima, "Não definido", tit, som, af, "Não definido", "Não definido")
