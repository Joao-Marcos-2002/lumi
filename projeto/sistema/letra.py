"""Largura real do texto na fonte do projeto, lida do proprio TTF (sem dependencias)."""
import struct
from conf import RAIZ
ARQ = RAIZ / "assets_compartilhados/fontes_tipograficas/Montserrat-ExtraBold.ttf"
_b = ARQ.read_bytes(); _t = {}
for i in range(struct.unpack(">H", _b[4:6])[0]):
    g, _, o, n = struct.unpack(">4sLLL", _b[12 + 16 * i:28 + 16 * i]); _t[g.decode()] = o
_u = lambda f, o: struct.unpack_from(">" + f, _b, o)
EM = _u("H", _t["head"] + 18)[0]; _nh = _u("H", _t["hhea"] + 34)[0]; _asc, _desc = _u("HH", _t["OS/2"] + 74)
ESC = EM / (_asc + _desc)                        # o tamanho do ASS mede ascendente+descendente, nao o corpo
_map = {}
for i in range(_u("H", _t["cmap"] + 2)[0]):
    p, e, o = _u("HHL", _t["cmap"] + 4 + 8 * i); o += _t["cmap"]
    if _u("H", o)[0] == 4 and p == 3:
        n = _u("H", o + 6)[0] // 2; fim, ini = o + 14, o + 16 + 2 * n
        for k in range(n):
            a, z, d, r = _u("H", ini + 2 * k)[0], _u("H", fim + 2 * k)[0], _u("H", ini + 2 * n + 2 * k)[0], _u("H", ini + 4 * n + 2 * k)[0]
            for c in range(a, min(z, 0xFFFE) + 1):
                q = c + d if r == 0 else (_u("H", ini + 4 * n + 2 * k + r + 2 * (c - a))[0] or -d) + d
                _map[c] = q & 0xFFFF


def tem(c): return _map.get(ord(c), 0) > 0
def largura(txt, tam): return sum(_u("H", _t["hmtx"] + 4 * min(_map.get(ord(c), 0), _nh - 1))[0] for c in txt) / EM * ESC * tam
def cabe(txt, maior, larg): return min(maior, int(larg / max(largura(txt, 1), 1e-6)))
