#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""니하오유학 홈페이지 — OG 썸네일(1200x630)과 로고(512x512) 생성.

사용법: python3 tools/make_og_image.py
결과: assets/og-default.png, assets/logo-512.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY = (13, 34, 64)
GOLD = (184, 142, 61)
IVORY = (250, 248, 244)
INK = (23, 32, 46)
MUTED = (108, 117, 131)
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"


def font(size):
    return ImageFont.truetype(FONT, size)


def make_og():
    src = Image.open(os.path.join(ROOT, "assets", "hero-banner.png")).convert("RGB")
    W, H = 1200, 630
    # 배너에서 1200:630 비율로 잘라 낸다(왼쪽 위 여백 + 오른쪽 문).
    ch = int(round(src.width * H / W))
    top = 0
    crop = src.crop((0, top, src.width, min(top + ch, src.height)))
    crop = crop.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(crop)
    # 왼쪽 상단 여백에 브랜드 글자
    d.text((84, 78), "니하오유학", font=font(84), fill=NAVY, stroke_width=1, stroke_fill=NAVY)
    d.rectangle((88, 206, 268, 212), fill=GOLD)
    d.text((88, 232), "1999년부터 베이징 현지에서", font=font(33), fill=MUTED)
    d.text((88, 278), "중국 대학 입학요강 · 마감일 · 장학금 정리", font=font(33), fill=MUTED)
    # 하단 주소 띠
    d.text((88, 560), "nihaouhak.com  ·  부산시 남구 수영로 312  ·  010-3019-6990",
           font=font(26), fill=(255, 255, 255) if crop.getpixel((100, 580))[0] < 120 else MUTED)
    out = os.path.join(ROOT, "assets", "og-default.jpg")
    crop.save(out, quality=88, optimize=True, progressive=True)
    print("saved", out, crop.size)


def make_logo():
    S = 512
    img = Image.new("RGB", (S, S), NAVY)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((24, 24, S - 24, S - 24), radius=56, outline=GOLD, width=6)
    f_big, f_small = font(190), font(52)
    t = "你好"
    w = d.textlength(t, font=f_big)
    d.text(((S - w) / 2, 96), t, font=f_big, fill=GOLD)
    t2 = "니하오유학"
    w2 = d.textlength(t2, font=f_small)
    d.text(((S - w2) / 2, 330), t2, font=f_small, fill=IVORY)
    t3 = "SINCE 1999"
    f3 = font(28)
    w3 = d.textlength(t3, font=f3)
    d.text(((S - w3) / 2, 404), t3, font=f3, fill=(217, 188, 131))
    out = os.path.join(ROOT, "assets", "logo-512.png")
    img.save(out, optimize=True)
    print("saved", out, img.size)


if __name__ == "__main__":
    make_og()
    make_logo()
