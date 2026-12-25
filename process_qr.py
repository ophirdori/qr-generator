"""מייצר קוד QR של התהליך המלא + פוסטר HTML מוכן לצילום מסך ל-Miro.

משתמש בספריות החיצוניות qrcode ו-Pillow כדי ליצור:
1. output/process_qr.png     — קוד QR צבעוני וסריק המפנה לעמוד PROCESS.md ב-GitHub.
2. output/process_poster.html — דף תצוגה מעוצב בעברית (RTL) של כל התהליך עם ה-QR מוטמע.
"""

from __future__ import annotations

import base64
import importlib.metadata
import sys
from datetime import datetime
from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_H


PROCESS_URL = "https://github.com/ophirdori/qr-generator/blob/main/PROCESS.md"
REPO_URL = "https://github.com/ophirdori/qr-generator"
OUTPUT_DIR = Path(__file__).parent / "output"
QR_PATH = OUTPUT_DIR / "process_qr.png"
POSTER_PATH = OUTPUT_DIR / "process_poster.html"


def get_version(package_name: str) -> str:
    try:
        return importlib.metadata.version(package_name)
    except importlib.metadata.PackageNotFoundError:
        return "unknown"


def generate_process_qr(url: str, output_path: Path) -> tuple[int, int]:
    """יוצר קוד QR עם תיקון שגיאות גבוה (H) וצבע ייחודי לתהליך."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=12,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="#0f4c5c", back_color="#ffffff")
    img.save(str(output_path))
    return qr.version, len(qr.get_matrix())


def generate_poster_html(
    qr_path: Path,
    output_path: Path,
    qr_version: int,
    matrix_size: int,
    py_version: str,
    qrcode_version: str,
    pillow_version: str,
    timestamp: str,
) -> None:
    """יוצר פוסטר HTML בעברית (RTL) עם ה-QR מוטמע ישירות בתוכו."""
    qr_b64 = base64.b64encode(qr_path.read_bytes()).decode("ascii")

    html = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>תהליך העבודה — מחולל קוד QR בפייתון</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 32px;
      font-family: "Segoe UI", Arial, sans-serif;
      background: linear-gradient(135deg, #0b2e38 0%, #0f4c5c 55%, #1c7293 100%);
      color: #f4f9fb;
      min-height: 100vh;
    }}
    .sheet {{
      max-width: 1180px;
      margin: 0 auto;
      background: #ffffff;
      color: #162a33;
      border-radius: 22px;
      padding: 34px 38px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.3);
    }}
    header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 24px;
      border-bottom: 3px solid #e6f0f3;
      padding-bottom: 22px;
      margin-bottom: 26px;
    }}
    h1 {{
      margin: 0 0 8px 0;
      font-size: 30px;
      color: #0f4c5c;
    }}
    .subtitle {{
      margin: 0;
      font-size: 16px;
      color: #46636e;
      line-height: 1.5;
    }}
    .badges {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 12px;
    }}
    .badge {{
      background: #e6f3f6;
      color: #0f4c5c;
      font-weight: 600;
      font-size: 13px;
      padding: 6px 12px;
      border-radius: 999px;
      border: 1px solid #b9dce4;
      direction: ltr;
    }}
    .qr-box {{
      text-align: center;
      background: #f4fafb;
      border: 2px solid #b9dce4;
      border-radius: 16px;
      padding: 14px;
      min-width: 215px;
    }}
    .qr-box img {{
      width: 165px;
      height: 165px;
      display: block;
      margin: 0 auto 8px auto;
      border-radius: 8px;
    }}
    .qr-caption {{
      font-size: 13px;
      font-weight: 700;
      color: #0f4c5c;
    }}
    .qr-sub {{
      font-size: 11px;
      color: #54717c;
      margin-top: 2px;
    }}
    h2 {{
      margin: 0 0 14px 0;
      font-size: 20px;
      color: #0f4c5c;
    }}
    .timeline {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 14px;
      margin-bottom: 26px;
    }}
    .step {{
      background: #f7fbfc;
      border: 1px solid #d5e7ec;
      border-top: 4px solid #1c7293;
      border-radius: 14px;
      padding: 14px 16px;
      position: relative;
    }}
    .step-num {{
      display: inline-block;
      background: #0f4c5c;
      color: #ffffff;
      font-size: 12px;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: 999px;
      margin-bottom: 8px;
    }}
    .step h3 {{
      margin: 0 0 6px 0;
      font-size: 15px;
      color: #162a33;
    }}
    .step p {{
      margin: 0;
      font-size: 13px;
      line-height: 1.45;
      color: #3f5862;
    }}
    .challenges {{
      background: #fff9f2;
      border: 1px solid #f0d7b5;
      border-right: 5px solid #d97706;
      border-radius: 14px;
      padding: 18px 22px;
      margin-bottom: 20px;
    }}
    .challenges h2 {{
      color: #92400e;
      margin-bottom: 10px;
    }}
    .challenges ol {{
      margin: 0;
      padding-right: 20px;
      font-size: 14px;
      line-height: 1.65;
      color: #3b2f1e;
    }}
    footer {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
      font-size: 12px;
      color: #56737e;
      border-top: 1px solid #e6f0f3;
      padding-top: 14px;
    }}
    code {{
      background: #edf5f7;
      padding: 1px 5px;
      border-radius: 4px;
      direction: ltr;
      display: inline-block;
      font-family: Consolas, monospace;
      font-size: 0.92em;
    }}
  </style>
</head>
<body>
  <div class="sheet">
    <header>
      <div>
        <h1>תהליך העבודה: מחולל קוד QR בפייתון</h1>
        <p class="subtitle">
          משימת יסודות מדעי המחשב / AI (22/12) — התקנת סביבת פיתוח, שימוש בספרייה חיצונית קיימת של פייתון,
          התמודדות עם תקלות אמיתיות והעלאת התוצרים ל-GitHub ול-Miro.
        </p>
        <div class="badges">
          <span class="badge">Python {py_version}</span>
          <span class="badge">Git 2.56.1</span>
          <span class="badge">qrcode {qrcode_version}</span>
          <span class="badge">Pillow {pillow_version}</span>
          <span class="badge">QR v{qr_version} ({matrix_size}×{matrix_size})</span>
        </div>
      </div>
      <div class="qr-box">
        <img src="data:image/png;base64,{qr_b64}" alt="קוד QR לתהליך המלא ב-GitHub" />
        <div class="qr-caption">סרקו לצפייה בתהליך המלא</div>
        <div class="qr-sub">PROCESS.md · GitHub</div>
      </div>
    </header>

    <h2>ציר זמן — שלב אחר שלב</h2>
    <div class="timeline">
      <div class="step">
        <span class="step-num">שלב 1</span>
        <h3>בדיקה והתקנת Python</h3>
        <p>זוהתה התקנת Git ומנהל Python Install Manager. עודכן המנהל ל-26.5 והותקן מנוע <code>Python 3.15.3</code>.</p>
      </div>
      <div class="step">
        <span class="step-num">שלב 2</span>
        <h3>פתרון SSL והתקנת qrcode</h3>
        <p>לאחר פתרון חסימת SSL של רשת ה-Wi-Fi הותקנו בהצלחה <code>qrcode {qrcode_version}</code> ו-<code>Pillow {pillow_version}</code> דרך <code>pip</code>.</p>
      </div>
      <div class="step">
        <span class="step-num">שלב 3</span>
        <h3>פיתוח והוכחה בפייתון</h3>
        <p>נבנתה התוכנה <code>qr_generator.py</code> עם תצוגת QR בטרמינל, בדיקת קלט ריק ודוח גרסאות אוטומטי.</p>
      </div>
      <div class="step">
        <span class="step-num">שלב 4</span>
        <h3>סרטוני Fireship (לוח 11)</h3>
        <p>צפייה וסיכום: Git in 100 Seconds, 100+ CS Concepts, ו-10 מאמרים מכוננים במדעי המחשב.</p>
      </div>
      <div class="step">
        <span class="step-num">שלב 5</span>
        <h3>הקמת Repository ב-GitHub</h3>
        <p>נפתח מאגר ציבורי בשם <code>ophirdori/qr-generator</code> עם <code>git init</code> ו-<code>commit</code> מקומי.</p>
      </div>
      <div class="step">
        <span class="step-num">שלב 6</span>
        <h3>העלאת הקבצים</h3>
        <p>עקב תקיעת אימות OAuth ב-Edge, כל קובצי הפרויקט הועלו בצורה נקייה דרך ממשק GitHub.</p>
      </div>
      <div class="step">
        <span class="step-num">שלב 7</span>
        <h3>תיקון נתיב ב-README.md</h3>
        <p>עודכן נתיב התמונה ל-<code>./github_ophirdori.png</code> ב-commit <code>cd50573</code> כך שהקוד מוצג בדף הראשי.</p>
      </div>
      <div class="step">
        <span class="step-num">שלב 8</span>
        <h3>QR שמראה את התהליך</h3>
        <p>הסקריפט <code>process_qr.py</code> יצר את קוד ה-QR כאן למעלה ואת הפוסטר הזה כהוכחה כפולה!</p>
      </div>
    </div>

    <div class="challenges">
      <h2>אתגרים שנתקלתי בהם ואיך פתרתי אותם</h2>
      <ol>
        <li><strong>מנוע Python חסר:</strong> בתחילה היה קיים רק מנהל ההתקנות ללא מנוע פעיל ← עדכון ל-26.5 והתקנת <code>Python 3.15.3</code>.</li>
        <li><strong>שגיאת SSL ב-<code>pip install</code>:</strong> שער ה-Wi-Fi חסם את <code>pypi.org</code> ← מעבר לחיבור תקין בלי לעקוף SSL והתקנת <code>qrcode</code> ו-<code>Pillow</code>.</li>
        <li><strong>הדבקה ואימות ב-Git Bash:</strong> <code>Ctrl+V</code> לא הדביק (נפתר ב-<code>Shift+Insert</code>), ו-OAuth ב-Edge נתקע ← שמירת commit מקומית והעלאה ישירה לאתר GitHub.</li>
        <li><strong>נתיב תמונה ב-<code>README.md</code>:</strong> התמונה עלתה לשורש הריפו ← עריכת שורה אחת ישירות ב-GitHub (<code>cd50573</code>).</li>
      </ol>
    </div>

    <footer>
      <span>מאגר הפרויקט: <code>{REPO_URL}</code></span>
      <span>נוצר אוטומטית ע״י <code>process_qr.py</code> · {timestamp}</span>
    </footer>
  </div>
</body>
</html>
"""
    output_path.write_text(html, encoding="utf-8")


def main() -> int:
    py_version = sys.version.split()[0]
    qrcode_version = get_version("qrcode")
    pillow_version = get_version("Pillow")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    qr_version, matrix_size = generate_process_qr(PROCESS_URL, QR_PATH)
    generate_poster_html(
        qr_path=QR_PATH,
        output_path=POSTER_PATH,
        qr_version=qr_version,
        matrix_size=matrix_size,
        py_version=py_version,
        qrcode_version=qrcode_version,
        pillow_version=pillow_version,
        timestamp=timestamp,
    )

    print("=== נוצרו תוצרי התהליך בפייתון ===")
    print(f"תאריך הרצה   : {timestamp}")
    print(f"גרסת Python  : {py_version}")
    print(f"גרסת qrcode  : {qrcode_version}")
    print(f"גרסת Pillow  : {pillow_version}")
    print(f"יעד ה-QR     : {PROCESS_URL}")
    print(f"גרסת QR      : {qr_version} (גודל מטריצה: {matrix_size}x{matrix_size})")
    print(f"תמונת QR     : {QR_PATH.resolve()}")
    print(f"פוסטר HTML   : {POSTER_PATH.resolve()}")
    print("==================================")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
