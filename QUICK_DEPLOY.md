# ⚡ Quick Deploy Commands

## 🚀 Deploy to GitHub & Render in 10 Minutes

### Step 1: Prepare Files (Already Done! ✅)
- [x] Procfile created
- [x] runtime.txt created
- [x] .gitignore updated
- [x] requirements.txt updated
- [x] .env.example created

### Step 2: Push to GitHub (5 minutes)

```bash
# Navigate to your project
cd P:\Projects\Merito_final

# Initialize git (if not done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Merito Certificate System"

# Create repository on GitHub first, then:
git remote add origin https://github.com/YOUR-USERNAME/merito-certificate-system.git

# Push
git branch -M main
git push -u origin main
```

### Step 3: Deploy to Render (5 minutes)

1. **Go to Render:** https://render.com/
2. **Sign up** with GitHub
3. **New Web Service** → Select your repository
4. **Configure:**
   - Name: `merito-certificate-system`
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn app:app`

5. **Add Environment Variables:**
```
SECRET_KEY = your-secret-key
MONGO_URI = your-mongodb-uri
ADMIN_SPECIAL_KEY = your-admin-key
GEMINI_API_KEY = your-gemini-key
MAIL_USERNAME = your-email@gmail.com
MAIL_PASSWORD = your-app-password
MAIL_SERVER = smtp.gmail.com
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_DEFAULT_SENDER = your-email@gmail.com
```

6. **Click "Create Web Service"**

### Step 4: Configure MongoDB Atlas

1. Go to https://cloud.mongodb.com/
2. **Network Access** → **Add IP Address**
3. **Allow Access from Anywhere** (0.0.0.0/0)
4. **Confirm**

### Step 5: Test Your Live Site! 🎉

Your app will be live at:
```
https://merito-certificate-system.onrender.com
```

---

## 🔄 Update Your App Later

```bash
# Make changes
# Test locally

# Commit and push
git add .
git commit -m "Description of changes"
git push origin main

# Render auto-deploys! ✨
```

---

## ✅ Deployment Checklist

- [ ] GitHub repository created
- [ ] Code pushed to GitHub
- [ ] Render account created
- [ ] Web service configured
- [ ] Environment variables added
- [ ] MongoDB IP whitelisted
- [ ] App is live and working
- [ ] Tested login/signup
- [ ] Tested certificate generation
- [ ] Tested email sending

---

## 🐛 Quick Troubleshooting

### App won't start?
Check Render logs for errors

### MongoDB timeout?
Whitelist 0.0.0.0/0 in MongoDB Atlas

### Email not working?
Verify SMTP credentials in environment variables

### Static files missing?
They're served automatically by Render

---

## 📞 Need Help?

Check these guides:
- **DEPLOYMENT_GUIDE.md** - Detailed instructions
- **TESTING_GUIDE.md** - How to test everything
- **TROUBLESHOOTING_GUIDE.md** - Fix common issues

---

**That's it! Your app is live! 🚀**
