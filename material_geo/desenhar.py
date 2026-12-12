#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Desenhos em preto e branco para a revisão de Geografia do 6º ano."""

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONTB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def new(w, h):
    im = Image.new("RGB", (w, h), "white")
    return im, ImageDraw.Draw(im)


def save(im, name):
    path = f"/workspace/material_geo/{name}"
    im.save(path)
    print(path)


def esferas():
    im, d = new(1400, 520)
    boxes = [
        (40, 80, 320, 280, "Atmosfera", "ar e gases"),
        (380, 80, 660, 280, "Hidrosfera", "água"),
        (720, 80, 1000, 280, "Litosfera", "rochas e solo"),
        (1060, 80, 1360, 280, "Biosfera", "seres vivos"),
    ]
    for x1, y1, x2, y2, title, sub in boxes:
        d.rounded_rectangle((x1, y1, x2, y2), radius=16, outline="black", width=3)
        d.text(((x1 + x2) / 2, y1 + 70), title, font=font(28, True), fill="black", anchor="mm")
        d.text(((x1 + x2) / 2, y1 + 120), sub, font=font(22), fill="black", anchor="mm")
    d.line((320, 180, 380, 180), fill="black", width=3)
    d.line((660, 180, 720, 180), fill="black", width=3)
    d.line((1000, 180, 1060, 180), fill="black", width=3)
    d.text((700, 360), "As quatro esferas se encontram e se influenciam.", font=font(24), fill="black", anchor="mm")
    d.text((700, 410), "A biosfera depende do ar, da água, do solo e da luz do Sol.", font=font(22), fill="black", anchor="mm")
    d.text((700, 36), "Sistemas terrestres", font=font(30, True), fill="black", anchor="mm")
    save(im, "esferas.png")


def rosa():
    im, d = new(1400, 560)
    cx, cy = 360, 300
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), outline="black", width=3)
    d.line((cx, cy - 170, cx, cy + 170), fill="black", width=3)
    d.line((cx - 170, cy, cx + 170, cy), fill="black", width=3)
    d.polygon([(cx, cy - 168), (cx - 16, cy - 120), (cx + 16, cy - 120)], outline="black")
    labels = [("N", cx, cy - 200), ("S", cx, cy + 205), ("L", cx + 200, cy), ("O", cx - 200, cy)]
    for text, x, y in labels:
        d.text((x, y), text, font=font(32, True), fill="black", anchor="mm")
    d.text((cx + 120, cy - 120), "NE", font=font(20), fill="black", anchor="mm")
    d.text((cx - 120, cy - 120), "NO", font=font(20), fill="black", anchor="mm")
    d.text((cx + 120, cy + 120), "SE", font=font(20), fill="black", anchor="mm")
    d.text((cx - 120, cy + 120), "SO", font=font(20), fill="black", anchor="mm")
    notes = [
        "O Sol nasce no Leste. Esse é o nascente.",
        "O Sol se põe no Oeste, o poente.",
        "De frente para o nascente: Norte à esquerda,",
        "Sul à direita e Oeste atrás.",
        "Colaterais: NE, NO, SE e SO.",
    ]
    y = 120
    for line in notes:
        d.text((640, y), line, font=font(24), fill="black")
        y += 48
    d.text((700, 40), "Rosa dos ventos e pontos cardeais", font=font(30, True), fill="black", anchor="mm")
    save(im, "rosa.png")


def coordenadas():
    im, d = new(1400, 560)
    cx, cy, r = 340, 300, 180
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline="black", width=3)
    d.arc((cx - r, cy - 40, cx + r, cy + 40), 0, 360, fill="black", width=3)
    d.line((cx, cy - r, cx, cy + r), fill="black", width=3)
    d.text((cx + 150, cy - 8), "Equador", font=font(18), fill="black")
    d.text((cx + 8, cy - r + 8), "Greenwich", font=font(18), fill="black")
    d.text((cx, cy - r - 28), "N", font=font(22, True), fill="black", anchor="mm")
    d.text((cx, cy + r + 24), "S", font=font(22, True), fill="black", anchor="mm")
    lines = [
        "Paralelos: linhas leste-oeste.",
        "O principal paralelo é o Equador.",
        "Latitude: distância ao Equador,",
        "de 0° a 90°, Norte ou Sul.",
        "Meridianos: linhas norte-sul.",
        "O principal é o de Greenwich.",
        "Longitude: distância a Greenwich,",
        "de 0° a 180°, Leste ou Oeste.",
        "Latitude + longitude = coordenada.",
    ]
    y = 90
    for line in lines:
        d.text((640, y), line, font=font(24), fill="black")
        y += 46
    d.text((700, 36), "Latitude e longitude", font=font(30, True), fill="black", anchor="mm")
    save(im, "coordenadas.png")


def projecoes():
    im, d = new(1400, 520)
    # cylinder
    d.rectangle((80, 140, 300, 360), outline="black", width=3)
    d.ellipse((140, 190, 240, 310), outline="black", width=3)
    d.text((190, 400), "Cilíndrica", font=font(24, True), fill="black", anchor="mm")
    d.text((190, 438), "cilindro", font=font(20), fill="black", anchor="mm")
    # cone
    d.polygon([(560, 140), (430, 360), (690, 360)], outline="black")
    d.line((430, 360, 690, 360), fill="black", width=3)
    d.ellipse((500, 230, 620, 330), outline="black", width=3)
    d.text((560, 400), "Cônica", font=font(24, True), fill="black", anchor="mm")
    d.text((560, 438), "cone", font=font(20), fill="black", anchor="mm")
    # plane
    d.ellipse((980, 170, 1180, 330), outline="black", width=3)
    d.line((900, 340, 1260, 340), fill="black", width=4)
    d.text((1080, 400), "Plana ou azimutal", font=font(24, True), fill="black", anchor="mm")
    d.text((1080, 438), "plano", font=font(20), fill="black", anchor="mm")
    d.text((700, 40), "Três jeitos de passar o globo para o mapa", font=font(28, True), fill="black", anchor="mm")
    d.text((700, 490), "Toda projeção deforma alguma coisa: forma, área ou distância.", font=font(22), fill="black", anchor="mm")
    save(im, "projecoes.png")


def movimentos():
    im, d = new(1400, 540)
    d.ellipse((80, 160, 280, 360), outline="black", width=3)
    d.line((180, 140, 180, 380), fill="black", width=3)
    d.arc((110, 190, 250, 330), 200, 340, fill="black", width=3)
    d.text((180, 410), "Rotação", font=font(24, True), fill="black", anchor="mm")
    d.text((180, 448), "volta em si", font=font(20), fill="black", anchor="mm")
    d.ellipse((620, 230, 700, 310), outline="black", width=3)
    d.text((660, 270), "Sol", font=font(18, True), fill="black", anchor="mm")
    d.ellipse((500, 120, 820, 420), outline="black", width=3)
    d.ellipse((760, 230, 830, 300), outline="black", width=3)
    d.text((660, 460), "Translação: volta ao redor do Sol", font=font(22, True), fill="black", anchor="mm")
    notes = [
        "Rotação: cerca de 24 horas.",
        "Consequência: dia e noite.",
        "Translação: cerca de 365 dias",
        "e 6 horas. Marca o ano.",
        "O eixo é inclinado.",
        "Com a translação, isso",
        "produz as estações.",
    ]
    y = 120
    for line in notes:
        d.text((920, y), line, font=font(24), fill="black")
        y += 42
    d.text((700, 40), "Movimentos da Terra", font=font(30, True), fill="black", anchor="mm")
    save(im, "movimentos.png")


def perfil():
    im, d = new(1400, 500)
    d.line((80, 400, 1320, 400), fill="black", width=3)
    d.line((80, 80, 80, 400), fill="black", width=3)
    pts = [(80, 340), (220, 300), (360, 180), (500, 140), (680, 220), (860, 320), (1040, 280), (1200, 200), (1320, 240)]
    d.line(pts, fill="black", width=4)
    d.text((40, 90), "alto", font=font(18), fill="black")
    d.text((40, 370), "baixo", font=font(18), fill="black")
    d.text((700, 450), "distância  →", font=font(20), fill="black", anchor="mm")
    d.text((360, 150), "morro", font=font(20), fill="black", anchor="mm")
    d.text((860, 350), "vale", font=font(20), fill="black", anchor="mm")
    d.text((700, 36), "Perfil topográfico: o relevo visto de lado", font=font(28, True), fill="black", anchor="mm")
    save(im, "perfil.png")


if __name__ == "__main__":
    esferas()
    rosa()
    coordenadas()
    projecoes()
    movimentos()
    perfil()
