import sys; from pathlib import Path; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "projeto/sistema"))
import base; from base import *; from anatomia import peca, liso
# Monte objetos aqui, uma vez. Cada cena e uma funcao do tempo: t em segundos, w("@palavra") = instante da palavra.
ambiente_base(); montar_camera()


def c1(t, w):
    enquadra((0, 0, 1), 3)


Episodio(Path(__file__).parents[1], {"C1": c1}).rodar()
