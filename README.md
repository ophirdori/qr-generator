# מחולל קוד QR בפייתון (`qrcode`)

פרויקט הגשה לקורס AI / יסודות מדעי המחשב (**22/12**) — מדגים התקנת סביבת פיתוח (Python, Git, GitHub), שימוש בספרייה חיצונית קיימת של פייתון (`qrcode`), ועבודה מסודרת לפי השיטה לפתרון בעיות.

---

## 1. תיאור המשימה (להצגה למרצה במירו)

מטרת המשימה היא להכין את סביבת העבודה (התקנת Python, Git ו-GitHub), לצפות בסרטונים של **יסודות מדעי המחשב (לוח 11 במירו)**, ולבנות תוכנה בפייתון שמשתמשת באחת הספריות/הלוגיקות הקיימות של השפה — תוך הצגת **הוכחות** להתקנות ולשימוש בספרייה, עבודה לפי השיטה לפתרון בעיות, והעלאת כל התוצרים ל-Miro ול-GitHub.

**הפתרון שנבנה:** אפליקציית **מחולל קוד QR** בשפת Python המשתמשת בספרייה החיצונית `qrcode` (וב-`Pillow` לשמירת תמונת PNG, עם גיבוי מובנה ל-SVG) כדי להפוך כל טקסט או קישור לקוד QR סריק.

---

## 2. הוכחת התקנות

| כלי | סטטוס / גרסה | פקודת אימות |
| --- | --- | --- |
| **Python** | `Python 3.15.3` | `python --version` |
| **Git** | `git version 2.56.1.windows.2` | `git --version` |
| **GitHub** | חשבון פעיל: [`ophirdori`](https://github.com/ophirdori) | קישור לפרופיל / למאגר |
| **ספריית `qrcode`** | `qrcode 8.3.1` (כולל `Pillow 13.0.0`) | `python -m pip show qrcode pillow` |

### פלט הרצה לדוגמה (הוכחת שימוש ב-`qrcode` + `Pillow`)
```text
=== הוכחת יצירת קוד QR ===
תאריך הרצה   : 2026-12-25 09:34:17
גרסת Python  : 3.15.3
גרסת qrcode  : 8.3.1
גרסת Pillow  : 13.0.0
תוכן מקודד   : https://github.com/ophirdori
גרסת QR      : 3 (גודל מטריצה: 37x37)
פורמט קובץ   : PNG (qrcode + Pillow)
נשמר בנתיב   : C:\Users\Ophir Dori\OneDrive\Desktop\AI קורס\qr-generator\output\github_ophirdori.png
==========================
```

תמונת ה-QR שנוצרה (מפנה לפרופיל GitHub [`ophirdori`](https://github.com/ophirdori)):

![קוד QR לפרופיל GitHub ophirdori](./output/github_ophirdori.png)

> **מה לצלם למירו:**
> 1. צילום מסך של `python --version` ו-`git --version` ב-Git Bash.
> 2. צילום מסך של `pip show qrcode` (מוכיח שהספרייה מותקנת).
> 3. צילום מסך של הרצת `qr_generator.py` כולל הפלט `"הוכחת יצירת קוד QR"`.
> 4. תמונת ה-QR שנוצרה (למשל `output/github_ophirdori.png`) — אפשר גם לסרוק אותה בטלפון כהוכחה!
> 5. קישור ל-Repository ב-GitHub.

---

## 3. עבודה לפי השיטה לפתרון בעיות

> **הערה:** ודא ששמות השלבים תואמים בדיוק למופיע בסרטונים ב**לוח 11 במירו**, וערוך את הכותרות בהתאם אם נדרש.

1. **הגדרת הבעיה:** נדרש כלי פשוט ומהיר שהופך טקסט או קישור (URL) לתמונת קוד QR הניתנת לסריקה ושיתוף, תוך שימוש בספרייה קיימת בפייתון.
2. **ניתוח הבעיה ופירוק לתת-משימות:**
   - קבלת קלט מהמשתמש (טקסט/קישור + שם קובץ + צבעים).
   - אימות הקלט (לא ריק, ניקוי תווים לא חוקיים משם הקובץ).
   - יצירת מטריצת QR עם תיקון שגיאות מתאים.
   - שמירת התמונה לקובץ (`PNG` או `SVG`).
   - הדפסת פלט הוכחה (גרסת Python, גרסת `qrcode`, גודל מטריצה ונתיב קובץ).
3. **תכנון / אלגוריתם:**
   - שימוש בספרייה החיצונית `qrcode` ליצירת האובייקט `QRCode`, חישוב אוטומטי של הגרסה (`fit=True`), ושמירה באמצעות `make_image()`.
   - שימוש בספריות מובנות של פייתון (`argparse`, `pathlib`, `re`, `datetime`, `importlib.metadata`) לממשק נוח, ולידציה ושמות קבצים בטוחים.
4. **מימוש (קוד):** הקובץ [`qr_generator.py`](./qr_generator.py).
5. **בדיקות והוכחה:**
   - הרצה במצב שורת פקודה ליצירת QR שמפנה לפרופיל GitHub:
     ```bash
     python qr_generator.py --text "https://github.com/ophirdori" --output output/github_ophirdori.png
     ```
   - סריקת התמונה עם מצלמת הטלפון ואימות שהיא פותחת את הקישור המבוקש.
   - בדיקת קלט ריק (וידוא שהתוכנית מציגה הודעת שגיאה ידידותית ולא קורסת).
6. **סיכום ושיפורים עתידיים:** ניתן להוסיף בעתיד ממשק גרפי (`tkinter`), הוספת לוגו למרכז הקוד, או יצירת QR לכרטיסי ביקור (vCard).

---

## 4. התקנה והרצה

### התקנת הספרייה
```bash
python -m pip install -r requirements.txt
```

### הרצה אינטראקטיבית
```bash
python qr_generator.py
```

### הרצה מהירה עם ארגומנטים (לדוגמה — QR לפרופיל GitHub)
```bash
python qr_generator.py --text "https://github.com/ophirdori" --output output/github_ophirdori.png
```

### בדיקת התקנת הספרייה (הוכחה)
```bash
python -m pip show qrcode
```

---

## 5. סיכום הסרטונים שנצפו (לוח 11 במירו)

1. **[Git Explained in 100 Seconds](https://www.youtube.com/watch?v=hwP7WQkmECE)** (Fireship):
   - מערכת בקרת גרסאות למעקב אחרי שינויים בקבצים לאורך זמן.
   - שלבי עבודה מרכזיים: אתחול מאגר (`git init`), הוספה לאזור ההכנה / Staging (`git add`), שמירת צילום מצב (`git commit`) עם מזהה ייחודי וקישור ל-commit הקודם, עבודה עם ענפים (`git branch`, `git checkout`), ומיזוג שינויים חזרה לענף הראשי (`git merge`).
   - מושג ה-`HEAD` מצביע על ה-commit העדכני ביותר ומאפשר לנוע בין גרסאות העבר.
2. **[100+ Computer Science Concepts Explained](https://www.youtube.com/watch?v=-uleG_Vecis)** (Fireship):
   - סקירה מרוכזת של מושגי יסוד במדעי המחשב ותכנות.
3. **[I read every major CS paper of the last 100 years...](https://youtu.be/ML3q7Ok4hJg)** (Fireship):
   - סקירת 10 מאמרים מכוננים במדעי המחשב ו-AI — מטיורינג ושנון, דרך פרספטרון ו-Backpropagation, ועד PageRank, AlexNet, ארכיטקטורת Transformer ("Attention Is All You Need") ו-GPT-3.

---

## 6. העלאה ל-GitHub (מתוך תיקיית `qr-generator`)

```bash
git init
git add .
git commit -m "Add Python QR generator assignment using qrcode library"
git branch -M main
git remote add origin https://github.com/ophirdori/qr-generator.git
git push -u origin main
```
*(לפני ההרצה, צור Repository חדש בשם `qr-generator` בחשבון GitHub שלך.)*
