#!/usr/bin/env python3
from __future__ import annotations

import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "video" / "moru-demo.mp4"
POSTER = ROOT / "assets" / "images" / "moru-poster.jpg"
STILL = ROOT / "assets" / "images" / "moru-key-visual.png"
W, H, FPS, DURATION = 1080, 1920, 30, 12
BOLD = "/Users/stpd_fx/Library/Fonts/LINESeedKR-Bd.otf"
REGULAR = "/Users/stpd_fx/Library/Fonts/LINESeedKR-Rg.otf"


def font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(BOLD if bold else REGULAR, size)


def ease(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def fade(t: float, start: float, end: float, edge: float = 0.35) -> float:
    if t < start or t > end:
        return 0.0
    return min(1.0, (t - start) / edge, (end - t) / edge)


def gradient(top=(10, 11, 13), bottom=(28, 24, 14)) -> Image.Image:
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        p = y / (H - 1)
        r = int(top[0] * (1 - p) + bottom[0] * p)
        g = int(top[1] * (1 - p) + bottom[1] * p)
        b = int(top[2] * (1 - p) + bottom[2] * p)
        for x in range(W):
            px[x, y] = (r, g, b)
    return img


def alpha_text(base: Image.Image, xy, text: str, fnt, fill, alpha: float, anchor="mm", spacing=10):
    if alpha <= 0:
        return
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rgba = (*fill[:3], int(255 * alpha))
    d.multiline_text(xy, text, font=fnt, fill=rgba, anchor=anchor, align="center", spacing=spacing)
    base.alpha_composite(layer)


def citrus(layer: Image.Image, cx: int, cy: int, radius: int, alpha=255):
    d = ImageDraw.Draw(layer)
    d.ellipse((cx-radius, cy-radius, cx+radius, cy+radius), fill=(224, 166, 29, alpha))
    d.ellipse((cx-radius+10, cy-radius+10, cx+radius-10, cy+radius-10), fill=(247, 201, 61, alpha), outline=(255, 229, 139, alpha), width=5)
    for i in range(8):
        a = math.tau * i / 8
        x = cx + int(math.cos(a) * radius * 0.72)
        y = cy + int(math.sin(a) * radius * 0.72)
        d.line((cx, cy, x, y), fill=(255, 238, 158, alpha), width=4)
    d.ellipse((cx-9, cy-9, cx+9, cy+9), fill=(255, 241, 177, alpha))


def product_layer(scale=1.0, y_shift=0, alpha=255) -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cw, ch = int(440 * scale), int(850 * scale)
    x0, y0 = (W - cw) // 2, int(555 + y_shift)
    x1, y1 = x0 + cw, y0 + ch
    # Ground shadow
    d.ellipse((x0-95, y1-20, x1+95, y1+80), fill=(0, 0, 0, int(alpha * 0.42)))
    # Can body and edges
    d.rounded_rectangle((x0, y0, x1, y1), radius=int(92*scale), fill=(239, 234, 218, alpha), outline=(255, 252, 240, alpha), width=max(2, int(5*scale)))
    d.rounded_rectangle((x0+22, y0+26, x0+65, y1-28), radius=18, fill=(255, 255, 249, int(alpha*0.55)))
    d.rounded_rectangle((x1-56, y0+30, x1-26, y1-32), radius=14, fill=(171, 154, 116, int(alpha*0.18)))
    d.ellipse((x0+10, y0-12, x1-10, y0+72), fill=(213, 207, 190, alpha), outline=(255, 253, 245, alpha), width=5)
    d.ellipse((x0+58, y0+12, x1-58, y0+50), fill=(164, 158, 143, alpha))
    # Label
    cy = y0 + int(ch * 0.50)
    d.text((W//2, cy-52), "MORU", font=font(max(36, int(104*scale))), fill=(18, 19, 20, alpha), anchor="mm")
    d.text((W//2, cy+52), "YUZU  SPARKLING", font=font(max(15, int(30*scale)), False), fill=(69, 67, 60, alpha), anchor="mm")
    d.line((x0+95, cy+106, x1-95, cy+106), fill=(210, 162, 38, alpha), width=max(2, int(4*scale)))
    # Condensation
    for i in range(22):
        px = x0 + 60 + ((i * 83) % max(80, cw-120))
        py = y0 + 105 + ((i * 137) % max(120, ch-190))
        r = 3 + (i % 3)
        d.ellipse((px-r, py-r, px+r, py+r), fill=(255, 255, 255, int(alpha*0.48)))
    return layer


def card(layer, box, kicker, title, num, alpha):
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=36, fill=(245, 241, 229, int(250*alpha)), outline=(255,255,255,int(120*alpha)), width=2)
    d.text((x0+36, y0+34), num, font=font(27), fill=(180, 126, 25, int(255*alpha)))
    d.text((x0+36, y0+86), kicker, font=font(23, False), fill=(102, 96, 81, int(255*alpha)))
    d.text((x0+36, y0+130), title, font=font(41), fill=(19, 20, 22, int(255*alpha)))


def frame_at(t: float) -> Image.Image:
    base = gradient().convert("RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-180, 960, 620, 1760), fill=(212, 151, 35, 54))
    gd.ellipse((660, 180, 1260, 780), fill=(102, 126, 99, 32))
    glow = glow.filter(ImageFilter.GaussianBlur(85))
    base.alpha_composite(glow)

    # Scene 1: pain/hook
    a1 = fade(t, 0.0, 2.55)
    if a1:
        alpha_text(base, (540, 690), "제품은 좋은데", font(72), (246, 242, 231), a1)
        alpha_text(base, (540, 815), "판매소재가 낡았다면?", font(82), (246, 185, 46), a1)
        alpha_text(base, (540, 1010), "한 SKU의 첫 화면부터 다시 설계합니다", font(34, False), (191, 188, 177), a1)
        d = ImageDraw.Draw(base)
        p = ease(min(1, t/1.7))
        d.rounded_rectangle((170, 1120, 170+int(740*p), 1134), radius=7, fill=(232, 176, 44, int(255*a1)))

    # Scene 2: product materials -> refreshed assets
    a2 = fade(t, 2.2, 6.35)
    if a2:
        z = 0.86 + 0.08 * ease((t-2.2)/2.3)
        prod = product_layer(z, y_shift=int(25*math.sin(t*1.5)), alpha=int(255*a2))
        citrus(prod, 244, 1400, 118, int(250*a2))
        citrus(prod, 842, 1325, 88, int(235*a2))
        prod = prod.filter(ImageFilter.GaussianBlur(0.15))
        base.alpha_composite(prod)
        alpha_text(base, (540, 250), "상품 링크와 원본 사진 5장", font(58), (247, 243, 230), a2)
        alpha_text(base, (540, 345), "촬영 · 출장 · 계정 로그인 없이", font(34, False), (220, 177, 57), a2)
        alpha_text(base, (540, 1640), "판매에 필요한 소재를 한 번에 리프레시", font(34, False), (220, 217, 205), a2)

    # Scene 3: full-SKU refresh pack
    a3 = fade(t, 6.0, 9.65)
    if a3:
        alpha_text(base, (540, 260), "한 SKU, 판매소재 전체 교체", font(62), (247, 243, 231), a3)
        layer = Image.new("RGBA", (W, H), (0,0,0,0))
        cards = [
            ((90, 475, 990, 720), "IMAGE", "연출컷 3장 · 썸네일 5종", "01"),
            ((90, 760, 990, 1005), "PAGE", "모바일 상세페이지 1본", "02"),
            ((90, 1045, 990, 1290), "VIDEO", "15초 숏폼 · 카피 3안", "03"),
        ]
        for i, (box, k, title, num) in enumerate(cards):
            local = max(0, min(1, (t - 6.15 - i*0.18)/0.45)) * a3
            card(layer, box, k, title, num, local)
        base.alpha_composite(layer)
        alpha_text(base, (540, 1495), "1페이지 진단 · 수정 1회까지 포함", font(32, False), (198, 194, 181), a3)

    # Scene 4: offer + brand
    a4 = fade(t, 9.35, 12.0, edge=0.35)
    if a4:
        alpha_text(base, (540, 450), "72시간 안에", font(72), (244, 240, 228), a4)
        alpha_text(base, (540, 590), "한 SKU 리프레시", font(92), (247, 186, 44), a4)
        alpha_text(base, (540, 755), "48시간 방향안 · 72시간 최종 납품", font(34, False), (210, 207, 194), a4)
        d = ImageDraw.Draw(base)
        d.rounded_rectangle((205, 900, 875, 1055), radius=78, fill=(244, 239, 224, int(255*a4)))
        d.text((540, 977), "런칭가  390,000원", font=font(49), fill=(23, 24, 25, int(255*a4)), anchor="mm")
        alpha_text(base, (540, 1290), "HOOKCUT 48", font(72), (248, 244, 231), a4)
        alpha_text(base, (540, 1375), "첫 화면은 빠르게, 판매 구조는 선명하게", font(29, False), (199, 195, 181), a4)
        alpha_text(base, (540, 1650), "데모 포트폴리오 · 가상 브랜드 MORU", font(25, False), (132, 130, 122), a4)
    return base.convert("RGB")


def render_video():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(OUT)
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    for i in range(FPS * DURATION):
        proc.stdin.write(frame_at(i / FPS).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit("ffmpeg render failed")


def render_stills():
    key = frame_at(4.2)
    key.save(STILL, optimize=True)
    frame_at(10.45).save(POSTER, quality=92, optimize=True)


if __name__ == "__main__":
    render_stills()
    render_video()
    print(OUT)
    print(POSTER)
    print(STILL)
