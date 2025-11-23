# 🎓 Merito - AI-Powered Certificate Management System

A modern, full-featured certificate management system with AI-powered event analysis and automated email delivery.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-brightgreen)
![AI](https://img.shields.io/badge/AI-Gemini-purple)

## ✨ Features

### 🎯 Core Features
- **Bulk Certificate Generation** - Generate hundreds of certificates in minutes
- **Winner Certificates** - Special certificates for competition winners
- **Event Management** - Create and manage events with QR codes
- **User Management** - Admin and student role-based access

### 🤖 AI-Powered
- **Gemini Vision API Integration** - Automatic text extraction from event posters
- **Multi-language Support** - Hindi and English OCR
- **Smart Summaries** - AI-generated student-friendly highlights
- **Key Topics Extraction** - Automatic topic identification

### 📧 Email Delivery
- **SMTP Integration** - Send certificates directly via email
- **Beautiful HTML Emails** - Professional email templates
- **Bulk Sending** - Email multiple certificates at once
- **Delivery Tracking** - Success/failure reporting

### 🎨 Modern UI/UX
- **Modal-Based Authentication** - No separate login pages
- **Tabbed Interface** - Organized certificate generation workflow
- **Loading Spinners** - Clear feedback during operations
- **Responsive Design** - Works on all devices
- **Error Handling** - User-friendly error modals

### 📊 Advanced Features
- **Coordinate Mapping** - Visual certificate field placement
- **Template Gallery** - Multiple certificate templates
- **Font Preview** - Visual font selection
- **Data Viewer** - Scrollable table for all attendees
- **Preview Modal** - Review before generating
- **QR Code Generation** - For event registration

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- MongoDB Atlas account
- Google Gemini API key (optional, for AI features)
- Gmail account (optional, for email features)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR-USERNAME/merito-certificate-system.git
cd merito-certificate-system
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables**
```bash
# Copy example env file
cp .env.example .env

# Edit .env with your credentials
```

4. **Run the application**
```bash
python app.py
```

5. **Open in browser**
```
http://127.0.0.1:5000
```

## 📋 Configuration

### Environment Variables

Create a `.env` file with:

```env
# MongoDB
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/database

# Security
SECRET_KEY=your-secret-key
ADMIN_SPECIAL_KEY=your-admin-key

# Gemini AI (Optional)
GEMINI_API_KEY=your-gemini-key

# Email (Optional)
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

See `.env.example` for complete configuration.

## 📚 Documentation

- **[Deployment Guide](DEPLOYMENT_GUIDE.md)** - Deploy to Render
- **[Testing Guide](TESTING_GUIDE.md)** - Complete testing instructions
- **[SMTP Setup](SMTP_SETUP_GUIDE.md)** - Email configuration
- **[Gemini Setup](GEMINI_SETUP_GUIDE.md)** - AI features setup
- **[Troubleshooting](TROUBLESHOOTING_GUIDE.md)** - Common issues

## 🛠️ Technology Stack

### Backend
- **Flask 3.0** - Python web framework
- **MongoDB** - NoSQL database
- **PyMongo** - MongoDB driver
- **Pandas** - Data processing
- **Pillow** - Image processing

### AI & Email
- **Google Gemini Vision** - AI-powered OCR and summarization
- **Flask-Mail** - Email sending
- **SMTP** - Email delivery

### Frontend
- **Tailwind CSS** - Modern UI framework
- **JavaScript** - Interactive features
- **Font Awesome** - Icons

## 📸 Screenshots

### Landing Page
Modern landing page with modal-based authentication.

### Dashboard
- **Admin Dashboard** - Event management, certificate generation
- **Student Dashboard** - View events, AI-generated highlights

### Certificate Generator
- **Tab 1:** Data & Template Setup
- **Tab 2:** Certificate Configuration
- Visual coordinate mapping
- Live preview modal

### Winner Certificates
- Add winners manually
- Email delivery option
- Custom templates

## 🎯 Use Cases

- **Educational Institutions** - Course completion certificates
- **Corporate Training** - Training certificates
- **Competitions** - Winner certificates
- **Events & Workshops** - Participation certificates
- **Online Courses** - Digital certificates

## 🔐 Security Features

- Password hashing with Werkzeug
- Email validation
- Role-based access control (Admin/Student)
- Environment variable configuration
- Secure file uploads
- HTTPS support (on Render)

## 📊 Performance

- Handles 100+ certificates in under 30 seconds
- Supports bulk email sending
- Optimized database queries
- Efficient file handling
- Responsive UI

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License.

## 👥 Authors

- **Your Name** - Initial work

## 🙏 Acknowledgments

- Google Gemini for AI capabilities
- MongoDB Atlas for database hosting
- Render for deployment platform
- Flask community for excellent documentation

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check documentation guides
- Review troubleshooting guide

## 🎉 Features Roadmap

- [ ] PDF certificate generation
- [ ] Certificate verification system
- [ ] Analytics dashboard
- [ ] Batch email scheduling
- [ ] Custom email templates
- [ ] Multi-language UI
- [ ] Mobile app

---

**Made with ❤️ for educational institutions**

*"It's not just about the certifications"*
