"""Reaproveita quadros finais que nao mudaram. A previa nova (metade dos quadros da cena, 360x640) e comparada com a previa do final anterior.
Um quadro final so e reaproveitado se a previa for igual nele e em volta (4 quadros para cada lado)."""
import hashlib, json, re, subprocess
from pathlib import Path
import numpy as np
from conf import FF
SIS = Path(__file__).parent; L, A = 180, 320; TOL = 4      # maior diferenca aceita, de 0 a 255, em qualquer ponto; repetir o render da ate 1


def receita():
    """Muda quando muda a qualidade do render final, o que a previa nao mostra."""
    s = (SIS / "base.py").read_text(encoding="utf-8"); h = hashlib.sha256()
    for n in ("rodar", "_final"): h.update(re.search(rf"^    def {n}\(.*?(?=^    def |\Z)", s, re.M | re.S)[0].encode())
    for f in sorted(SIS.rglob("*.py")):
        t = f.read_text(encoding="utf-8")
        if "def configurar_render" in t: h.update(t.encode())
    return h.hexdigest()[:16]
def le(pasta):
    fs = sorted(Path(pasta).glob("[0-9]*.png")); b = b"".join(f.read_bytes() for f in fs)
    r = subprocess.run([FF, "-v", "error", "-f", "image2pipe", "-c:v", "png", "-i", "-", "-vf", f"scale={L}:{A}:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], input=b, capture_output=True).stdout
    q = np.frombuffer(r, "u1").reshape(-1, A, L, 3)
    if len(q) != len(fs): raise ValueError(f"previa ilegivel em {pasta}")
    return [int(f.stem) for f in fs], q
def previa_atual(p, novas):
    m = p / "renders/previa/_origem.txt"
    try: return json.loads(m.read_text()) == novas
    except (OSError, ValueError): return False
def guarda(p, novas):
    """Depois do final pronto: guarda a aparencia dele, vista pela previa do mesmo codigo."""
    if not previa_atual(p, novas): return
    d = p / "renders/quadros/_vista"; d.mkdir(exist_ok=True)
    for c in novas: f, q = le(p / "renders/previa" / c); np.savez_compressed(d / f"{c}.npz", f=f, q=q)
    (d / "receita.txt").write_text(receita())
def aproveita(p, c, velha, novas):
    """Move de volta, da pasta velha, os quadros iguais da cena c. Devolve quantos."""
    v = p / "renders/quadros/_vista"
    if not previa_atual(p, novas) or not (v / f"{c}.npz").exists() or (v / "receita.txt").read_text() != receita(): return 0
    z = np.load(v / f"{c}.npz"); antes = dict(zip(z["f"].tolist(), z["q"])); f, q = le(p / "renders/previa" / c)
    igual = {k: k in antes and int(np.abs(antes[k].astype("i2") - x).max()) <= TOL for k, x in zip(f, q)}; d = p / "renders/quadros" / c; n = 0
    for a in sorted(Path(velha).glob("[0-9]*.png")):
        k = int(a.stem); perto = [igual[j] for j in range(k - 4, k + 5) if j in igual]
        if k <= max(igual) + 1 and perto and all(perto): d.mkdir(exist_ok=True); a.rename(d / a.name); n += 1
    return n
