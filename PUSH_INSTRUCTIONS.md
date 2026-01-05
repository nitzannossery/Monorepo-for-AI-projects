# הוראות דחיפה ל-GitHub

## ✅ מה כבר מוכן:
- כל הקבצים ב-commit
- 2 commits מוכנים:
  1. `Add production-ready assets: metrics, risk matrix, and LinkedIn post content`
  2. `Update LinkedIn post with GitHub link placeholder`

## 🚀 איך לדחוף:

### שלב 1: עדכן את ה-remote URL

```bash
cd monorepo
git remote set-url origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
```

**החלף:**
- `YOUR_USERNAME` - עם ה-username שלך ב-GitHub
- `YOUR_REPO` - עם שם ה-repository

**דוגמאות:**
- אם זה repository חדש: `https://github.com/nitzannossery/ai-monorepo.git`
- אם זה חלק מ-repository קיים: `https://github.com/nitzannossery/legal_robotic_secretary.git`

### שלב 2: דחוף ל-GitHub

```bash
git push -u origin main
```

אם זה repository חדש, ייתכן שתצטרך ליצור אותו קודם ב-GitHub.

## 📝 אם זה repository חדש:

1. לך ל-GitHub ויצור repository חדש
2. אל תאתחל עם README (כי כבר יש לנו)
3. העתק את ה-URL של ה-repository
4. הרץ את הפקודות לעיל

## ✅ אחרי הדחיפה:

הלינק בפוסט יהיה:
```
https://github.com/YOUR_USERNAME/YOUR_REPO/tree/main/monorepo
```

או אם זה subdirectory:
```
https://github.com/YOUR_USERNAME/legal_robotic_secretary/tree/main/monorepo
```

## 🔍 בדיקה:

לאחר הדחיפה, בדוק:
```bash
git remote -v
git log --oneline -3
```

