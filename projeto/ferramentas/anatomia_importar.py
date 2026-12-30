"""Converte conceitos do BodyParts3D (OBJ, mm) em pecas prontas e registra no catalogo.
Uso: anatomia_importar.py --buscar "left kidney"   |   anatomia_importar.py FMA7088 FMA7148 ..."""
import csv, sys, zipfile
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sistema")); from conf import RAIZ
A = RAIZ / "assets_compartilhados/anatomia/bodyparts3d"; O = A / "original"; CAT = RAIZ / "assets_compartilhados/CATALOGO.csv"
def tab(n): return [l.rstrip("\n").split("\t") for l in (O / n).open(encoding="utf-8")][1:]
if sys.argv[1] == "--buscar":
    for t in ("isa", "partof"):
        for r in tab(f"{t}_parts_list_e.txt"):
            if sys.argv[2].lower() in r[2].lower(): print(r[0], r[2], f"({t})")
    raise SystemExit
(A / "pecas").mkdir(exist_ok=True)
feitos = {l.split(";")[0] for l in CAT.open(encoding="utf-8")} if CAT.exists() else set()
for fma in sys.argv[1:]:
    for t in ("partof", "isa"):
        el = [r for r in tab(f"{t}_element_parts.txt") if r[0] == fma]
        if el: break
    else: print("NAO ENCONTRADO", fma); continue
    z = zipfile.ZipFile(O / f"{t}_BP3D_4.0_obj_99.zip"); nomes = {Path(n).stem: n for n in z.namelist() if n.endswith(".obj")}; V, F, n0 = [], [], 0
    for r in el:
        v = []
        for l in z.read(nomes[r[2]]).decode().splitlines():
            if l.startswith("v "): v.append([float(x) for x in l.split()[1:4]])
            elif l.startswith("f "): q = [int(x.split("/")[0]) - 1 + n0 for x in l.split()[1:]]; F += [[q[0], q[i], q[i + 1]] for i in range(1, len(q) - 1)]
        V += v; n0 += len(v)
    V, F = np.array(V), np.array(F); u, inv = np.unique(V.round(4), axis=0, return_inverse=True); F = inv.reshape(-1)[F]
    F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]; np.savez_compressed(A / "pecas" / f"{fma}.npz", v=u, f=F)
    print(fma, el[0][1], f"{len(el)} partes, {len(u)} vertices, centro {((u.min(0) + u.max(0)) / 2).round()} tamanho {np.ptp(u, axis=0).round()} mm")
    if fma not in feitos:
        novo = not CAT.exists()
        with CAT.open("a", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter=";")
            if novo: w.writerow(["id", "nome", "arquivo", "origem", "licenca", "credito"])
            w.writerow([fma, el[0][1], f"anatomia/bodyparts3d/pecas/{fma}.npz", "https://dbarchive.biosciencedbc.jp/en/bodyparts3d/", "CC BY 4.0", "BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International"])
