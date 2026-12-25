"""מחולל קוד QR בפייתון באמצעות הספרייה החיצונית qrcode.

תומך בשני מצבי הפעלה:
1. מצב אינטראקטיבי (הרצה ללא ארגומנטים): python qr_generator.py
2. מצב שורת פקודה: python qr_generator.py --text "https://github.com/ophirdori" --output output/github_qr.png
"""

from __future__ import annotations

import argparse
import importlib.metadata
import re
import sys
from datetime import datetime
from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_M
from qrcode.image.svg import SvgPathImage

try:
    import PIL  # noqa: F401

    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False


OUTPUT_DIR = Path(__file__).parent / "output"
INVALID_FILENAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]+')


def get_package_version(package_name: str) -> str:
    """מחזירה את גרסת הספרייה המותקנת כהוכחת שימוש."""
    try:
        return importlib.metadata.version(package_name)
    except importlib.metadata.PackageNotFoundError:
        return "unknown"


def sanitize_filename(name: str) -> str:
    """מנקה שם קובץ מתווים שאינם חוקיים ב-Windows."""
    cleaned = INVALID_FILENAME_CHARS.sub("_", name.strip()).strip(" .")
    return cleaned or f"qr_{datetime.now().strftime('%Y%m%d_%H%M%S')}"


def build_qr(data: str, box_size: int = 10, border: int = 4) -> qrcode.QRCode:
    """בונה אובייקט QR עם תיקון שגיאות בינוני (M) והתאמת גודל אוטומטית."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    return qr


def save_qr_image(
    qr: qrcode.QRCode,
    output_path: Path,
    fill_color: str = "black",
    back_color: str = "white",
) -> tuple[Path, str]:
    """שומר את קוד ה-QR כקובץ PNG (אם Pillow מותקנת) או SVG."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    ext = output_path.suffix.lower()

    if ext == ".svg" or (ext != ".png" and not HAS_PILLOW):
        final_path = output_path.with_suffix(".svg")
        image = qr.make_image(image_factory=SvgPathImage)
        image.save(str(final_path))
        return final_path, "SVG (qrcode.image.svg.SvgPathImage)"

    if not HAS_PILLOW:
        final_path = output_path.with_suffix(".svg")
        image = qr.make_image(image_factory=SvgPathImage)
        image.save(str(final_path))
        return final_path, "SVG fallback (Pillow אינה מותקנת)"

    final_path = output_path.with_suffix(".png")
    image = qr.make_image(fill_color=fill_color, back_color=back_color)
    image.save(str(final_path))
    return final_path, "PNG (qrcode + Pillow)"


def print_proof_summary(
    data: str,
    qr: qrcode.QRCode,
    saved_path: Path,
    image_mode: str,
) -> None:
    """מדפיס סיכום הרצה ברור כהוכחת שימוש בספריית qrcode."""
    matrix_size = len(qr.get_matrix())
    print("\n=== הוכחת יצירת קוד QR ===")
    print(f"תאריך הרצה   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"גרסת Python  : {sys.version.split()[0]}")
    print(f"גרסת qrcode  : {get_package_version('qrcode')}")
    if HAS_PILLOW:
        print(f"גרסת Pillow  : {get_package_version('Pillow')}")
    print(f"תוכן מקודד   : {data}")
    print(f"גרסת QR      : {qr.version} (גודל מטריצה: {matrix_size}x{matrix_size})")
    print(f"פורמט קובץ   : {image_mode}")
    print(f"נשמר בנתיב   : {saved_path.resolve()}")
    print("==========================\n")


def print_terminal_preview(qr: qrcode.QRCode) -> None:
    """מנסה להציג תצוגה מקדימה של קוד ה-QR בטרמינל."""
    try:
        qr.print_ascii(invert=True)
    except UnicodeEncodeError:
        print("(לא ניתן להציג תצוגת ASCII בקידוד הטרמינל הנוכחי — בדוק את הקובץ שנשמר.)")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="מחולל קוד QR באמצעות ספריית qrcode בפייתון"
    )
    parser.add_argument("--text", "-t", help="טקסט או קישור לקידוד ב-QR")
    parser.add_argument(
        "--output",
        "-o",
        help="נתיב קובץ פלט (לדוגמה: output/github_qr.png או output/github_qr.svg)",
    )
    parser.add_argument("--fill", default="black", help="צבע הקוד (במצב PNG)")
    parser.add_argument("--back", default="white", help="צבע רקע (במצב PNG)")
    parser.add_argument("--box-size", type=int, default=10, help="גודל כל ריבוע בפיקסלים")
    parser.add_argument(
        "--no-preview",
        action="store_true",
        help="דלג על תצוגה מקדימה בטרמינל",
    )
    return parser.parse_args()


def get_interactive_inputs() -> tuple[str, Path, str, str]:
    """אוסף קלט מהמשתמש במצב אינטראקטיבי עם אימות בסיסי."""
    print("=== מחולל קוד QR (Python + qrcode) ===")
    while True:
        data = input("הכנס טקסט או קישור (URL): ").strip()
        if data:
            break
        print("שגיאה: הקלט לא יכול להיות ריק. נסה שוב.")

    default_name = "my_qr"
    raw_name = input(f"שם קובץ לשמירה (ללא סיומת, ברירת מחדל: {default_name}): ").strip()
    safe_name = sanitize_filename(raw_name or default_name)
    default_ext = ".png" if HAS_PILLOW else ".svg"
    output_path = OUTPUT_DIR / f"{safe_name}{default_ext}"

    fill_color = "black"
    back_color = "white"
    if HAS_PILLOW:
        fill_input = input("צבע הקוד (באנגלית, ברירת מחדל: black): ").strip()
        back_input = input("צבע רקע (באנגלית, ברירת מחדל: white): ").strip()
        fill_color = fill_input or "black"
        back_color = back_input or "white"

    return data, output_path, fill_color, back_color


def main() -> int:
    args = parse_args()

    if args.text:
        data = args.text.strip()
        if not data:
            print("שגיאה: הפרמטר --text לא יכול להיות ריק.", file=sys.stderr)
            return 1
        default_ext = ".png" if HAS_PILLOW else ".svg"
        if args.output:
            output_path = Path(args.output)
        else:
            output_path = OUTPUT_DIR / f"{sanitize_filename('qr_code')}{default_ext}"
        fill_color = args.fill
        back_color = args.back
    else:
        data, output_path, fill_color, back_color = get_interactive_inputs()

    if args.box_size <= 0:
        print("שגיאה: --box-size חייב להיות מספר חיובי.", file=sys.stderr)
        return 1

    qr = build_qr(data=data, box_size=args.box_size)
    saved_path, image_mode = save_qr_image(
        qr=qr,
        output_path=output_path,
        fill_color=fill_color,
        back_color=back_color,
    )

    if not args.no_preview:
        print_terminal_preview(qr)
    print_proof_summary(
        data=data,
        qr=qr,
        saved_path=saved_path,
        image_mode=image_mode,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
