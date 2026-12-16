#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif com PIL, espelhando a UI escura real."""
import os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(__file__), "..")
L, A = 1200, 750
ACC = (250, 204, 21)
MOTIVO = "quadro"
TITULO = "ARA 182 · Eletricidade Segura"
SUB = "Circuitos básicos e prevenção de acidentes — entender antes de tocar"
PILLS = ['Iluminação', 'Tomadas', 'Chuveiro', 'Cozinha']
CARDS = [('Potência', '7.040 W', 'chuveiro 220 V · 32 A'), ('Carga do disjuntor', '80%', '32 A num disjuntor de 40 A'), ('Bitola educacional', '6 mm²', 'referência, não é projeto')]
RODAPE = "127.0.0.1:1820 · local e privado · nada sai da máquina"


def fonte(tam, negrito=False):
    nome = "DejaVuSans-Bold.ttf" if negrito else "DejaVuSans.ttf"
    caminho = "/usr/share/fonts/truetype/dejavu/" + nome
    if os.path.exists(caminho):
        return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def cena(t):
    img = Image.new("RGB", (L, A), (9, 12, 22))
    dr = ImageDraw.Draw(img, "RGBA")
    # brilho de fundo no acento
    for r in range(420, 0, -30):
        dr.ellipse([L - 260 - r, -r // 2, L - 260 + r, r], fill=ACC + (10,))
    if MOTIVO == "fita":
        dr.rounded_rectangle([40, 26, L - 40, 74], 12, fill=(245, 197, 66, 235))
        for i, x in enumerate(range(70, L - 60, 46)):
            h = 26 if i % 5 == 0 else 14
            dr.line([(x, 74), (x, 74 - h)], fill=(60, 45, 5), width=3)
            if i % 5 == 0:
                dr.text((x, 30), str(i), font=fonte(15, True), fill=(60, 45, 5), anchor="ma")
    elif MOTIVO == "estufa":
        for x in range(0, L, 150):
            dr.arc([x - 75, -160, x + 225, 240], 180, 360, fill=ACC + (70,), width=3)
        for x in range(75, L, 150):
            dr.line([(x, 40), (x, 150)], fill=ACC + (45,), width=2)
    elif MOTIVO == "quadro":
        for i, x in enumerate(range(60, L - 80, 92)):
            on = i % 3 != 2
            dr.rounded_rectangle([x, 30, x + 62, 96], 12, fill=(20, 26, 42, 255),
                                 outline=ACC + (255,) if on else (90, 100, 120, 255), width=3)
            dr.rounded_rectangle([x + 20, 44 if on else 62, x + 42, 68 if on else 86], 6,
                                 fill=ACC + (255,) if on else (110, 120, 140, 255))
    elif MOTIVO == "pegboard":
        for x in range(45, L - 30, 44):
            for y in range(35, 150, 44):
                dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(70, 58, 48, 255))
    y0 = 118
    dr.text((56, y0), TITULO, font=fonte(46, True), fill=(248, 250, 252))
    dr.text((58, y0 + 60), SUB, font=fonte(23), fill=(148, 163, 184))
    # pílulas
    x = 56
    for i, p in enumerate(PILLS):
        wdt = 34 + len(p) * 13
        ativo = i == int(t * len(PILLS)) % len(PILLS)
        dr.rounded_rectangle([x, y0 + 108, x + wdt, y0 + 156], 24,
                             fill=ACC + (255,) if ativo else (30, 38, 58, 220),
                             outline=ACC + (160,), width=2)
        dr.text((x + wdt // 2, y0 + 120), p, font=fonte(20, True),
                fill=(10, 12, 20) if ativo else (226, 232, 240), anchor="ma")
        x += wdt + 16
    # cartões de vidro
    cw = (L - 112 - 32) // 3
    for i, (rot, grande, sub) in enumerate(CARDS):
        cx = 56 + i * (cw + 16)
        cy = y0 + 196
        dr.rounded_rectangle([cx, cy, cx + cw, cy + 250], 26, fill=(255, 255, 255, 18),
                             outline=(255, 255, 255, 55), width=2)
        dr.rounded_rectangle([cx, cy, cx + cw, cy + 10], 5, fill=ACC + (255,))
        dr.text((cx + 28, cy + 34), rot.upper(), font=fonte(19, True), fill=ACC + (255,))
        dr.text((cx + 28, cy + 72), grande, font=fonte(64, True), fill=(248, 250, 252))
        dr.text((cx + 28, cy + 160), sub, font=fonte(21), fill=(148, 163, 184))
    # barra de progresso animada
    by = y0 + 486
    dr.rounded_rectangle([56, by, L - 56, by + 22], 11, fill=(30, 38, 58, 255))
    dr.rounded_rectangle([56, by, 56 + int((L - 112) * t), by + 22], 11, fill=ACC + (255,))
    dr.text((56, by + 40), RODAPE, font=fonte(20), fill=(100, 116, 139))
    return img


def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    cena(0.62).save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = [cena(i / 15) for i in range(16)]
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=120, loop=0)
    print("print.png e demo.gif gerados (1200x750, 16 quadros)")


if __name__ == "__main__":
    main()
