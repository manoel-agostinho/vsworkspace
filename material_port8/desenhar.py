#!/usr/bin/env python3
"""Tirinhas em preto e branco para a revisão de Português do 8º ano."""

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONTB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
OUT = "/workspace/material_port8"
INK = (0, 0, 0)
PAPER = (255, 255, 255)


def font(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def balloon(draw, box, text):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=10, fill=PAPER, outline=INK, width=2)
    tx = (x1 + x2) // 2
    draw.polygon([(tx - 7, y2 - 1), (tx + 7, y2 - 1), (tx, y2 + 12)], fill=PAPER, outline=INK)
    draw.line([(tx - 6, y2), (tx + 6, y2)], fill=PAPER, width=2)
    fnt = font(15)
    lines = wrap(draw, text, fnt, x2 - x1 - 16)
    total = len(lines) * 18
    y = y1 + max(5, (y2 - y1 - total) / 2)
    for line in lines:
        tw = draw.textlength(line, font=fnt)
        draw.text((x1 + (x2 - x1 - tw) / 2, y), line, fill=INK, font=fnt)
        y += 18


def face(draw, cx, cy, mood="neutro"):
    draw.ellipse((cx - 20, cy - 20, cx + 20, cy + 20), outline=INK, width=2, fill=PAPER)
    draw.ellipse((cx - 9, cy - 6, cx - 5, cy - 2), fill=INK)
    draw.ellipse((cx + 5, cy - 6, cx + 9, cy - 2), fill=INK)
    if mood == "feliz":
        draw.arc((cx - 10, cy - 2, cx + 10, cy + 12), 20, 160, fill=INK, width=2)
    elif mood == "surpreso":
        draw.ellipse((cx - 4, cy + 4, cx + 4, cy + 12), outline=INK, width=2)
    elif mood == "nervoso":
        draw.arc((cx - 10, cy + 6, cx + 10, cy + 16), 200, 340, fill=INK, width=2)
        draw.line((cx - 12, cy - 12, cx - 4, cy - 8), fill=INK, width=2)
        draw.line((cx + 4, cy - 8, cx + 12, cy - 12), fill=INK, width=2)
    elif mood == "cansado":
        draw.line((cx - 10, cy - 2, cx - 4, cy), fill=INK, width=2)
        draw.line((cx + 4, cy, cx + 10, cy - 2), fill=INK, width=2)
        draw.line((cx - 6, cy + 10, cx + 6, cy + 10), fill=INK, width=2)
    else:
        draw.line((cx - 7, cy + 8, cx + 7, cy + 8), fill=INK, width=2)


def person(draw, x, y, mood="neutro", pose="pe"):
    face(draw, x, y, mood)
    if pose == "pe":
        draw.line((x, y + 20, x, y + 62), fill=INK, width=3)
        draw.line((x, y + 32, x - 18, y + 48), fill=INK, width=3)
        draw.line((x, y + 32, x + 18, y + 48), fill=INK, width=3)
        draw.line((x, y + 62, x - 12, y + 86), fill=INK, width=3)
        draw.line((x, y + 62, x + 12, y + 86), fill=INK, width=3)
    elif pose == "um_pe":
        draw.line((x, y + 20, x, y + 58), fill=INK, width=3)
        draw.line((x, y + 30, x - 22, y + 18), fill=INK, width=3)
        draw.line((x, y + 30, x + 22, y + 18), fill=INK, width=3)
        draw.line((x, y + 58, x, y + 86), fill=INK, width=3)
        draw.line((x, y + 50, x + 16, y + 42), fill=INK, width=3)
    elif pose == "caido":
        draw.line((x - 8, y + 18, x + 28, y + 46), fill=INK, width=3)
        draw.line((x + 10, y + 30, x - 6, y + 52), fill=INK, width=3)
        draw.line((x + 18, y + 38, x + 36, y + 28), fill=INK, width=3)
        draw.line((x + 28, y + 46, x + 18, y + 70), fill=INK, width=3)
        draw.line((x + 28, y + 46, x + 42, y + 62), fill=INK, width=3)
    elif pose == "correndo":
        draw.line((x, y + 20, x + 8, y + 58), fill=INK, width=3)
        draw.line((x + 4, y + 32, x - 16, y + 28), fill=INK, width=3)
        draw.line((x + 4, y + 32, x + 22, y + 44), fill=INK, width=3)
        draw.line((x + 8, y + 58, x - 10, y + 84), fill=INK, width=3)
        draw.line((x + 8, y + 58, x + 24, y + 78), fill=INK, width=3)


def strip(path, panels):
    w, h = 1140, 430
    img = Image.new("RGB", (w, h), PAPER)
    draw = ImageDraw.Draw(img)
    draw.rectangle((8, 8, w - 8, h - 8), outline=INK, width=2)
    gap = 12
    pw = (w - 40 - 2 * gap) // 3
    for i, panel in enumerate(panels):
        x = 16 + i * (pw + gap)
        draw.rectangle((x, 16, x + pw, h - 36), outline=INK, width=2)
        if panel.get("cena"):
            panel["cena"](draw, x, pw)
        if panel.get("fala"):
            balloon(draw, (x + 16, 28, x + pw - 16, 108), panel["fala"])
        if panel.get("legenda"):
            fnt = font(14, bold=True)
            tw = draw.textlength(panel["legenda"], font=fnt)
            draw.text((x + (pw - tw) / 2, h - 28), panel["legenda"], fill=INK, font=fnt)
    img.save(path)


def cena_equilibrio(etapa):
    def draw_cena(draw, x, pw):
        cx = x + pw // 2
        if etapa == 1:
            person(draw, cx, 210, "feliz", "pe")
            draw.line((x + 30, 300, x + pw - 30, 300), fill=INK, width=2)
        elif etapa == 2:
            person(draw, cx, 200, "feliz", "um_pe")
            draw.line((x + 40, 292, x + pw - 40, 292), fill=INK, width=3)
        else:
            person(draw, cx - 10, 230, "surpreso", "caido")
            draw.line((x + 24, 310, x + pw - 24, 310), fill=INK, width=2)
    return draw_cena


def cena_atraso(etapa):
    def draw_cena(draw, x, pw):
        cx = x + pw // 2
        if etapa == 1:
            person(draw, cx - 20, 200, "feliz", "pe")
            draw.rectangle((cx + 40, 170, cx + 110, 230), outline=INK, width=2)
            draw.text((cx + 52, 188), "7:00", fill=INK, font=font(16, bold=True))
        elif etapa == 2:
            person(draw, cx, 205, "cansado", "correndo")
            draw.text((cx - 40, 300), "correndo", fill=INK, font=font(14))
        else:
            person(draw, cx - 30, 210, "nervoso", "pe")
            draw.rectangle((cx + 36, 168, cx + 112, 228), outline=INK, width=2)
            draw.text((cx + 46, 186), "8:40", fill=INK, font=font(16, bold=True))
            draw.text((x + 24, 300), "aula já começou", fill=INK, font=font(13))
    return draw_cena


def cena_silencio(etapa):
    def draw_cena(draw, x, pw):
        cx = x + pw // 2
        draw.rectangle((x + 40, 150, x + pw - 40, 188), outline=INK, width=2)
        draw.text((x + 70, 158), "SILÊNCIO", fill=INK, font=font(16, bold=True))
        if etapa < 3:
            person(draw, cx, 250, "neutro", "pe")
        else:
            person(draw, cx, 250, "feliz", "pe")
            draw.line((cx + 24, 240, cx + 48, 220), fill=INK, width=2)
            draw.line((cx + 48, 220, cx + 62, 236), fill=INK, width=2)
    return draw_cena


def cena_chuva(etapa):
    def draw_cena(draw, x, pw):
        cx = x + pw // 2
        draw.ellipse((x + pw - 70, 140, x + pw - 28, 182), outline=INK, width=2)
        if etapa == 1:
            person(draw, cx, 230, "feliz", "pe")
            draw.text((x + 28, 150), "céu limpo", fill=INK, font=font(13))
        elif etapa == 2:
            person(draw, cx, 230, "surpreso", "pe")
            for i in range(5):
                draw.line((x + 50 + i * 40, 140, x + 40 + i * 40, 190), fill=INK, width=2)
        else:
            person(draw, cx, 240, "nervoso", "pe")
            for i in range(7):
                draw.line((x + 36 + i * 36, 136, x + 24 + i * 36, 200), fill=INK, width=2)
            draw.arc((cx - 28, 300, cx + 28, 322), 0, 180, fill=INK, width=2)
    return draw_cena


def main():
    strip(f"{OUT}/equilibrio.png", [
        {"fala": "Sou um gênio do equilíbrio!", "cena": cena_equilibrio(1)},
        {"fala": "Olhem só!", "cena": cena_equilibrio(2)},
        {"fala": "Ups...", "cena": cena_equilibrio(3), "legenda": "Figura 1"},
    ])
    strip(f"{OUT}/atraso.png", [
        {"fala": "Eu nunca me atraso.", "cena": cena_atraso(1)},
        {"fala": "Ainda dá tempo.", "cena": cena_atraso(2)},
        {"fala": "Cheguei!", "cena": cena_atraso(3), "legenda": "Figura 2"},
    ])
    strip(f"{OUT}/silencio.png", [
        {"fala": "Aqui dá para ler em paz.", "cena": cena_silencio(1)},
        {"fala": "Ninguém faz barulho.", "cena": cena_silencio(2)},
        {"fala": "QUE SILÊNCIO BOM!", "cena": cena_silencio(3), "legenda": "Figura 3"},
    ])
    strip(f"{OUT}/chuva.png", [
        {"fala": "Hoje vai fazer um sol enorme.", "cena": cena_chuva(1)},
        {"fala": "Ué...", "cena": cena_chuva(2)},
        {"fala": "Cadê o sol?", "cena": cena_chuva(3), "legenda": "Figura 4"},
    ])
    print("tirinhas")


if __name__ == "__main__":
    main()
