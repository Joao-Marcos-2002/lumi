"""Gera os arquivos de texto de um video a partir de um so modulo (logs/textos.py). Ver videos/2026-12_dedos_enrugados."""
import csv, json
from pathlib import Path
A, V, C, B, Z = "amarelo", "verde", "coral", "branco", "azul"
H = "id;cena;frase_exata;tipo;fonte;url_ou_doi;ano;acesso;trecho_que_sustenta;populacao;desenho;n;efeito_absoluto;efeito_relativo;limitacoes;contraevidencia;certeza;leitura;status;vale_para".split(";")
K = "Função|Compreensão|Imagem|Composição e escala|Câmera|Animação|Luz e cores|Texto e legenda|Som|Transição|Técnica|Referência científica|Pronto quando".split("|")
def c(i, t, af=None, dest={}, tit=[], sons=[], fala=None, **k):
    d = dict(id=i, texto=t)
    if fala: d["fala"] = fala
    if af: d["afirmacoes"] = af
    else: d["sem_fato"] = True
    return {**d, "destaques": dest, "titulos": tit, "sons": sons, **k}
def a(i, cn, fr, ft, u, an, tr, lim, con="", cer="consenso", des="revisão narrativa", n="", ab="", lei="trechos do texto completo", tipo="fato", vale=""):      # vale: palavras do caso que a fonte mediu, separadas por |, ou "geral"
    return [i, cn, fr, tipo, ft, u, an, "2026-12-27", tr, "humanos", des, n, ab, "", lim, con, cer, lei, "aprovado", vale]
def cria(P, meta, cenas, afs, sb, arquivos):
    P = Path(P); json.dump({**meta, "cenas": cenas}, (P / "roteiro/episodio.json").open("w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with (P / "fontes/afirmacoes.csv").open("w", encoding="utf-8-sig", newline="") as f: w = csv.writer(f, delimiter=";"); w.writerow(H); w.writerows(afs)
    o = f"# Storyboard: {meta['titulo']}\n"
    for x in cenas:
        v = sb[x["id"]].split("|"); v[8] = v[8] if len(v[8]) > 3 else "Som de " + v[8].lower(); v[11] = "Afirmação " + v[11]; assert len(v) == 13, (x["id"], len(v))
        o += f"\n## {x['id']}\n\n| Campo | Conteúdo |\n|---|---|\n| Tempo e trecho | {x['id']} inteira: {x['texto']} |\n" + "".join(f"| {k} | {q} |\n" for k, q in zip(K, v))
    (P / "storyboard/storyboard.md").write_text(o, encoding="utf-8")
    np = sum(len(x["texto"].split()) for x in cenas)
    (P / "roteiro/roteiro.md").write_text("# Roteiro\n\n" + "\n\n".join(f"**{x['id']}** ({', '.join(x.get('afirmacoes', ['sem fato']))}): {x['texto']}" for x in cenas) + f"\n\nTotal: {np} palavras.\n", encoding="utf-8")
    for n, t in arquivos.items(): (P / n).write_text(t, encoding="utf-8")
    print(P.name, np, "palavras")
