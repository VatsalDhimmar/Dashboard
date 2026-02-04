# 🎭 Chikki Companion Dashboard - Streamlit Edition

A complete **all-in-one Streamlit application** with SQLite backend and JWT authentication. No external API needed - everything runs in Python!

## ✨ Features

- ✅ **Streamlit Frontend** - Beautiful interactive dashboard
- ✅ **SQLite Backend** - Embedded database, no external server
- ✅ **JWT Authentication** - Secure token-based login (24-hour expiration)
- ✅ **Role-Based Access Control** - Admin and User roles
- ✅ **User Settings** - Customize companion, language, timezone, etc.
- ✅ **Admin Dashboard** - Manage users, view analytics, monitor system health
- ✅ **Sample Data** - Pre-populated with demo accounts
- ✅ **Single File** - Everything in one Python file, easy to run
- ✅ **No External API** - Completely self-contained

## 📦 What's Included

```
.
├── chikki_app.py                 # Complete Streamlit app (all-in-one)
├── requirements_streamlit.txt    # Python dependencies
├── README.md                     # This file
└── QUICKSTART.md                # Quick start guide
```

## 🚀 Quick Start (30 seconds)

### 1. Install Dependencies
```bash
pip install -r requirements_streamlit.txt
```

### 2. Run the App
```bash
streamlit run chikki_app.py
```

### 3. Login with Demo Credentials
- **Admin:** `admin@example.com` / `admin123`
- **User:** `aarav@example.com` / `user123`

That's it! 🎉

## 📋 Demo Credentials

### Admin Accounts (Full Access)
```
Email: admin@example.com
Password: admin123

Email: adminuser@example.com
Password: admin456
```

### User Accounts (Limited Access)
```
Email: aarav@example.com
Password: user123

Email: priya@example.com
Password: user456

Email: john@example.com
Password: user789
```

## 🏗️ Architecture

### Single-File Design
Everything is contained in `chikki_app.py`:
- **Database Layer** - SQLite operations
- **Authentication** - JWT token creation and validation
- **Business Logic** - User management, settings, analytics
- **UI Components** - Streamlit frontend
- **Session Management** - Streamlit session state

### Database Schema

#### users table
```sql
CREATE TABLE users (
    id TEXT PRIMARY KEY,
    username TEXT UNIQUE,
    email TEXT UNIQUE,
    password_hash TEXT,
    full_name TEXT,
    role TEXT,
    is_active BOOLEAN,
    created_at TIMESTAMP
)
```

#### user_settings table
```sql
CREATE TABLE user_settings (
    user_id TEXT PRIMARY KEY,
    companion_name TEXT,
    personality_mode TEXT,
    avatar_style TEXT,
    interaction_level TEXT,
    mood_sensitivity BOOLEAN,
    language_preference TEXT,
    timezone TEXT,
    llm_provider TEXT,
    current_plan TEXT,
    credit_balance INTEGER,
    billing_cycle TEXT,
    memory_window INTEGER,
    primary_directive TEXT
)
```

#### analytics_events table
```sql
CREATE TABLE analytics_events (
    id INTEGER PRIMARY KEY,
    event_type TEXT,
    event_description TEXT,
    timestamp TIMESTAMP
)
```

#### user_feedback table
```sql
CREATE TABLE user_feedback (
    id INTEGER PRIMARY KEY,
    user_id TEXT,
    feedback_text TEXT,
    timestamp TIMESTAMP
)
```

## 🔐 Authentication Flow

```
User enters email & password
           ↓
    Login button clicked
           ↓
Password verified (SHA-256 hash)
           ↓
JWT token created with user info
           ↓
Token stored in Streamlit session
           ↓
User redirected to dashboard
           ↓
Token verified on each interaction
           ↓
Appropriate dashboard shown (Admin/User)
```

## 👥 What Each Role Can Do

### Admin Role
- ✅ Access User Dashboard (customize companion, settings)
- ✅ Access Admin Dashboard
- ✅ View all users in system
- ✅ Search and filter users
- ✅ Edit user profiles and credit balance
- ✅ View system analytics and health
- ✅ See recent events and user feedback
- ✅ Monitor API usage trends

### User Role
- ✅ Access User Dashboard only
- ✅ Customize companion name, personality, avatar
- ✅ Set language preference and timezone
- ✅ View subscription plan and credit balance
- ✅ Configure API settings
- ✅ Set custom system prompts
- ✅ Manage memory window
- ✅ Cannot access admin features

## 📊 Dashboard Overview

### User Dashboard (All Users)
1. **User Info** - Profile, email, language, timezone
2. **Character Info** - Customize companion experience
3. **Subscription & Plan** - View plan type and credits
4. **API & Customization** - LLM provider, custom prompts

### Admin Dashboard (Admin Only)
1. **User Management** - Search, filter, edit users
2. **Global Analytics** - Active users, API usage, popular features
3. **Health Monitor** - Backend status, database latency
4. **Feedback/Logs** - Recent events and user feedback

## 🔧 How It Works

### Password Security
- Passwords are hashed using SHA-256
- Never stored in plain text
- Verified against hash during login

### JWT Tokens
- Created on successful login
- Contains user_id, username, role, expiration
- Expires after 24 hours
- Validated on each request
- Stored in Streamlit session state

### Database
- SQLite embedded database
- Automatically created on first run
- Populated with sample data
- All data persisted between sessions
- Located at `chikki_companion.db`

### Session Management
- Uses Streamlit `st.session_state`
- Stores JWT token, user_id, username, role, full_name
- Maintains login state during session
- Clears on logout

## 📝 Code Structure

### Main Sections

```python
# Configuration
JWT_SECRET, DB_NAME, etc.

# Database Setup
init_database()
add_sample_data()

# Password & JWT Functions
hash_password()
verify_password()
create_jwt_token()
verify_jwt_token()

# Database Query Functions
get_user_by_email()
get_user_by_id()
get_user_settings()
update_user_settings()
get_all_users()
etc.

# Session State
Initialize st.session_state variables

# Login Functions
login()
logout()

# UI Components
render_login_page()
render_user_dashboard()
render_admin_dashboard()
etc.

# Main
main()
```

## 🎨 Streamlit Features Used

- `st.set_page_config()` - Page configuration
- `st.columns()` - Layout management
- `st.form()` - Form handling
- `st.session_state` - Session management
- `st.tabs()` - Tab navigation
- `st.dataframe()` - Table display
- `st.selectbox()` - Dropdowns
- `st.text_input()` - Text fields
- `st.number_input()` - Number fields
- `st.toggle()` - Toggle switches
- `st.slider()` - Sliders
- `st.select_slider()` - Select sliders
- `st.button()` - Buttons
- `st.metric()` - Metrics display
- `st.expander()` - Collapsible sections
- `st.divider()` - Visual dividers
- `st.success()`, `st.error()`, `st.info()`, `st.warning()` - Messages

## 🗄️ Database File

The SQLite database is stored at:
```
chikki_companion.db
```

### To Reset Database
Simply delete the `chikki_companion.db` file and run the app again. It will be recreated with sample data.

```bash
rm chikki_companion.db  # Mac/Linux
del chikki_companion.db # Windows
```

## 🚨 Security Notes

### Current Demo Setup
- ⚠️ Default JWT_SECRET is hardcoded
- ⚠️ Passwords hashed with SHA-256 (not bcrypt)
- ⚠️ No rate limiting
- ⚠️ No input validation
- ⚠️ Database in plain text

### For Production
1. Change `JWT_SECRET` to strong random value
2. Use bcrypt for password hashing
3. Add input validation and sanitization
4. Implement rate limiting
5. Use environment variables for secrets
6. Add logging and monitoring
7. Use proper database with encryption
8. Implement CSRF protection
9. Add session timeout
10. Use HTTPS for all communications

## 🛠️ Customization

### Add New User
Edit `add_sample_data()` in the code:

```python
sample_users = [
    ("NEW-ID", "username", "email@example.com", hash_password("password"), "Full Name", "role"),
]
```

### Change JWT Expiration
```python
JWT_EXPIRATION_HOURS = 24  # Change this value
```

### Change JWT Secret
```python
JWT_SECRET = "your-new-secret-key"  # Change this in production!
```

### Add New Settings Field
1. Add column to `user_settings` table in `init_database()`
2. Add to form in `render_api_customization_section()`
3. Include in `update_user_settings()` call

## 📚 Dependencies

- **streamlit** (1.28.1+) - Web framework
- **PyJWT** (2.8.1+) - JWT token handling

Both use Python standard library for:
- `sqlite3` - Database
- `jwt` - Token creation/verification
- `hashlib` - Password hashing
- `datetime` - Date/time handling
- `json` - JSON handling
- `os` - OS operations

No external APIs or servers needed!

## 🚀 Running the App

### First Time
```bash
pip install -r requirements_streamlit.txt
streamlit run chikki_app.py
```

### Subsequent Times
```bash
streamlit run chikki_app.py
```

### With Custom Port
```bash
streamlit run chikki_app.py --server.port 8501
```

### With Custom Database Location
Edit line in code:
```python
DB_NAME = "path/to/database.db"
```

## 📖 Streamlit Tips

- Press `R` to rerun the app
- Press `C` to clear cache
- Edit code and save - Streamlit auto-reloads
- Check browser console for JavaScript errors
- Use `st.write()` for quick debugging
- Cache expensive operations with `@st.cache_data`

## 🐛 Troubleshooting

### App won't start
```bash
pip install --upgrade streamlit PyJWT
```

### Can't log in
- Check email spelling
- Check password spelling
- Try other demo accounts
- Delete `chikki_companion.db` to reset database

### Settings not saving
- Check browser console for errors
- Ensure form submission worked
- Check `chikki_companion.db` exists

### Port already in use
```bash
streamlit run chikki_app.py --server.port 9999
```

### Out of memory
- Streamlit caches data by default
- Clear cache: `streamlit cache clear`
- Or press `C` in app

## 📊 Example Usage

### As Admin
1. Log in with `admin@example.com` / `admin123`
2. See two tabs: User Dashboard and Admin Dashboard
3. In Admin Dashboard, view all users and analytics
4. In User Dashboard, customize your companion
5. Click "Save Settings" to persist changes

### As User
1. Log in with `aarav@example.com` / `user123`
2. See only User Dashboard tab
3. Customize companion, language, timezone
4. View subscription plan and credits
5. Configure API settings
6. Cannot access admin features

## 🎓 Learning Resources

- **Streamlit Docs**: https://docs.streamlit.io
- **PyJWT Docs**: https://pyjwt.readthedocs.io
- **SQLite Docs**: https://www.sqlite.org/docs.html
- **JWT Basics**: https://jwt.io/introduction

## 📝 License

This project is provided as-is for educational and development purposes.

## ✅ Feature Checklist

- ✅ Streamlit UI
- ✅ SQLite database
- ✅ JWT authentication
- ✅ Role-based access control
- ✅ User profile management
- ✅ Companion customization
- ✅ Admin dashboard
- ✅ System analytics
- ✅ User feedback tracking
- ✅ Password hashing
- ✅ Session management
- ✅ Sample data
- ✅ Single file deployment
- ✅ No external APIs
- ✅ Beautiful UI with emojis
- ✅ Responsive design

## 🎉 That's It!

You now have a complete, self-contained Chikki Companion Dashboard application running entirely in Python with Streamlit and SQLite. No microservices, no external APIs, no DevOps needed!

**Enjoy your app! 🚀**
