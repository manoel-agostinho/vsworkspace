#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Desenha um diálogo escolar para o capítulo de pontuação."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1400, 520
img = Image.new("RGB", (W, H), "white")
draw = ImageDraw.Draw(img)
bold = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 32)
font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 30)
small = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 22)

draw.rounded_rectangle((20, 20, W - 20, H - 20), radius=18, outline="black", width=2)
draw.text((48, 40), "Pontuação no diálogo", font=bold, fill="black")

def person(x, y):
    draw.ellipse((x, y, x + 70, y + 70), fill="white", outline="black", width=2)
    draw.rounded_rectangle((x + 12, y + 74, x + 58, y + 150), radius=8, fill="white", outline="black", width=2)

person(60, 130)
person(60, 320)
draw.text((48, 286), "Professora", font=small, fill="black")
draw.text((78, 478), "Caio", font=small, fill="black")

def balloon(box, text):
    draw.rounded_rectangle(box, radius=16, fill="white", outline="black", width=2)
    draw.polygon([(box[0], box[1] + 28), (box[0] - 18, box[1] + 40), (box[0], box[1] + 52)], fill="white", outline="black")
    draw.line([(box[0], box[1] + 30), (box[0], box[1] + 50)], fill="white", width=3)
    draw.text((box[0] + 22, box[1] + 22), text, font=font, fill="black")

balloon((190, 120, 760, 200), "A professora disse:")
balloon((190, 220, 1040, 300), "— Abram o caderno, turma!")
balloon((190, 340, 1180, 430), "— Já abrimos — respondeu Caio.")
img.save("/workspace/material6/dialogo_pontuacao.png")
print("saved")
