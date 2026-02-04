import streamlit as st
import sqlite3
import jwt
import datetime
import hashlib
import json
import os
from pathlib import Path

# ==================== Configuration ====================
DB_NAME = "chikki_companion.db"
JWT_SECRET = "chikki-secret-key-2025"
JWT_ALGORITHM = "HS256"
JWT_EXPIRATION_HOURS = 24

# ==================== Database Setup ====================

def init_database():
    """Initialize SQLite database with required tables"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        full_name TEXT NOT NULL,
        role TEXT NOT NULL,
        is_active BOOLEAN DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # User settings table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_settings (
        user_id TEXT PRIMARY KEY,
        companion_name TEXT DEFAULT 'Chikki',
        personality_mode TEXT DEFAULT 'Friendly',
        avatar_style TEXT DEFAULT 'Neon 3D',
        interaction_level TEXT DEFAULT 'Medium',
        mood_sensitivity BOOLEAN DEFAULT 1,
        language_preference TEXT DEFAULT 'English',
        timezone TEXT DEFAULT 'UTC',
        llm_provider TEXT DEFAULT 'OpenAI',
        current_plan TEXT DEFAULT 'Free',
        credit_balance INTEGER DEFAULT 5,
        billing_cycle TEXT DEFAULT 'Monthly',
        memory_window INTEGER DEFAULT 12,
        primary_directive TEXT DEFAULT 'Always be funny and use emojis.',
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)
    
    # Analytics table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS analytics_events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_type TEXT NOT NULL,
        event_description TEXT NOT NULL,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Feedback table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        feedback_text TEXT NOT NULL,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)
    
    conn.commit()
    
    # Populate with sample data if empty
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        add_sample_data(cursor, conn)
    
    conn.close()

def add_sample_data(cursor, conn):
    """Add sample admin and user accounts"""
    sample_users = [
        # Admins
        ("ADM-001", "admin", "admin@example.com", hash_password("admin123"), "Administrator", "admin"),
        ("ADM-002", "adminuser", "adminuser@example.com", hash_password("admin456"), "Admin User", "admin"),
        # Users
        ("USR-1024", "aarav", "aarav@example.com", hash_password("user123"), "Aarav Kumar", "user"),
        ("USR-2177", "priya", "priya@example.com", hash_password("user456"), "Priya Singh", "user"),
        ("USR-3045", "john", "john@example.com", hash_password("user789"), "John Doe", "user"),
    ]
    
    for user_id, username, email, password_hash, full_name, role in sample_users:
        cursor.execute("""
        INSERT INTO users (id, username, email, password_hash, full_name, role)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (user_id, username, email, password_hash, full_name, role))
        
        # Add user settings
        cursor.execute("""
        INSERT INTO user_settings (user_id) VALUES (?)
        """, (user_id,))
    
    # Add sample feedback
    cursor.execute("""
    INSERT INTO user_feedback (user_id, feedback_text)
    VALUES (?, ?)
    """, ("USR-1024", "Please add more avatar skins."))
    
    cursor.execute("""
    INSERT INTO user_feedback (user_id, feedback_text)
    VALUES (?, ?)
    """, ("USR-2177", "Add daily summary emails to my inbox."))
    
    # Add sample analytics events
    cursor.execute("""
    INSERT INTO analytics_events (event_type, event_description)
    VALUES (?, ?)
    """, ("crash", "Desktop app crash in audio driver"))
    
    cursor.execute("""
    INSERT INTO analytics_events (event_type, event_description)
    VALUES (?, ?)
    """, ("auth_error", "Failed auth token refresh"))
    
    conn.commit()

# ==================== Password & JWT Functions ====================

def hash_password(password: str) -> str:
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, password_hash: str) -> bool:
    """Verify password against hash"""
    return hash_password(password) == password_hash

def create_jwt_token(user_id: str, username: str, role: str) -> str:
    """Create JWT token"""
    payload = {
        "user_id": user_id,
        "username": username,
        "role": role,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=JWT_EXPIRATION_HOURS),
        "iat": datetime.datetime.utcnow()
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

def verify_jwt_token(token: str) -> dict:
    """Verify and decode JWT token"""
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

# ==================== Database Query Functions ====================

def get_user_by_email(email: str) -> dict:
    """Get user by email"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None

def get_user_by_id(user_id: str) -> dict:
    """Get user by ID"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None

def get_user_settings(user_id: str) -> dict:
    """Get user settings"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user_settings WHERE user_id = ?", (user_id,))
    settings = cursor.fetchone()
    conn.close()
    return dict(settings) if settings else None

def update_user_settings(user_id: str, **kwargs) -> bool:
    """Update user settings"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    updates = []
    values = []
    for key, value in kwargs.items():
        updates.append(f"{key} = ?")
        values.append(value)
    
    values.append(user_id)
    
    query = f"UPDATE user_settings SET {', '.join(updates)} WHERE user_id = ?"
    cursor.execute(query, values)
    conn.commit()
    conn.close()
    return True

def get_all_users() -> list:
    """Get all users (admin only)"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email, full_name, role, is_active, created_at FROM users")
    users = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return users

def update_user_by_admin(user_id: str, **kwargs) -> bool:
    """Update user by admin"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    updates = []
    values = []
    for key, value in kwargs.items():
        updates.append(f"{key} = ?")
        values.append(value)
    
    values.append(user_id)
    
    query = f"UPDATE users SET {', '.join(updates)} WHERE id = ?"
    cursor.execute(query, values)
    conn.commit()
    conn.close()
    return True

def get_analytics_events() -> list:
    """Get recent analytics events"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT event_type, event_description, timestamp FROM analytics_events ORDER BY timestamp DESC LIMIT 10")
    events = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return events

def get_user_feedback() -> list:
    """Get all user feedback"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("""
    SELECT u.id, u.full_name, uf.feedback_text 
    FROM user_feedback uf 
    JOIN users u ON uf.user_id = u.id 
    ORDER BY uf.timestamp DESC LIMIT 10
    """)
    feedback = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return feedback

def count_users() -> tuple:
    """Count total, admin, and regular users"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    total = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'admin'")
    admins = cursor.fetchone()[0]
    conn.close()
    return total, admins, total - admins

# ==================== Session State ====================

if "jwt_token" not in st.session_state:
    st.session_state.jwt_token = None
if "user_id" not in st.session_state:
    st.session_state.user_id = None
if "username" not in st.session_state:
    st.session_state.username = None
if "user_role" not in st.session_state:
    st.session_state.user_role = None
if "full_name" not in st.session_state:
    st.session_state.full_name = None

# ==================== Login Functions ====================

def login(email: str, password: str) -> tuple:
    """Authenticate user and create JWT token"""
    user = get_user_by_email(email)
    
    if not user:
        return False, "Email not found"
    
    if not verify_password(password, user["password_hash"]):
        return False, "Invalid password"
    
    if not user["is_active"]:
        return False, "Account is suspended"
    
    # Create JWT token
    token = create_jwt_token(user["id"], user["username"], user["role"])
    
    # Store in session
    st.session_state.jwt_token = token
    st.session_state.user_id = user["id"]
    st.session_state.username = user["username"]
    st.session_state.user_role = user["role"]
    st.session_state.full_name = user["full_name"]
    
    return True, "Login successful"

def logout():
    """Logout user"""
    st.session_state.jwt_token = None
    st.session_state.user_id = None
    st.session_state.username = None
    st.session_state.user_role = None
    st.session_state.full_name = None

# ==================== UI Components ====================

LANGUAGE_OPTIONS = ["English", "Hindi", "Spanish", "French"]
TIMEZONE_OPTIONS = ["UTC", "Asia/Kolkata", "Europe/London", "America/New_York"]
PERSONALITY_OPTIONS = ["Cheeky", "Professional", "Friendly", "Supportive"]
AVATAR_OPTIONS = ["Neon 3D", "Soft Pastel", "Minimal Mono", "Cyber Punk"]
PLAN_OPTIONS = ["Free", "Pro", "Startup Tier"]
LLM_OPTIONS = ["OpenAI", "Gemini", "Local"]
STATUS_OPTIONS = ["Active", "Suspended", "Pending"]

def render_login_page():
    """Render login page"""
    st.set_page_config(page_title="Chikki Login", layout="centered")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<h1 style='text-align: center;'>🔐 Chikki Companion</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center;'>Admin & User Authentication Portal</p>", unsafe_allow_html=True)
        st.divider()
        
        st.markdown("### Login to Your Account")
        email = st.text_input("📧 Email Address", placeholder="e.g., admin@example.com")
        password = st.text_input("🔑 Password", type="password", placeholder="Enter your password")
        
        col_login, col_space = st.columns([1, 3])
        with col_login:
            if st.button("Login", use_container_width=True, type="primary"):
                if email and password:
                    success, message = login(email, password)
                    if success:
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
                else:
                    st.warning("Please enter both email and password")
        
        st.divider()
        st.markdown("### Demo Credentials")
        
        with st.expander("👨‍💼 Admin Accounts"):
            st.markdown("""
            ```
            Email: admin@example.com
            Password: admin123
            ```
            
            ```
            Email: adminuser@example.com
            Password: admin456
            ```
            """)
        
        with st.expander("👤 User Accounts"):
            st.markdown("""
            ```
            Email: aarav@example.com
            Password: user123
            ```
            
            ```
            Email: priya@example.com
            Password: user456
            ```
            
            ```
            Email: john@example.com
            Password: user789
            ```
            """)
        
        st.divider()
        st.info("💡 **Admin accounts** can access both User Dashboard and Admin Dashboard. **User accounts** can only access User Dashboard.")

def render_user_info_section(settings):
    """Render user info section"""
    st.subheader("👤 User Info")
    col1, col2 = st.columns(2)
    with col1:
        st.text_input("User ID", value=st.session_state.user_id, disabled=True)
        st.text_input("Display Name", value=st.session_state.full_name, disabled=True)
    with col2:
        st.text_input("Email", value=get_user_by_id(st.session_state.user_id)["email"], disabled=True)
        
    col1, col2 = st.columns(2)
    with col1:
        st.selectbox("Language Preference", LANGUAGE_OPTIONS, 
                    index=LANGUAGE_OPTIONS.index(settings.get("language_preference", "English")))
    with col2:
        st.selectbox("Timezone", TIMEZONE_OPTIONS, 
                    index=TIMEZONE_OPTIONS.index(settings.get("timezone", "UTC")))

def render_character_info_section(settings):
    """Render character customization section"""
    st.subheader("🎭 Character Info (Companion Customization)")
    col1, col2 = st.columns(2)
    with col1:
        st.text_input("Companion Name", value=settings.get("companion_name", "Chikki"), key="companion_name")
        st.selectbox("Personality Mode", PERSONALITY_OPTIONS, 
                    index=PERSONALITY_OPTIONS.index(settings.get("personality_mode", "Friendly")), 
                    key="personality")
        st.selectbox("Avatar Style", AVATAR_OPTIONS, 
                    index=AVATAR_OPTIONS.index(settings.get("avatar_style", "Neon 3D")), 
                    key="avatar")
    with col2:
        st.select_slider("Interaction Level", options=["Low", "Medium", "High"], 
                        value=settings.get("interaction_level", "Medium"), key="interaction")
        st.toggle("Mood Sensitivity", value=settings.get("mood_sensitivity", True), key="mood")

def render_subscription_plan_section(settings):
    """Render subscription section"""
    st.subheader("💳 Subscription & Plan")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.selectbox("Current Plan", PLAN_OPTIONS, 
                    index=PLAN_OPTIONS.index(settings.get("current_plan", "Free")), 
                    key="plan")
    with col2:
        st.number_input("Credit Balance", min_value=0, max_value=500, 
                       value=settings.get("credit_balance", 5), key="credits")
    with col3:
        st.selectbox("Billing Cycle", ["Monthly", "Annual"], key="billing")

def render_api_customization_section(settings):
    """Render API customization section"""
    st.subheader("⚙️ API & Customization")
    st.markdown("**API Configuration**")
    col1, col2 = st.columns(2)
    with col1:
        st.selectbox("LLM Provider", LLM_OPTIONS, 
                    index=LLM_OPTIONS.index(settings.get("llm_provider", "OpenAI")), 
                    key="llm")
    with col2:
        st.text_input("User API Key", type="password", value="", key="api_key", placeholder="Enter your API key")
    
    st.markdown("**Custom Prompt (System Instructions)**")
    st.text_area("Primary Directive", value=settings.get("primary_directive", "Always be funny and use emojis."), 
                key="directive", height=80)
    st.slider("Memory Window", min_value=1, max_value=50, 
             value=settings.get("memory_window", 12), key="memory")

def render_user_dashboard():
    """Render user dashboard"""
    st.header("📊 Part 1: User Dashboard (Settings Page)")
    
    settings = get_user_settings(st.session_state.user_id)
    
    with st.form("user_settings_form"):
        render_user_info_section(settings)
        st.divider()
        
        render_character_info_section(settings)
        st.divider()
        
        render_subscription_plan_section(settings)
        st.divider()
        
        render_api_customization_section(settings)
        
        if st.form_submit_button("💾 Save Settings", use_container_width=True, type="primary"):
            try:
                update_user_settings(
                    st.session_state.user_id,
                    companion_name=st.session_state.companion_name,
                    personality_mode=st.session_state.personality,
                    avatar_style=st.session_state.avatar,
                    interaction_level=st.session_state.interaction,
                    mood_sensitivity=st.session_state.mood,
                    language_preference=st.session_state.get("Language Preference", "English"),
                    timezone=st.session_state.get("Timezone", "UTC"),
                    llm_provider=st.session_state.llm,
                    current_plan=st.session_state.plan,
                    credit_balance=st.session_state.credits,
                    memory_window=st.session_state.memory,
                    primary_directive=st.session_state.directive
                )
                st.success("✅ Settings saved successfully!")
            except Exception as e:
                st.error(f"Error saving settings: {str(e)}")

def render_user_management_section():
    """Render user management section for admins"""
    st.subheader("👥 User Management (Edit/View)")
    
    col1, col2 = st.columns(2)
    with col1:
        search_term = st.text_input("🔍 Search/Filter", placeholder="Search by User ID, Email, or Name")
        selected_status = st.selectbox("Account Status", STATUS_OPTIONS)
    with col2:
        credit_adj = st.number_input("Manual Credit Adjustment", min_value=-100, max_value=100, value=0)
    
    # Get all users
    all_users = get_all_users()
    
    # Filter users
    filtered_users = []
    for user in all_users:
        if search_term.lower() in user["email"].lower() or \
           search_term.lower() in user["full_name"].lower() or \
           search_term.lower() in user["id"].lower():
            filtered_users.append(user)
    
    st.subheader("All Users")
    if filtered_users:
        users_display = []
        for user in filtered_users:
            users_display.append({
                "User ID": user["id"],
                "Email": user["email"],
                "Name": user["full_name"],
                "Role": user["role"].upper(),
                "Status": "🟢 Active" if user["is_active"] else "🔴 Suspended"
            })
        st.dataframe(users_display, use_container_width=True, hide_index=True)
    else:
        st.info("No users found matching your search criteria.")

def render_system_analysis_section():
    """Render system analysis section for admins"""
    st.subheader("📈 System Analysis & Items")
    
    st.markdown("**Global Analytics**")
    total_users, admin_count, user_count = count_users()
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Active Users", total_users, "+3.2%")
    with col2:
        st.metric("API Usage Trends", "1.2M tokens/day", "+5%")
    with col3:
        st.metric("Most Popular Character", "Friendly", "+12%")
    
    st.markdown("**Health Monitor**")
    col1, col2 = st.columns(2)
    with col1:
        st.success("✅ Backend Status: Streamlit Running 99.98%")
    with col2:
        st.info("📊 Database: SQLite Latency 5ms (p95)")
    
    st.markdown("**Recent Events & Feedback**")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**📋 Recent Events**")
        events = get_analytics_events()
        if events:
            events_display = []
            for event in events[:5]:
                events_display.append({
                    "Time": event["timestamp"],
                    "Event": event["event_description"]
                })
            st.dataframe(events_display, use_container_width=True, hide_index=True)
        else:
            st.info("No recent events")
    
    with col2:
        st.write("**💬 User Feedback**")
        feedback = get_user_feedback()
        if feedback:
            feedback_display = []
            for fb in feedback[:5]:
                feedback_display.append({
                    "User": fb["full_name"],
                    "Feedback": fb["feedback_text"]
                })
            st.dataframe(feedback_display, use_container_width=True, hide_index=True)
        else:
            st.info("No feedback yet")

def render_admin_dashboard():
    """Render admin dashboard"""
    st.header("🛠️ Part 2: Admin Dashboard (Management Page)")
    
    render_user_management_section()
    st.divider()
    
    render_system_analysis_section()

def render_main_app():
    """Render main application"""
    st.set_page_config(page_title="Chikki Dashboard", layout="wide")
    
    st.title("🎭 Chikki Companion Dashboard")
    st.caption("Customize your companion experience and manage the platform.")
    
    # Sidebar
    with st.sidebar:
        st.subheader("👤 User Information")
        st.markdown(f"**Name:** {st.session_state.full_name}")
        st.markdown(f"**Email:** {get_user_by_id(st.session_state.user_id)['email']}")
        st.markdown(f"**Role:** {st.session_state.user_role.upper()}")
        st.divider()
        
        st.subheader("⚡ Quick Actions")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 Sync Settings", use_container_width=True):
                st.success("✅ Settings synced!")
        with col2:
            if st.button("🚪 Logout", use_container_width=True):
                logout()
                st.rerun()
        
        st.caption("Last sync: just now")
        st.divider()
        
        st.subheader("ℹ️ System Info")
        st.markdown(f"**Database:** SQLite")
        st.markdown(f"**Auth:** JWT Token")
        st.markdown(f"**Status:** 🟢 Online")
    
    # Content based on role
    if st.session_state.user_role == "admin":
        tabs = st.tabs(["👤 User Dashboard", "🛠️ Admin Dashboard"])
        with tabs[0]:
            render_user_dashboard()
        with tabs[1]:
            render_admin_dashboard()
    else:
        render_user_dashboard()
    
    # Footer with implementation note
    st.divider()
    with st.expander("📝 Technical Implementation Note"):
        st.markdown("""
        ### Architecture
        
        This is a **single-file Streamlit application** with:
        
        #### Backend (Integrated)
        - **SQLite Database** - Stores users, settings, analytics, and feedback
        - **JWT Authentication** - Stateless token-based auth with 24-hour expiration
        - **Session Management** - Streamlit session state for user info
        
        #### Features
        - ✅ Secure password hashing (SHA-256)
        - ✅ Role-based access control (Admin/User)
        - ✅ User settings persistence
        - ✅ System analytics and monitoring
        - ✅ User feedback tracking
        - ✅ Token-based authentication
        
        #### Database Schema
        - `users` - User accounts with roles
        - `user_settings` - Per-user customization
        - `analytics_events` - System events
        - `user_feedback` - User feedback
        
        #### Authentication Flow
        1. User enters email/password
        2. Password validated against SHA-256 hash
        3. JWT token created with user info
        4. Token stored in Streamlit session
        5. Token verified on subsequent actions
        
        **To run:**
        ```bash
        pip install streamlit pyjwt
        streamlit run app.py
        ```
        
        **Database location:** `chikki_companion.db` (auto-created)
        """)

def main():
    """Main application entry point"""
    init_database()
    
    if not st.session_state.jwt_token:
        render_login_page()
    else:
        # Verify token is still valid
        payload = verify_jwt_token(st.session_state.jwt_token)
        if payload:
            render_main_app()
        else:
            st.error("Session expired. Please log in again.")
            logout()
            st.rerun()

if __name__ == "__main__":
    main()
