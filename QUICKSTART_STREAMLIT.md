# 🚀 Quick Start - Chikki Companion (Streamlit Edition)

## ⚡ Get Running in 3 Steps

### Step 1️⃣ - Install (30 seconds)
```bash
pip install -r requirements_streamlit.txt
```

### Step 2️⃣ - Run (5 seconds)
```bash
streamlit run chikki_app.py
```

### Step 3️⃣ - Login (10 seconds)
Use any of these credentials:

**Admin:**
- `admin@example.com` / `admin123`

**User:**
- `aarav@example.com` / `user123`

---

## 📱 What You See

### After Login as Admin
You'll see **2 tabs**:

#### Tab 1: User Dashboard 👤
- Customize companion name, personality, avatar
- Set language and timezone
- View subscription plan and credits
- Configure API and custom prompts

#### Tab 2: Admin Dashboard 🛠️
- View all users in the system
- Search and filter users
- Monitor system health and analytics
- See user feedback and recent events

### After Login as User
You'll see **1 tab**:

#### User Dashboard 👤
- Same customization options as admins
- No access to admin features

---

## 🔑 Demo Accounts

### Admin (Full Access)
```
Email:    admin@example.com
Password: admin123

Email:    adminuser@example.com
Password: admin456
```

### Users (Dashboard Only)
```
Email:    aarav@example.com
Password: user123

Email:    priya@example.com
Password: user456

Email:    john@example.com
Password: user789
```

---

## 💾 Database

The app automatically creates `chikki_companion.db` in the same directory.

### Reset Database
Delete the file and run again:
```bash
rm chikki_companion.db  # Mac/Linux
del chikki_companion.db # Windows
```

---

## ✨ Features Overview

✅ **Authentication**
- Email/password login
- JWT tokens (24-hour expiration)
- Secure password hashing

✅ **User Dashboard**
- Customize companion
- Manage settings
- View subscription
- Configure API

✅ **Admin Dashboard**
- User management
- System analytics
- Health monitoring
- Feedback tracking

✅ **Database**
- SQLite (embedded)
- Users table
- Settings table
- Analytics table
- Feedback table

---

## 🎯 Try This

1. **Login as Admin:**
   - `admin@example.com` / `admin123`
   - Click "Admin Dashboard" tab
   - See all users in the system
   - View analytics and feedback

2. **Customize Companion:**
   - In User Dashboard tab
   - Change companion name to "Nova"
   - Change personality to "Cheeky"
   - Change avatar to "Cyber Punk"
   - Click "Save Settings"

3. **View Changes:**
   - Settings are saved to SQLite database
   - Run app again and login
   - Your settings are still there!

4. **Logout:**
   - Click "Logout" button in sidebar
   - Back to login page
   - Try different credentials

---

## 🛠️ Under the Hood

### All in One File
```
chikki_app.py
├── Database Layer (SQLite)
├── Authentication (JWT)
├── Business Logic (Settings, Analytics)
├── UI Components (Streamlit)
└── Session Management
```

### How It Works
1. User logs in with email/password
2. Password checked against SHA-256 hash
3. JWT token created and stored in session
4. User sees dashboard based on role
5. All settings saved to SQLite
6. Token verified on each action

---

## 🚨 Common Issues

### "Command not found: streamlit"
```bash
pip install streamlit
```

### "ModuleNotFoundError: No module named 'jwt'"
```bash
pip install PyJWT
```

### "Port 8501 already in use"
```bash
streamlit run chikki_app.py --server.port 9999
```

### "Can't log in with demo credentials"
- Check spelling
- Try a different account
- Delete `chikki_companion.db` and restart

### Settings don't save
- Check the form submission worked
- Look for error messages at top of page
- Check browser console (F12)

---

## 📚 File Structure

```
.
├── chikki_app.py                 # Main app (everything!)
├── requirements_streamlit.txt    # Python packages
├── chikki_companion.db           # Database (auto-created)
├── README_STREAMLIT.md          # Full documentation
└── QUICKSTART.md                # This file
```

---

## 💡 Tips & Tricks

### Keyboard Shortcuts
- Press `R` - Rerun the app
- Press `C` - Clear cache
- Press `F11` - Fullscreen
- Press `K` - Keyboard shortcuts

### Development
- Edit code and save
- Streamlit auto-reloads
- Check logs in terminal
- Use `st.write()` for debugging

### Customization
- Edit hardcoded values at top of file
- Add new users to demo data
- Change colors/emojis
- Modify database schema

---

## 🔐 Security

### Current Setup
- ✅ Passwords hashed (SHA-256)
- ✅ JWT tokens (24-hour expiration)
- ✅ Role-based access control
- ✅ Session validation

### For Production
- Change JWT_SECRET
- Use bcrypt for passwords
- Add input validation
- Enable HTTPS
- Add rate limiting
- Use environment variables
- Enable database encryption

---

## 🎓 What You Can Learn

This app teaches you:

1. **Streamlit** - Interactive web apps in Python
2. **SQLite** - Embedded database operations
3. **JWT** - Token-based authentication
4. **Password Security** - Hashing and validation
5. **Session Management** - Maintaining user state
6. **Role-Based Access** - Different features per role
7. **Form Handling** - User input and validation
8. **Database Design** - Schema and relationships

---

## 🚀 Next Steps

### Run the App
```bash
streamlit run chikki_app.py
```

### Explore Features
- Log in as admin and user
- Try customizing settings
- View admin analytics
- Search users
- Adjust sliders and dropdowns

### Customize It
- Add new users to `add_sample_data()`
- Modify dashboard sections
- Add new database tables
- Change colors and emojis
- Add new features

### Deploy It
- Run on Streamlit Cloud
- Deploy to AWS/GCP/Azure
- Run on your own server
- Share with others

---

## 📞 Help

### Check Logs
Look at terminal output for error messages

### Read Full Docs
See `README_STREAMLIT.md` for complete documentation

### Try Examples
Use demo accounts to explore features

### Reset Everything
Delete `chikki_companion.db` and restart

---

## ✅ Checklist

Before running:
- [ ] Python 3.7+ installed
- [ ] `pip install -r requirements_streamlit.txt` done
- [ ] `chikki_app.py` in current directory
- [ ] Terminal open in project directory

After running:
- [ ] App opens in browser
- [ ] Can log in with demo credentials
- [ ] Dashboard displays correctly
- [ ] Can save settings
- [ ] Can logout and login again

---

## 🎉 You're Ready!

Everything is set up and ready to go. Just run:

```bash
streamlit run chikki_app.py
```

Then open your browser and start using the dashboard!

**Enjoy! 🚀**
