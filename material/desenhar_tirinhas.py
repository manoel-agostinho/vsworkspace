#!/usr/bin/env python3
"""Tirinhas didáticas originais para a revisão de Língua Portuguesa do 8º ano."""

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONTB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

INK = (28, 32, 38)
PAPER = (255, 252, 246)
PANEL = (255, 255, 255)
ACCENT = (184, 74, 42)
SKY = (232, 241, 248)
GROUND = (236, 230, 214)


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


def balloon(draw, box, text, tail=None):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=12, fill=(255, 255, 255), outline=INK, width=2)
    if tail:
        tx, ty = tail
        draw.polygon([(tx - 8, y2 - 1), (tx + 8, y2 - 1), (tx, y2 + 12)], fill=(255, 255, 255), outline=INK)
        draw.line([(tx - 7, y2), (tx + 7, y2)], fill=(255, 255, 255), width=2)
    fnt = font(16)
    lines = wrap(draw, text, fnt, x2 - x1 - 18)
    total = len(lines) * 19
    y = y1 + max(6, (y2 - y1 - total) / 2)
    for line in lines:
        tw = draw.textlength(line, font=fnt)
        draw.text((x1 + (x2 - x1 - tw) / 2, y), line, fill=INK, font=fnt)
        y += 19


def face(draw, cx, cy, mood="neutro", scale=1.0):
    r = int(22 * scale)
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline=INK, width=2, fill=(255, 236, 214))
    eye = max(2, int(3 * scale))
    draw.ellipse((cx - 8 * scale, cy - 4 * scale, cx - 8 * scale + eye, cy - 4 * scale + eye), fill=INK)
    draw.ellipse((cx + 6 * scale, cy - 4 * scale, cx + 6 * scale + eye, cy - 4 * scale + eye), fill=INK)
    if mood == "feliz":
        draw.arc((cx - 10, cy - 2, cx + 10, cy + 12), 20, 160, fill=INK, width=2)
    elif mood == "triste":
        draw.arc((cx - 10, cy + 4, cx + 10, cy + 16), 200, 340, fill=INK, width=2)
    elif mood == "surpreso":
        draw.ellipse((cx - 4, cy + 4, cx + 4, cy + 12), outline=INK, width=2)
    elif mood == "bravo":
        draw.line((cx - 12, cy - 10, cx - 4, cy - 6), fill=INK, width=2)
        draw.line((cx + 4, cy - 6, cx + 12, cy - 10), fill=INK, width=2)
        draw.line((cx - 8, cy + 10, cx + 8, cy + 8), fill=INK, width=2)
    elif mood == "cansado":
        draw.line((cx - 10, cy - 2, cx - 4, cy), fill=INK, width=2)
        draw.line((cx + 4, cy, cx + 10, cy - 2), fill=INK, width=2)
        draw.line((cx - 6, cy + 10, cx + 6, cy + 10), fill=INK, width=2)
    else:
        draw.line((cx - 7, cy + 8, cx + 7, cy + 8), fill=INK, width=2)


def person(draw, x, y, mood="neutro", arm="baixo"):
    face(draw, x, y, mood)
    draw.line((x, y + 22, x, y + 58), fill=INK, width=3)
    draw.line((x, y + 58, x - 14, y + 82), fill=INK, width=3)
    draw.line((x, y + 58, x + 14, y + 82), fill=INK, width=3)
    if arm == "alto":
        draw.line((x, y + 34, x - 22, y + 18), fill=INK, width=3)
        draw.line((x, y + 34, x + 22, y + 16), fill=INK, width=3)
    elif arm == "queda":
        draw.line((x, y + 36, x - 24, y + 50), fill=INK, width=3)
        draw.line((x, y + 36, x + 18, y + 22), fill=INK, width=3)
    else:
        draw.line((x, y + 34, x - 18, y + 50), fill=INK, width=3)
        draw.line((x, y + 34, x + 18, y + 50), fill=INK, width=3)


def panel_bg(draw, box, kind="sala"):
    x1, y1, x2, y2 = box
    fill = SKY if kind == "rua" else PAPER
    draw.rectangle(box, fill=fill, outline=INK, width=3)
    if kind in ("rua", "onibus", "chuva"):
        draw.rectangle((x1 + 2, y2 - 28, x2 - 2, y2 - 2), fill=GROUND)
    if kind == "chuva":
        for i in range(8):
            xx = x1 + 12 + i * 22
            draw.line((xx, y1 + 10, xx - 6, y1 + 28), fill=(70, 110, 150), width=2)
    if kind == "noite":
        draw.rectangle(box, fill=(36, 46, 72), outline=INK, width=3)
        draw.ellipse((x2 - 36, y1 + 10, x2 - 16, y1 + 30), fill=(250, 230, 140))


def make_strip(path, panels, title=None):
    n = len(panels)
    w, h = 360, 310
    gap = 12
    top = 32 if title else 10
    img = Image.new("RGB", (gap + n * (w + gap), top + h + 12), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    if title:
        draw.text((gap, 6), title, fill=ACCENT, font=font(14, True))
    for i, p in enumerate(panels):
        x = gap + i * (w + gap)
        y = top
        box = (x, y, x + w, y + h)
        panel_bg(draw, box, p.get("bg", "sala"))
        px = x + p.get("px", 170)
        py = y + p.get("py", 118)
        if p.get("person", True):
            person(draw, px, py, p.get("mood", "neutro"), p.get("arm", "baixo"))
        if p.get("prop") == "guarda-chuva":
            draw.arc((px - 28, py - 58, px + 28, py - 20), 200, 340, fill=INK, width=3)
            draw.line((px, py - 28, px, py + 10), fill=INK, width=2)
        if p.get("prop") == "livro":
            draw.rectangle((px + 16, py + 28, px + 42, py + 48), outline=INK, width=2, fill=(255, 255, 255))
        if p.get("prop") == "bolo":
            draw.rectangle((px + 18, py + 36, px + 58, py + 52), fill=(210, 140, 90), outline=INK)
            draw.rectangle((px + 22, py + 28, px + 54, py + 38), fill=(240, 210, 170), outline=INK)
        if p.get("prop") == "celular":
            draw.rounded_rectangle((px + 18, py + 30, px + 34, py + 54), radius=3, outline=INK, width=2, fill=(40, 40, 40))
        if p.get("prop") == "onibus":
            draw.rounded_rectangle((x + 150, y + 150, x + 260, y + 200), radius=6, fill=(196, 92, 48), outline=INK, width=2)
            draw.ellipse((x + 164, y + 188, x + 182, y + 206), fill=INK)
            draw.ellipse((x + 228, y + 188, x + 246, y + 206), fill=INK)
        if p.get("legenda"):
            draw.rectangle((x + 8, y + h - 28, x + w - 8, y + h - 8), fill=(255, 248, 230), outline=INK)
            draw.text((x + 14, y + h - 30), p["legenda"], fill=INK, font=font(15))
        if p.get("fala"):
            balloon(draw, (x + 12, y + 10, x + w - 12, y + 78), p["fala"], tail=(px, y + 78))
        if p.get("pensamento"):
            balloon(draw, (x + 16, y + 10, x + w - 16, y + 74), p["pensamento"], tail=(px - 6, y + 74))
    img.save(path, "PNG")
    return path


def gerar_todas(pasta):
    strips = {}

    strips["equilibrio"] = make_strip(
        f"{pasta}/equilibrio.png",
        [
            {"bg": "rua", "fala": "Sou um gênio do equilíbrio!", "mood": "feliz", "arm": "alto", "px": 140},
            {"bg": "rua", "fala": "Olhem só: um pé só!", "mood": "feliz", "arm": "alto", "px": 130},
            {"bg": "rua", "mood": "surpreso", "arm": "queda", "px": 150, "py": 96, "legenda": "Plaft!"},
        ],
    )

    strips["onibus"] = make_strip(
        f"{pasta}/onibus.png",
        [
            {"bg": "noite", "fala": "Acordo antes do sol. Mais um dia.", "mood": "cansado", "px": 90},
            {"bg": "onibus", "fala": "Dois ônibus. Sempre lotados.", "mood": "cansado", "px": 80, "prop": "onibus"},
            {"bg": "rua", "fala": "Mesmo assim, amanhã eu tento de novo.", "mood": "feliz", "px": 100},
        ],
    )

    strips["prova"] = make_strip(
        f"{pasta}/prova.png",
        [
            {"fala": "Vem jogar! A prova é moleza.", "mood": "feliz", "px": 80},
            {"fala": "Não posso. Amanhã tem prova.", "mood": "neutro", "px": 150, "prop": "livro"},
            {"legenda": "No dia seguinte...", "mood": "feliz", "px": 90, "prop": "livro"},
        ],
    )

    strips["chuva"] = make_strip(
        f"{pasta}/chuva.png",
        [
            {"bg": "chuva", "fala": "Hoje não vai chover.", "mood": "feliz", "px": 140},
            {"bg": "chuva", "mood": "surpreso", "px": 140, "prop": "guarda-chuva"},
            {"bg": "chuva", "fala": "Eu disse que o tempo estava firme...", "mood": "bravo", "px": 130},
        ],
    )

    strips["concentrado"] = make_strip(
        f"{pasta}/concentrado.png",
        [
            {"fala": "Estou superconcentrado nos estudos.", "mood": "feliz", "px": 90, "prop": "celular"},
            {"pensamento": "Só mais um vídeo...", "mood": "feliz", "px": 140, "prop": "celular"},
            {"legenda": "Duas horas depois.", "mood": "cansado", "px": 140, "prop": "celular"},
        ],
    )

    strips["dieta"] = make_strip(
        f"{pasta}/dieta.png",
        [
            {"fala": "Hoje eu começo a dieta!", "mood": "feliz", "arm": "alto", "px": 110},
            {"fala": "Só um pedacinho...", "mood": "neutro", "px": 100, "prop": "bolo"},
            {"mood": "triste", "px": 120, "prop": "bolo", "legenda": "O bolo acabou."},
        ],
    )

    strips["silencio"] = make_strip(
        f"{pasta}/silencio.png",
        [
            {"legenda": "Biblioteca — silêncio", "mood": "neutro", "px": 140},
            {"fala": "EU ENTENDI A MATÉRIA!", "mood": "feliz", "arm": "alto", "px": 140},
            {"mood": "surpreso", "px": 90, "legenda": "Todos olharam para ele."},
        ],
    )

    strips["atraso"] = make_strip(
        f"{pasta}/atraso.png",
        [
            {"bg": "rua", "fala": "O ônibus desta linha nunca atrasa.", "mood": "feliz", "px": 90},
            {"bg": "onibus", "mood": "surpreso", "arm": "alto", "px": 70, "prop": "onibus"},
            {"bg": "rua", "fala": "Nunca... até hoje.", "mood": "bravo", "px": 140},
        ],
    )

    strips["planta"] = make_strip(
        f"{pasta}/planta.png",
        [
            {"fala": "Eu cuido muito bem das plantas.", "mood": "feliz", "px": 100},
            {"mood": "feliz", "px": 90, "legenda": "Rega todos os dias."},
            {"mood": "surpreso", "px": 120, "legenda": "A planta era de plástico."},
        ],
    )

    strips["facil"] = make_strip(
        f"{pasta}/facil.png",
        [
            {"fala": "A prova foi facílima!", "mood": "feliz", "arm": "alto", "px": 120},
            {"mood": "neutro", "px": 140, "prop": "livro", "legenda": "Entrega a folha."},
            {"fala": "Como assim, nota 3?", "mood": "triste", "px": 140},
        ],
    )

    strips["biblioteca_grupo"] = make_strip(
        f"{pasta}/grupo.png",
        [
            {"fala": "O trabalho é em grupo, combinado?", "mood": "feliz", "px": 80},
            {"fala": "Claro! Eu faço a capa.", "mood": "feliz", "px": 160},
            {"legenda": "No dia da entrega, só a capa ficou pronta.", "mood": "triste", "px": 140},
        ],
    )

    strips["reciclagem"] = make_strip(
        f"{pasta}/reciclagem.png",
        [
            {"bg": "rua", "fala": "Eu separo todo o lixo!", "mood": "feliz", "arm": "alto", "px": 110},
            {"bg": "rua", "mood": "neutro", "px": 90, "legenda": "Joga a lata no chão."},
            {"bg": "rua", "mood": "bravo", "px": 180, "legenda": "Uma senhora recolhe a lata."},
        ],
    )

    return strips


if __name__ == "__main__":
    gerar_todas("/workspace/material/tirinhas")
    print("tirinhas ok")
