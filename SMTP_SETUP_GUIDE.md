# SMTP Email Setup Guide

## 🚀 Quick Setup for Gmail

### Step 1: Enable 2-Factor Authentication
1. Go to your Google Account: https://myaccount.google.com/
2. Click **Security** in the left menu
3. Enable **2-Step Verification**

### Step 2: Generate App Password
1. Go to: https://myaccount.google.com/apppasswords
2. Select **Mail** and **Other (Custom name)**
3. Enter "Merito Certificate System"
4. Click **Generate**
5. Copy the 16-character password

### Step 3: Update .env File
```env
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-16-char-app-password
MAIL_DEFAULT_SENDER=your-email@gmail.com
```

### Step 4: Install Package
```bash
pip install Flask-Mail==0.9.1
```

### Step 5: Test Email
The system will send test emails when you generate certificates with email option enabled.

---

## 📧 Other Email Providers

### Outlook/Hotmail
```env
MAIL_SERVER=smtp-mail.outlook.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@outlook.com
MAIL_PASSWORD=your-password
```

### Yahoo Mail
```env
MAIL_SERVER=smtp.mail.yahoo.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@yahoo.com
MAIL_PASSWORD=your-app-password
```

### Custom SMTP Server
```env
MAIL_SERVER=smtp.yourdomain.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-username
MAIL_PASSWORD=your-password
```

---

## ✨ Features

### Email Template
- Beautiful HTML email with gradient header
- Certificate icon and congratulations message
- Professional formatting
- Attached certificate file

### Bulk Sending
- Send certificates to multiple students
- Progress tracking
- Success/failure reporting
- Error handling for each email

### Security
- Uses TLS encryption
- App passwords (not your main password)
- Secure SMTP connection

---

## 🎯 How It Works

### For Regular Certificates:
1. Generate certificates as usual
2. Check "Send via Email" option
3. System sends certificate to each student's email
4. Download ZIP as backup

### For Winner Certificates:
1. Enter winner details with email
2. Generate certificates
3. Option to send immediately or download
4. Each winner receives personalized email

---

## 📊 Email Content

### Subject Line:
```
🎓 Your Certificate - [Event Name]
```

### Email Body:
- Personalized greeting with student name
- Congratulations message
- Event name mentioned
- Certificate attached as PNG file
- Professional signature

---

## 🔧 Troubleshooting

### "Authentication failed"
- Check username and password
- Use App Password, not regular password
- Enable 2FA for Gmail

### "Connection timeout"
- Check MAIL_SERVER and MAIL_PORT
- Verify internet connection
- Check firewall settings

### "Emails not sending"
- Verify SMTP credentials
- Check email quota limits
- Test with single email first

### "Certificate not attached"
- Ensure certificate file exists
- Check file permissions
- Verify file path is correct

---

## 💡 Best Practices

1. **Test First**: Send test email to yourself
2. **Batch Size**: Send in batches of 50-100 for large groups
3. **Rate Limiting**: Add delays between emails if needed
4. **Backup**: Always download ZIP as backup
5. **Verify Emails**: Check email addresses are valid

---

## 🎨 Customization

### Change Email Template
Edit `services/email_service.py` → `send_certificate_email_html()` function

### Change Subject Line
Modify the `msg['Subject']` line in the email service

### Add CC/BCC
Add these lines after creating the message:
```python
msg['Cc'] = 'admin@example.com'
msg['Bcc'] = 'backup@example.com'
```

---

## 📈 Usage Statistics

The system tracks:
- Total emails sent
- Successful deliveries
- Failed deliveries
- Error messages for debugging

---

## ⚠️ Important Notes

1. **Gmail Limits**: 
   - Free: 500 emails/day
   - Workspace: 2000 emails/day

2. **App Passwords**:
   - Required for Gmail with 2FA
   - More secure than regular password
   - Can be revoked anytime

3. **Email Validation**:
   - System validates email format
   - Skips invalid emails
   - Reports errors clearly

---

## ✅ Ready to Use!

Once configured, the email feature will be available in:
- Certificate Generator (bulk certificates)
- Winner Certificates (individual winners)

Students will receive beautiful, professional emails with their certificates attached! 🎉
