# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Admin User (Optional)
```bash
python manage.py createsuperuser
```

### Step 4: Run Server
```bash
python manage.py runserver
```

### Step 5: Open Browser
Go to: **http://127.0.0.1:8000/**

---

## 📝 First Steps After Login

1. **Create Categories**: Go to "Categories" → Add categories like "Food", "Transport", "Bills"
2. **Add Expenses**: Go to "Add Expense" → Fill in the form
3. **View Dashboard**: See your monthly totals and charts
4. **View All Expenses**: Filter and manage all your expenses

---

## ✅ Verify Installation

If everything is set up correctly, you should see:
- ✅ Login page at http://127.0.0.1:8000/
- ✅ Registration form works
- ✅ Dashboard loads after login
- ✅ Charts display correctly
- ✅ Can add categories and expenses

---

## 🐛 Common Issues

**"No module named 'django'"**
→ Run: `pip install -r requirements.txt`

**"Table doesn't exist"**
→ Run: `python manage.py migrate`

**Charts not showing**
→ Check browser console (F12) for errors
→ Ensure internet connection (CDN resources)

---

**Need help?** Check the full README.md for detailed documentation.

