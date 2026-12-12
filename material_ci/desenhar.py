#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Desenhos em preto e branco para a revisão de Ciências do 6º ano."""

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONTB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def new(w, h):
    im = Image.new("RGB", (w, h), "white")
    return im, ImageDraw.Draw(im)


def save(im, name):
    path = f"/workspace/material_ci/{name}"
    im.save(path)
    print(path)


def gnomon():
    im, d = new(1400, 520)
    d.text((700, 36), "Sombra do gnômon ao longo do dia", font=font(28, True), fill="black", anchor="mm")
    positions = [(180, "Manhã", 70), (520, "Perto do meio-dia", 28), (860, "Tarde", 70)]
    for x, label, length in positions:
        d.line((x, 360, x, 180), fill="black", width=4)
        if label == "Manhã":
            d.line((x, 360, x - length * 2, 360), fill="black", width=5)
        elif label == "Tarde":
            d.line((x, 360, x + length * 2, 360), fill="black", width=5)
        else:
            d.line((x, 360, x + 20, 360), fill="black", width=5)
        d.text((x, 410), label, font=font(22), fill="black", anchor="mm")
    d.text((700, 470), "A sombra muda de tamanho e de direção porque a Terra gira.", font=font(22), fill="black", anchor="mm")
    save(im, "gnomon.png")


def rochas():
    im, d = new(1400, 480)
    d.text((700, 36), "Três tipos de rocha", font=font(28, True), fill="black", anchor="mm")
    boxes = [
        (60, "Ígnea ou magmática", "magma esfriado", "granito, basalto"),
        (500, "Sedimentar", "sedimentos compactados", "arenito, calcário"),
        (940, "Metamórfica", "calor e pressão", "mármore, gnaisse"),
    ]
    for x, title, line1, line2 in boxes:
        d.rounded_rectangle((x, 90, x + 400, 300), radius=14, outline="black", width=3)
        d.text((x + 200, 140), title, font=font(24, True), fill="black", anchor="mm")
        d.text((x + 200, 190), line1, font=font(20), fill="black", anchor="mm")
        d.text((x + 200, 240), line2, font=font(20), fill="black", anchor="mm")
    d.text((700, 370), "Fósseis aparecem com mais frequência em rochas sedimentares.", font=font(22), fill="black", anchor="mm")
    d.text((700, 420), "As camadas de baixo costumam ser mais antigas.", font=font(22), fill="black", anchor="mm")
    save(im, "rochas.png")


def niveis():
    im, d = new(1400, 420)
    d.text((700, 36), "Níveis de organização", font=font(28, True), fill="black", anchor="mm")
    labels = ["Célula", "Tecido", "Órgão", "Sistema", "Organismo"]
    for i, label in enumerate(labels):
        x = 40 + i * 270
        d.rounded_rectangle((x, 140, x + 220, 250), radius=12, outline="black", width=3)
        d.text((x + 110, 195), label, font=font(24, True), fill="black", anchor="mm")
        if i < 4:
            d.line((x + 220, 195, x + 270, 195), fill="black", width=3)
    d.text((700, 330), "Cada nível é formado pelo nível anterior.", font=font(22), fill="black", anchor="mm")
    d.text((700, 370), "Os sistemas trabalham juntos no organismo.", font=font(22), fill="black", anchor="mm")
    save(im, "niveis.png")


def digestao():
    im, d = new(1400, 360)
    d.text((700, 32), "Caminho do alimento", font=font(28, True), fill="black", anchor="mm")
    labels = ["Boca", "Esôfago", "Estômago", "Intestino\ndelgado", "Intestino\ngrosso"]
    for i, label in enumerate(labels):
        x = 40 + i * 270
        d.rounded_rectangle((x, 110, x + 220, 230), radius=12, outline="black", width=3)
        d.multiline_text((x + 110, 170), label, font=font(22, True), fill="black", anchor="mm", align="center")
        if i < 4:
            d.line((x + 220, 170, x + 270, 170), fill="black", width=3)
    d.text((700, 300), "A maior parte dos nutrientes é absorvida no intestino delgado.", font=font(22), fill="black", anchor="mm")
    save(im, "digestao.png")


if __name__ == "__main__":
    gnomon()
    rochas()
    niveis()
    digestao()
