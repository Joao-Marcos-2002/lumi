"""Barra o render final quando falta base cientifica, campo do storyboard ou area segura. Uso: validar.py <pasta>. Saida 0 = liberado.
Confere FORMA e completude; se a fonte realmente sustenta a frase continua sendo revisao de quem leu a fonte."""
import csv, json, re, sys, unicodedata
from pathlib import Path
from conf import C
from letra import largura
CERTEZAS = {"consenso", "consistente", "preliminar", "hipotese", "desconhecido"}
CAMPOS = ["tempo e trecho", "funcao", "compreensao", "imagem", "composicao e escala", "camera", "animacao", "luz e cores", "texto e legenda", "som", "transicao", "tecnica", "referencia cientifica", "pronto quando"]
CAUSA = re.compile(r"\b(causa|causam|causou|provoca|provocam|previne|previnem|cura|curam|evita|evitam|aumenta|aumentam|reduz|reduzem)\b")
PROIBIDO = re.compile(r"\b(tome|tomem|pare de tomar|cura garantida|milagr\w+|medicos odeiam|ninguem te conta)\b")
ESSENCIAIS = ["funcao", "compreensao", "imagem", "animacao", "texto e legenda", "som", "referencia cientifica"]      # os que alguem decide em cada cena
CASO = re.compile(r"\bum tipo\b|\bmedid[ao]s? (em|com)\b|\bso (em|com|homens|mulheres)\b|\bapenas\b|\bsomente\b")
def sem(t): return " ".join("".join(c for c in unicodedata.normalize("NFD", (t or "").lower()) if not unicodedata.combining(c)).split())


def metodo2(ep, E, A):
    """Regras de 27/12/2026: duracao escolhida, tema e pergunta nos primeiros 3 s, um objetivo so."""
    m = C["metodo2"]; cs = ep["cenas"]; ids = [c["id"] for c in cs]; g = ep.get("gancho") or {}; seg = sum(len(c.get("fala", c["texto"]).replace("~", " ").split()) for c in cs) / m["palavras_por_min"] * 60
    if ep.get("objetivo") not in ("comentario", "compartilhamento", "salvamento"): E.append("'objetivo': escolha um so entre comentario, compartilhamento e salvamento")
    if seg > m["duracao"][1] and len(ep.get("motivo_duracao", "")) < 20: E.append(f"roteiro de ~{seg:.0f}s passa de {m['duracao'][1]}s: corte, ou escreva 'motivo_duracao' dizendo o que se perderia")
    elif seg < m["duracao"][0]: A.append(f"roteiro de ~{seg:.0f}s: confira se o mecanismo ficou claro")
    for k in ("tema", "pergunta"):
        if not str(g.get(k, "")).startswith("@"): E.append(f"gancho: falta '{k}' (a palavra da C1 em que ele fica claro, ex.: '@barriga')")
    d = g.get("divida")
    if d and (d.get("paga") not in ids or ids.index(d["paga"]) < len(ids) / 2): E.append("gancho: a divida precisa ser paga numa cena da segunda metade ('paga': 'C5')")
    if len(re.split(r"[.?!\u2026]", cs[0]["texto"])[0].split()) > 12: E.append("primeira frase com mais de 12 palavras")
    if re.match(r"(voce sabia|silencio)", sem(cs[0]["texto"])): A.append("abertura generica: comece pela situacao ou pelo fenomeno")
    if sum("?" in c["texto"] for c in cs[-1:]) and cs[-1]["texto"].count("?") > 1: A.append("mais de uma pergunta no final: deixe um convite so")


def trava(P, ep, af, E):
    """Para episodio com 'trava': o alcance da fonte tem de estar na fala, e o texto a narrar tem de ser o que passou pela trava de coerencia.
    Nao prova que a revisao foi bem feita: so impede pular o registro e contradizer o que ele diz."""
    cs = ep["cenas"]; ids = [c["id"] for c in cs]
    for i, r in af.items():
        cn = (r.get("cena") or "").strip(); vale = sem(r.get("vale_para"))
        if sem(r.get("status")) == "cortar" or sem(r.get("tipo")) == "imagem" or cn not in ids: continue
        k = ids.index(cn); perto = sem(" ".join(c["texto"] for c in cs[max(0, k - 1):k + 1]))
        falta = [t.strip() for t in vale.split("|") if t.strip() and t.strip() not in perto]
        if not vale: E.append(f"afirmacao {i}: falta 'vale_para' (as palavras do caso que a fonte mediu, separadas por |, ou 'geral')")
        elif vale == "geral":
            if CASO.search(sem(r.get("limitacoes"))): E.append(f"afirmacao {i}: 'vale_para' diz geral, mas a limitacao descreve um caso especifico")
        elif falta: E.append(f"afirmacao {i}: a fonte vale para '{r['vale_para']}', e nem a cena {cn} nem a anterior dizem: {', '.join(falta)}")
    f = P / "roteiro/coerencia.md"; t = sem(f.read_text(encoding="utf-8")) if f.exists() else ""
    if not t: E.append("falta roteiro/coerencia.md (trava de coerencia, METODO_LUME.md 3.2)")
    else: E += [f"cena {c['id']}: o texto nao e o que esta em roteiro/coerencia.md" for c in cs if sem(c["texto"]) not in t]


def validar(P):
    E, A = [], []; P = Path(P)
    try: ep = json.loads((P / "roteiro/episodio.json").read_text(encoding="utf-8"))
    except Exception as x: return [f"roteiro/episodio.json: {x}"], A
    arq = P / "fontes/afirmacoes.csv"; L = list(csv.DictReader(arq.open(encoding="utf-8-sig"), delimiter=";")) if arq.exists() else []
    af = {r["id"].strip(): r for r in L if (r.get("id") or "").strip()}; textos = {c["id"]: c["texto"] for c in ep["cenas"]}
    if not af and not all(c.get("sem_fato") for c in ep["cenas"]): E.append("fontes/afirmacoes.csv vazio ou ausente")
    fontes = set()
    for i, r in af.items():
        v = {k: sem(x) for k, x in r.items() if k}
        if v.get("status") == "cortar": continue
        if v.get("status") != "aprovado": E.append(f"afirmacao {i}: status '{r.get('status')}'")
        for k in ("frase_exata", "tipo", "fonte", "url_ou_doi", "ano", "acesso", "trecho_que_sustenta", "populacao", "desenho", "limitacoes", "certeza", "leitura"):
            if not v.get(k): E.append(f"afirmacao {i}: campo vazio '{k}'")
        if v.get("certeza") and v["certeza"] not in CERTEZAS: E.append(f"afirmacao {i}: certeza desconhecida '{r['certeza']}'")
        if v.get("url_ou_doi") and not re.match(r"https?://|10\.\d{4}", v["url_ou_doi"]): E.append(f"afirmacao {i}: url_ou_doi invalido")
        fontes.add(v.get("url_ou_doi")); cena = textos.get(r.get("cena", "").strip()); so_imagem = v.get("tipo") == "imagem"
        if cena is None: E.append(f"afirmacao {i}: cena '{r.get('cena')}' nao existe")
        elif not so_imagem and v.get("frase_exata") not in sem(cena): E.append(f"afirmacao {i}: a frase nao esta no texto da cena {r['cena']} (roteiro mudou?)")
        fr = v.get("frase_exata", ""); todo = sem(" ".join(textos.values()))
        if "observacional" in v.get("desenho", "") and CAUSA.search(fr): E.append(f"afirmacao {i}: estudo observacional com verbo de causa")
        if v.get("populacao") in ("animais", "celulas") and not re.search(r"camundong|ratos?\b|animais|celulas|laboratorio|macac|porcos?|peixes?", todo): E.append(f"afirmacao {i}: estudo em {r['populacao']} sem dizer isso no roteiro")
        if v.get("efeito_relativo") and not v.get("efeito_absoluto"): E.append(f"afirmacao {i}: risco relativo sem o absoluto")
        if v.get("leitura") == "somente resumo": A.append(f"afirmacao {i}: fonte lida so pelo resumo")
        if v.get("certeza") in ("preliminar", "hipotese") and not re.search(r"estudo|pesquisa|possivel|talvez|parece|pode|suger|ainda nao|hipotese", sem(cena)): A.append(f"afirmacao {i}: certeza '{r['certeza']}', mas a cena fala como fato")
    if af and len(fontes) < 2: E.append("menos de duas fontes diferentes")
    for c in ep["cenas"]:
        ids = c.get("afirmacoes", [])
        if not ids and not c.get("sem_fato"): E.append(f"cena {c['id']}: sem 'afirmacoes' e sem 'sem_fato': true")
        for i in ids:
            if i not in af: E.append(f"cena {c['id']}: afirmacao {i} nao existe")
        if PROIBIDO.search(sem(c["texto"])): E.append(f"cena {c['id']}: termo proibido '{PROIBIDO.search(sem(c['texto']))[0]}'")
        for t in c.get("titulos", []):
            for x in t[0].split("|"):
                if largura(x, 44) > C["area_segura"]["x"][1] - C["area_segura"]["x"][0] - 72: E.append(f"cena {c['id']}: titulo longo demais '{x}'")
    na_cena, cj = ep.get("titulo_na_cena"), P / "cenas/cena.js"      # titulo desenhado na propria cena (contador, placa): declarado no episodio e presente no codigo
    if not any(t[1] == 0 for t in ep["cenas"][0].get("titulos", [])) and not (na_cena and cj.exists() and na_cena in cj.read_text(encoding="utf-8")): E.append("primeira cena sem titulo no quadro 0")
    # 29/12/2026: o dono trocou a pergunta final pelo convite de curtir e seguir. Videos antigos, so com pergunta, continuam validos.
    if not ep.get("sem_convite") and "siga" not in sem(ep["cenas"][-1]["texto"]) and "?" not in ep["cenas"][-1]["texto"]: E.append("ultima cena sem o convite de curtir e seguir (regra do usuario)")
    if "siga" in sem(ep["cenas"][-1]["texto"]) and "?" in ep["cenas"][-1]["texto"]: A.append("ultima cena tem pergunta: o fim agora e so o convite")
    if not ep.get("sem_convite") and re.search(r"\bcoment[ae]m?\b", sem(ep["cenas"][-1]["texto"])): A.append("ultima cena pede 'comenta': prefira so a pergunta, sem palavra fixa")
    if ep.get("metodo") == 2: metodo2(ep, E, A)
    if ep.get("trava"): trava(P, ep, af, E)
    sb = P / "storyboard/storyboard.md"; sb = sb.read_text(encoding="utf-8") if sb.exists() else ""
    for c in ep["cenas"]:
        m = re.search(rf"^##\s+{re.escape(c['id'])}\b.*?$(.*?)(?=^##\s|\Z)", sb, re.M | re.S)
        if not m: E.append(f"storyboard: falta a cena {c['id']}"); continue
        campos = {sem(a): b.strip() for a, b in re.findall(r"^\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|\s*$", m[1], re.M)}
        for k in (ESSENCIAIS if ep.get("trava") else CAMPOS):
            if len(campos.get(k, "")) < 4: E.append(f"storyboard {c['id']}: campo vazio '{k}'")
    return E, A


if __name__ == "__main__":
    E, A = validar(sys.argv[1])
    for x in A: print("AVISO", x)
    for x in E: print("BLOQUEIO", x)
    print("LIBERADO" if not E else f"{len(E)} bloqueios"); sys.exit(bool(E))
