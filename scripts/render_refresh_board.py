from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets/images/moru-key-visual.png"
OUT = ROOT / "assets/images/moru-refresh-board.png"
FONT_BOLD = Path.home() / "Library/Fonts/LINESeedKR-Bd.otf"
FONT_REG = Path.home() / "Library/Fonts/LINESeedKR-Rg.otf"

W, H = 1600, 1000
INK: tuple[int, int, int] = (12, 13, 15)
PAPER: tuple[int, int, int] = (245, 241, 229)
GOLD: tuple[int, int, int] = (245, 184, 42)
MUTED: tuple[int, int, int] = (153, 151, 143)


def f(size, bold=True):
    return ImageFont.truetype(str(FONT_BOLD if bold else FONT_REG), size)


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def fit_text(draw, xy, text, max_width, size, fill, anchor="la", bold=True):
    font = f(size, bold)
    while size > 18:
        font = f(size, bold)
        if draw.textbbox((0, 0), text, font=font)[2] <= max_width:
            break
        size -= 2
    draw.text(xy, text, font=font, fill=fill, anchor=anchor)


def main():
    board = Image.new("RGB", (W, H), INK)  # type: ignore[arg-type]
    d = ImageDraw.Draw(board)

    # Ambient glow
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((950, -240, 1750, 560), fill=(210, 146, 20, 75))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    board = Image.alpha_composite(board.convert("RGBA"), glow)
    d = ImageDraw.Draw(board)

    d.text((72, 56), "MOBILE SALES MATERIAL REFRESH", font=f(22), fill=GOLD)
    d.text((72, 100), "같은 제품, 다른 판매 흐름", font=f(58), fill=PAPER)
    d.text((1528, 113), "FICTIONAL BRAND · MORU", font=f(18, False), fill=MUTED, anchor="ra")

    top, bottom = 196, 882
    left = (72, top, 575, bottom)
    right = (635, top, 1528, bottom)

    # BEFORE
    rounded(d, left, 24, (235, 235, 232), (255, 255, 255, 28), 1)
    d.text((102, top + 42), "BEFORE", font=f(20), fill=(103, 104, 105))
    d.text((102, top + 85), "MORU 유자 탄산음료", font=f(31), fill=(35, 36, 37))
    d.text((102, top + 132), "2,900원", font=f(24), fill=(35, 36, 37))

    src = Image.open(SRC).convert("RGB")
    crop = src.crop((195, 360, 885, 1510)).resize((270, 450), Image.Resampling.LANCZOS)
    board.paste(crop, (187, top + 165))

    for i, width in enumerate((370, 325, 395)):
        rounded(d, (102, top + 485 + i * 32, 102 + width, top + 501 + i * 32), 7, (193, 194, 193))
    rounded(d, (102, bottom - 76, 545, bottom - 24), 8, (54, 55, 57))
    d.text((323, bottom - 50), "구매하기", font=f(21), fill=(250, 250, 248), anchor="mm")

    # Divider arrow
    rounded(d, (592, 486, 618, 512), 13, GOLD)
    d.polygon([(607, 479), (628, 499), (607, 520)], fill=GOLD)

    # AFTER
    rounded(d, right, 24, (22, 23, 23), (245, 184, 42, 120), 2)
    d.text((672, top + 42), "AFTER · 72H REFRESH", font=f(20), fill=GOLD)
    d.text((672, top + 100), "유자 한 알의 향을,", font=f(40), fill=PAPER)
    d.text((672, top + 150), "더 가볍게 톡.", font=f(40), fill=GOLD)
    d.text((672, top + 205), "첫 화면에서 맛과 사용 장면이 바로 이어지도록 재설계", font=f(18, False), fill=MUTED)

    hero = src.crop((160, 430, 940, 1550)).resize((350, 503), Image.Resampling.LANCZOS)
    board.paste(hero, (1145, top + 132))

    benefits = [
        ("01", "유자 향", "첫 모금부터 또렷하게"),
        ("02", "산뜻한 탄산", "식사와 함께 가볍게"),
        ("03", "깔끔한 마무리", "냉장고 속 데일리 한 캔"),
    ]
    y = top + 260
    for num, title, desc in benefits:
        rounded(d, (672, y, 1095, y + 80), 14, (40, 41, 40), (255, 255, 255, 20), 1)
        d.text((696, y + 20), num, font=f(16), fill=GOLD)
        d.text((751, y + 20), title, font=f(22), fill=PAPER)
        d.text((751, y + 51), desc, font=f(15, False), fill=MUTED)
        y += 92

    d.text((672, bottom - 139), "CHANNEL THUMBNAILS", font=f(16), fill=GOLD)
    labels = ["향", "탄산", "마무리", "식사", "데일리"]
    for i, label in enumerate(labels):
        x = 672 + i * 128
        fill = GOLD if i in (0, 3) else PAPER
        text_fill = INK
        rounded(d, (x, bottom - 112, x + 110, bottom - 28), 12, fill)
        d.text((x + 55, bottom - 78), label, font=f(22), fill=text_fill, anchor="mm")
        d.text((x + 55, bottom - 50), f"0{i+1}", font=f(13), fill=(67, 67, 62), anchor="mm")

    d.text((72, 936), "제품 형태·색상·용량은 실제 자료를 기준으로 유지합니다.", font=f(18, False), fill=MUTED)
    d.text((1528, 936), "진단 1장 · 연출컷 3장 · 썸네일 5종 · 상세페이지 · 숏폼", font=f(18), fill=PAPER, anchor="ra")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    board.convert("RGB").save(OUT, optimize=True)
    print(OUT)


if __name__ == "__main__":
    main()
