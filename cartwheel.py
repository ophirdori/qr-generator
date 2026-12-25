"""אנימציית GIF מצחיקה של איש קו קטן שעושה גלגלון בפייתון (באמצעות Pillow + math)."""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw
import qrcode
from qrcode.constants import ERROR_CORRECT_H


WIDTH = 520
HEIGHT = 260
GROUND_Y = 205
FRAMES = 40
OUTPUT_PATH = Path(__file__).parent / "output" / "cartwheel.gif"
PREVIEW_PATH = Path(__file__).parent / "output" / "cartwheel_preview.png"
QR_PATH = Path(__file__).parent / "output" / "cartwheel_qr.png"
CARTWHEEL_URL = "https://github.com/ophirdori/qr-generator/blob/main/cartwheel.gif"


def rot(x: float, y: float, angle: float) -> tuple[float, float]:
    """מסובב נקודה סביב הראשית לפי זווית ברדיאנים."""
    ca = math.cos(angle)
    sa = math.sin(angle)
    return x * ca - y * sa, x * sa + y * ca


def draw_stick_person(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    angle: float,
    splay: float,
    smile: bool = True,
) -> None:
    """מצייר איש קו חמוד עם זווית סיבוב ופישוק איברים."""
    body_color = "#102a43"
    head_fill = "#ffd166"
    band_color = "#ef476f"
    line_w = 7

    def pt(lx: float, ly: float) -> tuple[float, float]:
        rx, ry = rot(lx, ly, angle)
        return cx + rx, cy + ry

    # מרכז הגוף הוא (0, 0) במערכת מקומית
    hip = pt(0, 18)
    shoulder = pt(0, -24)
    head_center = pt(0, -44)

    # רגליים מתנופפות בגלגלון
    leg_spread = 20 + 26 * splay
    left_foot = pt(-leg_spread, 62 - 6 * splay)
    right_foot = pt(leg_spread, 62 - 6 * splay)

    # ידיים פרוסות
    arm_spread = 24 + 28 * splay
    left_hand = pt(-arm_spread, -48 - 10 * splay)
    right_hand = pt(arm_spread, -48 - 10 * splay)

    # ציור גוף, ידיים ורגליים
    draw.line([shoulder, hip], fill=body_color, width=line_w)
    draw.line([shoulder, left_hand], fill=body_color, width=line_w - 1)
    draw.line([shoulder, right_hand], fill=body_color, width=line_w - 1)
    draw.line([hip, left_foot], fill=body_color, width=line_w - 1)
    draw.line([hip, right_foot], fill=body_color, width=line_w - 1)

    # נעליים מצחיקות (אליפסות קטנות)
    for fx, fy in (left_foot, right_foot):
        draw.ellipse([fx - 6, fy - 6, fx + 6, fy + 6], fill="#26547c")

    # כפות ידיים קטנות
    for hx, hy in (left_hand, right_hand):
        draw.ellipse([hx - 5, hy - 5, hx + 5, hy + 5], fill=head_fill, outline=body_color, width=2)

    # ראש
    r = 16
    draw.ellipse(
        [head_center[0] - r, head_center[1] - r, head_center[0] + r, head_center[1] + r],
        fill=head_fill,
        outline=body_color,
        width=3,
    )

    # סרט מצח ספורטיבי קטן
    b1 = pt(-15, -49)
    b2 = pt(15, -49)
    draw.line([b1, b2], fill=band_color, width=5)

    # עיניים
    e1 = pt(-5, -43)
    e2 = pt(5, -43)
    draw.ellipse([e1[0] - 2.3, e1[1] - 2.3, e1[0] + 2.3, e1[1] + 2.3], fill=body_color)
    draw.ellipse([e2[0] - 2.3, e2[1] - 2.3, e2[0] + 2.3, e2[1] + 2.3], fill=body_color)

    # חיוך / "וואו" בזמן ההיפוך
    if smile:
        m1 = pt(-5, -36)
        m2 = pt(0, -33)
        m3 = pt(5, -36)
        draw.line([m1, m2, m3], fill=body_color, width=2)
    else:
        mc = pt(0, -35)
        draw.ellipse([mc[0] - 3.5, mc[1] - 3.5, mc[0] + 3.5, mc[1] + 3.5], fill=body_color)


def make_frame(i: int) -> Image.Image:
    img = Image.new("RGB", (WIDTH, HEIGHT), "#f0f9ff")
    draw = ImageDraw.Draw(img)

    # רצפה ורקע נקי
    draw.rectangle([0, GROUND_Y, WIDTH, HEIGHT], fill="#d8f3dc")
    draw.line([0, GROUND_Y, WIDTH, GROUND_Y], fill="#52b788", width=4)

    # קישוטי עננים קטנים שזזים קלות
    cloud_shift = (i * 0.6) % WIDTH
    for bx, by, s in ((90, 46, 1.0), (290, 38, 0.85), (430, 58, 0.7)):
        cx_c = (bx - cloud_shift * 0.25) % (WIDTH + 60) - 30
        draw.ellipse([cx_c - 22 * s, by - 10 * s, cx_c + 22 * s, by + 12 * s], fill="#ffffff")
        draw.ellipse([cx_c - 10 * s, by - 18 * s, cx_c + 16 * s, by + 8 * s], fill="#ffffff")

    t = i / (FRAMES - 1)
    # מסלול מימין לשמאל לאורך הקנבס
    x = 70 + (WIDTH - 140) * t

    # שלב ההיפוך: בהתחלה ובסוף רץ/עומד עם קפיצה, באמצע גלגלון שלם (360°)
    if t < 0.12:
        p = t / 0.12
        angle = 0.25 * math.sin(p * math.pi)
        splay = 0.2 * p
        hop = 14 * math.sin(p * math.pi)
        smile = True
    elif t > 0.88:
        p = (t - 0.88) / 0.12
        angle = -0.2 * math.sin(p * math.pi)
        splay = 0.35 * (1 - p)
        hop = 22 * math.sin(p * math.pi)
        smile = True
    else:
        p = (t - 0.12) / 0.76
        # שתי סלטות/גלגלונים רצופים מצחיקים!
        angle = p * 2 * math.pi * 2
        splay = 0.85 + 0.15 * math.sin(p * 4 * math.pi)
        hop = 42 * abs(math.sin(p * 2 * math.pi))
        smile = abs(math.cos(angle)) > 0.35

    cy = GROUND_Y - 62 - hop

    # צל על הרצפה שקטן כשהאיש באוויר
    shadow_w = max(16, 36 - hop * 0.45)
    draw.ellipse(
        [x - shadow_w, GROUND_Y - 4, x + shadow_w, GROUND_Y + 7],
        fill="#b7e4c7",
    )

    # קווי מהירות / ניצוצות מצחיקים בזמן הגלגלון
    if 0.12 <= t <= 0.88:
        for k in range(3):
            lx = x - 48 - k * 14
            ly = cy - 12 + k * 18
            draw.line([lx - 18, ly, lx, ly], fill="#90e0ef", width=3)
        # כוכב קטן שקופץ
        star_angle = i * 0.5
        sx = x + 46 * math.cos(star_angle)
        sy = cy - 36 + 10 * math.sin(star_angle * 2)
        draw.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill="#ffbe0b")

    draw_stick_person(draw, x, cy, angle=angle, splay=splay, smile=smile)
    return img


def main() -> int:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    frames = [make_frame(i) for i in range(FRAMES)]
    frames[0].save(
        str(OUTPUT_PATH),
        save_all=True,
        append_images=frames[1:],
        duration=55,
        loop=0,
    )

    # שמירת תצוגת פריימים (contact sheet) כדי לראות את הגלגלון גם בתמונה סטטית
    sample_indices = [0, 7, 13, 19, 25, 39]
    thumb_w, thumb_h = 260, 130
    sheet = Image.new("RGB", (thumb_w * 3, thumb_h * 2), "#ffffff")
    for idx, fi in enumerate(sample_indices):
        thumb = frames[fi].resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        row, col = divmod(idx, 3)
        sheet.paste(thumb, (col * thumb_w, row * thumb_h))
    sheet.save(str(PREVIEW_PATH))

    # יצירת QR ורוד (תואם לסרט המצח!) שמפנה ל-GIF החי ב-GitHub
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=12,
        border=4,
    )
    qr.add_data(CARTWHEEL_URL)
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color="#d6285a", back_color="#ffffff")
    qr_img.save(str(QR_PATH))

    print(f"GIF נשמר בהצלחה : {OUTPUT_PATH.resolve()}")
    print(f"תצוגת שלבים     : {PREVIEW_PATH.resolve()}")
    print(f"קוד QR לגלגלון  : {QR_PATH.resolve()} -> {CARTWHEEL_URL}")
    print(f"מספר פריימים    : {len(frames)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
