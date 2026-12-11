#!/usr/bin/env python3
"""Controle dos 12 vídeos de exercício: marcar assistido, progresso e próximo."""
import sys

VIDEOS = [
    "01 - Aquecimento e alongamento", "02 - Caminhada leve", "03 - Agachamento",
    "04 - Flexão de braço", "05 - Abdominal", "06 - Prancha",
    "07 - Polichinelo", "08 - Afundo (avanço)", "09 - Ponte de glúteo",
    "10 - Elevação de pernas", "11 - Alongamento final", "12 - Respiração e relaxamento",
]


class ControleVideos:
    def __init__(self, videos=None):
        self.videos = list(videos or VIDEOS)
        self.assistidos = set()

    def marcar(self, numero):
        if not 1 <= numero <= len(self.videos):
            raise ValueError(f"Vídeo inválido: {numero} (use 1 a {len(self.videos)})")
        self.assistidos.add(numero)
        return self.videos[numero - 1]

    def desmarcar(self, numero):
        self.assistidos.discard(numero)

    def progresso(self):
        return len(self.assistidos) / len(self.videos) * 100

    def proximo(self):
        for i in range(1, len(self.videos) + 1):
            if i not in self.assistidos:
                return i, self.videos[i - 1]
        return None

    def listar(self):
        linhas = []
        for i, titulo in enumerate(self.videos, 1):
            marca = "✅" if i in self.assistidos else "⬜"
            linhas.append(f"{marca} {titulo}")
        return linhas


def demo():
    c = ControleVideos()
    for n in (1, 2, 3, 5):
        print("Assistido:", c.marcar(n))
    print()
    print("\n".join(c.listar()))
    print(f"\nProgresso: {len(c.assistidos)}/{len(c.videos)} vídeos ({c.progresso():.0f}%)")
    num, titulo = c.proximo()
    print(f"Próximo vídeo: {titulo}")


def teste():
    c = ControleVideos()
    assert c.progresso() == 0
    assert c.proximo()[0] == 1
    c.marcar(1); c.marcar(2)
    assert abs(c.progresso() - 2 / 12 * 100) < 0.01
    assert c.proximo()[0] == 3
    c.marcar(3)
    assert c.proximo()[0] == 4
    try:
        c.marcar(13); assert False, "devia dar erro"
    except ValueError:
        pass
    for n in range(1, 13):
        c.marcar(n)
    assert c.progresso() == 100
    assert c.proximo() is None
    print("OK - todos os testes passaram")


if __name__ == "__main__":
    teste() if "--teste" in sys.argv else demo()
