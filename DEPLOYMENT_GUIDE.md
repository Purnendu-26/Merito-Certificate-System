# 🚀 Deployment Guide - GitHub & Render

## 📋 Pre-Deployment Checklist

### 1. Verify Your Project Structure
```
merito/
├── app.py                          # Main Flask app
├── config.py                       # Configuration
├── requirements.txt                # Dependencies
├── .env                           # Environment variables (NOT committed)
├── .gitignore                     # Git ignore file
├── services/
│   ├── db.py
│   ├── gemini_service.py
│   └── email_service.py
├── templates/                     # HTML templates
├── static/                        # CSS, JS, images
├── utils/                         # Utility functions
└── README.md                      # Project documentation
```

### 2. Create Required Files

We need to create a few files for deployment:

---

## 📝 Step 1: Create Deployment Files

### Create `Procfile` (for Render)
This tells Render how to run your app.

```bash
# Create Procfile in project root
```

**Procfile content:**
```
web: gunicorn app:app
```

### Create `runtime.txt` (optional, specifies Python version)
```
python-3.11.0
```

### Update `requirements.txt`
Add gunicorn for production:
```
gunicorn==21.2.0
```

---

## 🔐 Step 2: Prepare Environment Variables

### Create `.env.example` (template for others)
```env
# MongoDB
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/database

# Admin
SECRET_KEY=your-secret-key-here
ADMIN_SPECIAL_KEY=your-admin-key-here

# Gemini AI
GEMINI_API_KEY=your-gemini-api-key

# Email (SMTP)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_DEFAULT_SENDER=your-email@gmail.com

# Certificate
CERTIFICATE_NUMBER_PREFIX=001
```

---

## 📦 Step 3: Upload to GitHub

### Initialize Git (if not already done)
```bash
# Navigate to your project folder
cd P:\Projects\Merito_final

# Initialize git
git init

# Add all files
git add .

# First commit
git commit -m "Initial commit - Merito Certificate Management System"
```

### Create GitHub Repository

1. Go to https://github.com/
2. Click **"New repository"**
3. Repository name: `merito-certificate-system`
4. Description: `AI-powered certificate management system with email delivery`
5. Choose **Private** or **Public**
6. **Don't** initialize with README (you already have one)
7. Click **"Create repository"**

### Push to GitHub
```bash
# Add remote repository
git remote add origin https://github.com/YOUR-USERNAME/merito-certificate-system.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Verify Upload
1. Refresh your GitHub repository page
2. You should see all your files
3. **Verify `.env` is NOT uploaded** (should be in .gitignore)

---

## 🌐 Step 4: Deploy to Render

### Create Render Account
1. Go to https://render.com/
2. Sign up with GitHub account
3. Authorize Render to access your repositories

### Create New Web Service

1. Click **"New +"** → **"Web Service"**
2. Connect your GitHub repository
3. Select `merito-certificate-system`

### Configure Web Service

**Basic Settings:**
- **Name:** `merito-certificate-system`
- **Region:** Choose closest to your users
- **Branch:** `main`
- **Root Directory:** Leave empty
- **Runtime:** `Python 3`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`

**Instance Type:**
- **Free** (for testing)
- **Starter** ($7/month - recommended for production)

### Add Environment Variables

Click **"Environment"** tab and add these variables:

```
SECRET_KEY = your-secret-key-here
MONGO_URI = mongodb+srv://username:password@cluster.mongodb.net/database
ADMIN_SPECIAL_KEY = your-admin-key-here
GEMINI_API_KEY = your-gemini-api-key
MAIL_SERVER = smtp.gmail.com
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = your-email@gmail.com
MAIL_PASSWORD = your-app-password
MAIL_DEFAULT_SENDER = your-email@gmail.com
CERTIFICATE_NUMBER_PREFIX = 001
```

**Important:** Use your actual values, not placeholders!

### Deploy

1. Click **"Create Web Service"**
2. Render will:
   - Clone your repository
   - Install dependencies
   - Start your application
3. Wait 5-10 minutes for first deployment

### Get Your URL

Once deployed, you'll get a URL like:
```
https://merito-certificate-system.onrender.com
```

---

## ✅ Step 5: Verify Deployment

### Test Your Live Site

1. Open your Render URL
2. Test these features:
   - ✅ Landing page loads
   - ✅ Login modal works
   - ✅ Can create account
   - ✅ Dashboard loads
   - ✅ Can upload data
   - ✅ Can generate certificates
   - ✅ Email sending works

### Check Logs

If something doesn't work:
1. Go to Render dashboard
2. Click on your service
3. Click **"Logs"** tab
4. Look for error messages

---

## 🔧 Step 6: Configure MongoDB Atlas for Production

### Whitelist Render IP

1. Go to MongoDB Atlas: https://cloud.mongodb.com/
2. Click **"Network Access"**
3. Click **"Add IP Address"**
4. Click **"Allow Access from Anywhere"** (0.0.0.0/0)
5. Click **"Confirm"**

**Note:** For better security, you can whitelist specific Render IPs later.

---

## 📊 Step 7: Monitor Your Application

### Render Dashboard

Monitor:
- **Metrics:** CPU, Memory usage
- **Logs:** Application logs
- **Events:** Deployment history

### Set Up Alerts

1. Go to Render dashboard
2. Click **"Settings"**
3. Add notification email
4. Enable deployment notifications

---

## 🔄 Step 8: Update Your Application

### Make Changes Locally
```bash
# Make your changes
# Test locally first!

# Commit changes
git add .
git commit -m "Description of changes"

# Push to GitHub
git push origin main
```

### Auto-Deploy

Render will automatically:
1. Detect the push to GitHub
2. Pull latest code
3. Rebuild application
4. Deploy new version

**Deployment time:** 3-5 minutes

---

## 🎯 Production Best Practices

### 1. Use Environment Variables
Never hardcode:
- API keys
- Passwords
- Secret keys
- Database URLs

### 2. Enable HTTPS
Render provides free SSL certificates automatically!

### 3. Set Up Custom Domain (Optional)

1. Buy a domain (e.g., merito.com)
2. In Render, go to **"Settings"** → **"Custom Domains"**
3. Add your domain
4. Update DNS records as instructed

### 4. Monitor Performance

Watch for:
- Response times
- Error rates
- Memory usage
- Database connections

### 5. Regular Backups

**MongoDB Atlas:**
- Enable automatic backups
- Test restore process
- Keep backup schedule

### 6. Security Checklist

- [ ] `.env` not in repository
- [ ] Strong SECRET_KEY
- [ ] HTTPS enabled
- [ ] MongoDB IP whitelist configured
- [ ] Email app passwords used
- [ ] Admin special key is secret

---

## 🐛 Troubleshooting

### Issue: "Application failed to start"

**Check:**
1. Render logs for error messages
2. Verify all environment variables are set
3. Check `requirements.txt` is complete
4. Verify `Procfile` is correct

**Solution:**
```bash
# Test locally first
gunicorn app:app
```

### Issue: "Module not found"

**Solution:**
Add missing package to `requirements.txt`:
```bash
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update requirements"
git push
```

### Issue: "MongoDB connection timeout"

**Solution:**
1. Check MONGO_URI is correct
2. Whitelist 0.0.0.0/0 in MongoDB Atlas
3. Verify MongoDB cluster is active

### Issue: "Static files not loading"

**Solution:**
Render serves static files automatically. Verify:
```python
# In app.py
app = Flask(__name__, static_folder='static')
```

### Issue: "Email not sending"

**Solution:**
1. Verify SMTP environment variables
2. Check Gmail App Password is correct
3. Test with a simple email first

---

## 📈 Scaling Your Application

### Free Tier Limitations
- Spins down after 15 minutes of inactivity
- 750 hours/month free
- Slower cold starts

### Upgrade to Starter ($7/month)
- Always running
- Faster performance
- More memory
- Better for production

### Performance Tips

1. **Use MongoDB Indexes:**
```python
db.users.create_index("email", unique=True)
db.events.create_index("slug", unique=True)
```

2. **Optimize Images:**
- Compress uploaded images
- Use appropriate formats
- Limit file sizes

3. **Cache Static Files:**
Already handled by Flask/Render

4. **Monitor API Usage:**
- Gemini API quota
- Email sending limits
- MongoDB operations

---

## 🎉 Success Checklist

Your app is successfully deployed if:

- [ ] GitHub repository is created
- [ ] Code is pushed to GitHub
- [ ] Render service is created
- [ ] All environment variables are set
- [ ] Application is running
- [ ] Can access via Render URL
- [ ] Login/signup works
- [ ] Database operations work
- [ ] File uploads work
- [ ] Email sending works
- [ ] AI features work
- [ ] No errors in logs

---

## 📚 Useful Commands

### Git Commands
```bash
# Check status
git status

# Add all changes
git add .

# Commit changes
git commit -m "Your message"

# Push to GitHub
git push origin main

# Pull latest changes
git pull origin main

# View commit history
git log --oneline
```

### Local Testing
```bash
# Install dependencies
pip install -r requirements.txt

# Run locally
python app.py

# Test with gunicorn (production server)
gunicorn app:app
```

### Render CLI (Optional)
```bash
# Install Render CLI
npm install -g @render/cli

# Login
render login

# View logs
render logs

# Deploy manually
render deploy
```

---

## 🔗 Important Links

- **GitHub:** https://github.com/YOUR-USERNAME/merito-certificate-system
- **Render Dashboard:** https://dashboard.render.com/
- **MongoDB Atlas:** https://cloud.mongodb.com/
- **Your Live App:** https://merito-certificate-system.onrender.com

---

## 📞 Support Resources

### Documentation
- Render Docs: https://render.com/docs
- Flask Deployment: https://flask.palletsprojects.com/en/latest/deploying/
- MongoDB Atlas: https://docs.atlas.mongodb.com/

### Community
- Render Community: https://community.render.com/
- Stack Overflow: Tag with `render`, `flask`, `mongodb`

---

## 🎊 Congratulations!

Your Merito Certificate Management System is now live and accessible to the world! 🚀

**Next Steps:**
1. Share the URL with your team
2. Create admin accounts
3. Upload your first event
4. Generate certificates
5. Monitor performance
6. Gather user feedback

**Remember:**
- Keep your `.env` file secure
- Monitor your logs regularly
- Update dependencies periodically
- Backup your database
- Test before pushing to production

---

**Happy Deploying! 🎉**
