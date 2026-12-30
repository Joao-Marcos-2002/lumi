"""Tempos por palavra, compartilhados entre Blender e montagem."""
import json, re, unicodedata
from pathlib import Path


def limpa(p):
    p = unicodedata.normalize("NFD", p.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in p if not unicodedata.combining(c)))


class Tempos:
    def __init__(self, pasta):
        self.d = json.loads((Path(pasta) / "audio/voz/tempos.json").read_text(encoding="utf-8"))

    def dur(self, cena):
        return self.d[cena]["dur"]

    def em(self, cena, ref):
        """ref: numero, '@palavra', '@palavra#2' (2a ocorrencia), '@palavra.' (fim) e '+0.3' / '-0.2'."""
        if not isinstance(ref, str):
            return float(ref)
        if ref == "fim":
            return self.dur(cena)
        m = re.fullmatch(r"@((?:[^#+.\-]|-(?=[^\d.]))+)(?:#(\d+))?(\.)?([+-][\d.]+)?", ref)
        alvo, n = limpa(m[1]), int(m[2] or 1)
        achados = [p for p in self.d[cena]["palavras"] if limpa(p["p"]) == alvo]
        exato = [p for p in self.d[cena]["palavras"] if re.sub(r"[^\w]", "", p["p"].lower()) == m[1].lower()]
        if len(exato) >= n: achados = exato          # "e" nao casa com "é" quando existe o exato
        if len(achados) < n:
            raise KeyError(f"{cena}: palavra {ref} ausente")
        return achados[n - 1]["fim" if m[3] else "ini"] + float(m[4] or 0)
