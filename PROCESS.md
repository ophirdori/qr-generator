# תהליך העבודה המלא — משימת פייתון, Git ו-GitHub (22/12)

> עמוד זה נועד להיפתח מסריקת קוד ה-QR (`process_qr.png`) שנוצר בפייתון באמצעות ספריית `qrcode` ו-`Pillow`.

---

## 1. מה הייתה המשימה?
- התקנת **Python**, **Git** ו-**GitHub**.
- צפייה בסרטונים של **יסודות מדעי המחשב (לוח 11 במירו)**.
- בניית תוכנה/אפליקציה בפייתון שעושה שימוש באחת הספריות הקיימות של השפה.
- הוכחה שאכן התקנו את הכלים והשתמשנו בספרייה.
- עבודה לפי **השיטה לפתרון בעיות** והעלאת התוצרים והתהליך ל-**Miro** ול-**GitHub**.

**הפתרון שנבנה:** מחולל קוד QR בפייתון (`qr_generator.py`) המבוסס על הספרייה החיצונית `qrcode` ועל `Pillow`, כולל ממשק אינטראקטיבי, תמיכה בשורת פקודה, תצוגת QR בטרמינל ודוח הוכחה אוטומטי.

---

## 2. ציר זמן — שלבי התהליך

| שלב | מה בוצע | תוצר / אימות |
| --- | --- | --- |
| **1. בדיקת סביבה** | בדיקת התקנות קיימות ב-Windows וב-Git Bash | נמצא `Git 2.56.1.windows.2`, הוזהה `Python Install Manager` |
| **2. התקנת Python** | עדכון `Python Install Manager` ל-`26.5` והתקנת `Python 3.15.3` | `python --version` → `Python 3.15.3` |
| **3. בחירת פרויקט** | בחירת מחולל קוד QR כדי להוכיח התקנה חיצונית ב-`pip` + תוצר ויזואלי סריק | תכנון `qr_generator.py`, `requirements.txt`, `README.md` |
| **4. התקנת ספריות** | פתרון שגיאת SSL ברשת והתקנת `qrcode[pil]` | `qrcode 8.3.1`, `Pillow 13.0.0`, `colorama 0.4.6` |
| **5. פיתוח ובדיקה** | כתיבת האפליקציה, הרצה ליצירת QR לפרופיל GitHub ובדיקת קלט ריק | נוצר `github_ophirdori.png` (גרסה 3, מטריצה `37x37`) |
| **6. צפייה בסרטונים** | צפייה וסיכום 3 סרטוני Fireship מלוח 11 במירו | סיכום מושגי Git ומדעי המחשב ב-`README.md` |
| **7. העלאה ל-GitHub** | יצירת המאגר הציבורי `ophirdori/qr-generator` והעלאת הקבצים | הקישור החי: [github.com/ophirdori/qr-generator](https://github.com/ophirdori/qr-generator) |
| **8. תיקון `README.md`** | התאמת נתיב התמונה מ-`./output/github_ophirdori.png` ל-`./github_ophirdori.png` | Commit `cd50573` — התמונה מוצגת בדף הראשי |
| **9. QR ותיעוד התהליך** | יצירת `process_qr.py`, עמוד זה ו-`process_poster.html` | סריקת ה-QR פותחת ישירות את סיכום התהליך |

---

## 3. אתגרים שנתקלתי בהם ואיך פתרתי אותם

1. **התקנת Python:** בהתחלה `python.exe` במחשב היה רק קיצור דרך / מנהל התקנות ללא מנוע Python פעיל.
   - **הפתרון:** עדכון `Python Install Manager` ל-`26.5`, התקנת `Python 3.15.3`, ואימות דרך `python --version` ו-`py list`.
2. **שגיאת SSL בהתקנת `qrcode[pil]`:** רשת ה-Wi-Fi חסמה את החיבור המאובטח ל-`pypi.org` עם `SSLCertVerificationError` (`access-gateway.hoisthospitality.com`).
   - **הפתרון:** מעבר/חיבור לרשת תקינה (בלי לעקוף אימות SSL), ואז התקנה מוצלחת של `qrcode 8.3.1`, `Pillow 13.0.0` ו-`colorama 0.4.6`.
3. **הגדרת Git והתחברות ל-GitHub:**
   - `Ctrl + V` לא מדביק ב-Git Bash → **הפתרון:** לחיצה ימנית ← `Paste` / `Shift + Insert`.
   - בעת `git push`, דפדפן Edge נתקע על דף לבן בכתובת החזרה `127.0.0.1` (`OAuth`), וניסיון חוזר עם `--device` החזיר `Cancel` / `404` → **הפתרון:** שמירת commit מקומית ב-Git והעלאת הקבצים ישירות דרך האתר (`uploading an existing file`).
4. **נתיב תמונת ה-QR ב-`README.md`:** הקובץ `github_ophirdori.png` עלה לתיקייה הראשית במקום לתוך `output/`.
   - **הפתרון:** עריכת `README.md` ישירות ב-GitHub ותיקון הנתיב ל-`./github_ophirdori.png` (`commit cd50573`).
5. **הוכחה ברורה שהקוד באמת ב-Python:**
   - **הפתרון:** הוספת תצוגת QR ישירות בטרמינל + דוח סיכום עם תאריך, גרסת Python, גרסת `qrcode`, גרסת `Pillow`, גודל מטריצה ונתיב קובץ.

---

## 4. פלט הוכחה אמיתי מהרצת התוכנה

```text
=== הוכחת יצירת קוד QR ===
תאריך הרצה   : 2026-12-25 10:33:46
גרסת Python  : 3.15.3
גרסת qrcode  : 8.3.1
גרסת Pillow  : 13.0.0
תוכן מקודד   : https://github.com/ophirdori/qr-generator
גרסת QR      : 3 (גודל מטריצה: 37x37)
פורמט קובץ   : PNG (qrcode + Pillow)
נשמר בנתיב   : C:\Users\Ophir Dori\OneDrive\Desktop\AI קורס\qr-generator\output\proof_qr.png
==========================
```

---

## 5. סיכום הסרטונים שנצפו (לוח 11 במירו — Fireship)
1. **[Git Explained in 100 Seconds](https://www.youtube.com/watch?v=hwP7WQkmECE):** `git init`, Staging (`git add`), `git commit`, `HEAD`, ענפים (`git branch`, `git checkout`) ומיזוג (`git merge`).
2. **[100+ Computer Science Concepts Explained](https://www.youtube.com/watch?v=-uleG_Vecis):** סקירה מהירה של מושגי יסוד במדעי המחשב ותכנות.
3. **[I read every major CS paper of the last 100 years...](https://youtu.be/ML3q7Ok4hJg):** 10 מאמרים מכוננים במדעי המחשב ו-AI — מטיורינג ושנון ועד Transformer ו-GPT-3.
