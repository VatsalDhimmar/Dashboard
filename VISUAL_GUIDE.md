# 🎨 Chikki Companion Dashboard - Visual Guide

## 🗺️ Application Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                     Chikki Companion App                     │
│                    (Single Python File)                      │
└──────────────────────────────────────────────────────────────┘
                              │
            ┌─────────────────┼─────────────────┐
            │                 │                 │
            ▼                 ▼                 ▼
     ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
     │  Frontend   │   │   Backend   │   │  Database   │
     │ (Streamlit) │   │  (Python)   │   │  (SQLite)   │
     │             │   │             │   │             │
     │ - Login     │   │ - Auth      │   │ - Users     │
     │ - User DB   │   │ - JWT       │   │ - Settings  │
     │ - Admin DB  │   │ - Security  │   │ - Analytics │
     │ - Settings  │   │ - Logic     │   │ - Feedback  │
     │ - Forms     │   │             │   │             │
     └─────────────┘   └─────────────┘   └─────────────┘
             │                 │                 │
             └─────────────────┴─────────────────┘
                   (All in One File)
                  No External Servers
```

---

## 🔄 Complete Application Flow

```
START
  │
  ▼
┌──────────────────────┐
│  Init Database       │
│  (auto-create)       │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Check Session       │
│  (JWT Token Valid?)  │
└──────┬───────────────┘
       │
    ┌──┴──┐
    │     │
  NO│     │YES
    │     │
    ▼     ▼
┌────────────────┐   ┌─────────────────────┐
│  LOGIN PAGE    │   │  CHECK TOKEN        │
│                │   │  (verify_jwt_token) │
│ - Email input  │   └─────────┬───────────┘
│ - Password     │             │
│ - Demo creds   │        ┌────┴────┐
│ - Error msgs   │        │          │
└────┬───────────┘      VALID     EXPIRED
     │                    │          │
     │ Submit             │          ▼
     │                    │     ┌──────────┐
     ▼                    │     │ Logout   │
┌──────────────────────┐  │     │ Show     │
│ Validate Credentials │  │     │ Login    │
│                      │  │     └──────────┘
│ - Find user by email │  │
│ - Hash password      │  │
│ - Compare hashes     │  │
└────┬─────────────────┘  │
     │                    │
  ┌──┴────┐               │
  │        │               │
FAIL│      │SUCCESS        │
  │        │               │
  ▼        ▼               ▼
┌──────┐ ┌────────────────────────────┐
│Error │ │ CREATE JWT TOKEN           │
│Msg   │ │ - user_id                  │
└──────┘ │ - username                 │
         │ - role                     │
         │ - exp: 24 hours            │
         │                            │
         │ STORE IN SESSION:          │
         │ - st.session_state.jwt     │
         │ - st.session_state.role    │
         │ - st.session_state.user_id │
         │                            │
         │ REDIRECT TO APP            │
         └────────────┬───────────────┘
                      │
                      ▼
            ┌──────────────────────┐
            │ CHECK USER ROLE      │
            └──────┬───────────────┘
                   │
            ┌──────┴──────┐
            │             │
          ADMIN           USER
            │             │
            ▼             ▼
    ┌──────────────┐  ┌──────────────┐
    │ TWO TABS:    │  │ ONE TAB:     │
    │              │  │              │
    │ 1. User DB   │  │ 1. User DB   │
    │ 2. Admin DB  │  │              │
    └──────────────┘  └──────────────┘
            │             │
            └──────┬──────┘
                   │
                   ▼
          ┌──────────────────────┐
          │  DISPLAY DASHBOARD   │
          │                      │
          │  - User sidebar      │
          │  - Navigation tabs   │
          │  - Forms & controls  │
          │  - Data tables       │
          │  - Status indicators │
          └──────┬───────────────┘
                 │
        ┌────────┴─────────┐
        │                  │
        ▼                  ▼
    ┌─────────┐       ┌──────────────┐
    │ Logout  │       │ Save Settings│
    │         │       │              │
    │ - Clear │       │ - Validate   │
    │   token │       │ - Update DB  │
    │ - Clear │       │ - Show msg   │
    │   state │       │              │
    │ - Show  │       │ Persist to   │
    │   login │       │ SQLite       │
    └─────────┘       └──────────────┘
        │                     │
        └──────────┬──────────┘
                   │
                   ▼
              LOOP/REPEAT
```

---

## 📱 User Dashboard Layout

```
┌─────────────────────────────────────────────────────────┐
│                    🔐 Login Page                        │
├─────────────────────────────────────────────────────────┤
│                                                         │
│             📧 Email: ___________________               │
│             🔑 Password: ________________               │
│             [ Login Button ]                           │
│                                                         │
│             Demo Credentials:                          │
│             👨‍💼 Admin: admin@example.com / admin123     │
│             👤 User: aarav@example.com / user123       │
│                                                         │
└─────────────────────────────────────────────────────────┘

After Login → Main Dashboard:

┌──────────────────────────────────────────────────────────────────┐
│  🎭 Chikki Companion Dashboard                                   │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Sidebar:                    Main Content:                       │
│  ┌──────────────────┐        ┌──────────────────────────────┐   │
│  │ 👤 User Info     │        │ 👤 User Dashboard            │   │
│  │ Name: Aarav      │        │                              │   │
│  │ Email: aarav@... │        │ [User Dashboard] [Admin DB]  │   │
│  │ Role: USER       │        │                              │   │
│  │                  │        │ 👤 User Info:                │   │
│  │ ⚡ Quick Actions │        │ ┌─────────────────────────┐  │   │
│  │ [🔄 Sync]        │        │ │ User ID: USR-1024       │  │   │
│  │ [🚪 Logout]      │        │ │ Name: Aarav             │  │   │
│  │                  │        │ │ Email: aarav@...        │  │   │
│  │ Last sync: now   │        │ │                         │  │   │
│  │                  │        │ │ Language: [English ▼]   │  │   │
│  │ Database: SQLite │        │ │ Timezone: [UTC ▼]       │  │   │
│  │ Auth: JWT Token  │        │ └─────────────────────────┘  │   │
│  │ Status: 🟢       │        │                              │   │
│  │                  │        │ 🎭 Character Info:           │   │
│  │                  │        │ ┌─────────────────────────┐  │   │
│  │                  │        │ │ Name: [Chikki        ]  │  │   │
│  │                  │        │ │ Personality: [Friendly] │  │   │
│  │                  │        │ │ Avatar: [Neon 3D ▼]     │  │   │
│  │                  │        │ │                         │  │   │
│  │                  │        │ │ Interaction: ───●─────  │  │   │
│  │                  │        │ │ Mood Sensitivity: ☑     │  │   │
│  │                  │        │ └─────────────────────────┘  │   │
│  │                  │        │                              │   │
│  │                  │        │ 💳 Subscription:             │   │
│  │                  │        │ ┌─────────────────────────┐  │   │
│  │                  │        │ │ Plan: [Free ▼]          │  │   │
│  │                  │        │ │ Credits: 5              │  │   │
│  │                  │        │ │ Billing: [Monthly ▼]    │  │   │
│  │                  │        │ └─────────────────────────┘  │   │
│  │                  │        │                              │   │
│  │                  │        │ ⚙️ API Config:               │   │
│  │                  │        │ ┌─────────────────────────┐  │   │
│  │                  │        │ │ LLM: [OpenAI ▼]         │  │   │
│  │                  │        │ │ API Key: [***hidden***]  │  │   │
│  │                  │        │ │                         │  │   │
│  │                  │        │ │ Directive:              │  │   │
│  │                  │        │ │ ┌─────────────────────┐ │  │   │
│  │                  │        │ │ │ Always be funny and │ │  │   │
│  │                  │        │ │ │ use emojis.         │ │  │   │
│  │                  │        │ │ └─────────────────────┘ │  │   │
│  │                  │        │ │                         │  │   │
│  │                  │        │ │ Memory: ────●──────     │  │   │
│  │                  │        │ └─────────────────────────┘  │   │
│  │                  │        │                              │   │
│  │                  │        │ [💾 Save Settings]           │   │
│  │                  │        │                              │   │
│  └──────────────────┘        └──────────────────────────────┘   │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Admin Dashboard Layout

```
┌──────────────────────────────────────────────────────────────────┐
│  🎭 Chikki Companion Dashboard                                   │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  [👤 User Dashboard] [🛠️ Admin Dashboard]                        │
│                                                                  │
│  Currently on: 🛠️ ADMIN DASHBOARD                               │
│                                                                  │
│  👥 User Management (Edit/View):                                │
│  ┌────────────────────────────────────────────────────────────┐│
│  │ 🔍 Search: [_________________]  Status: [Active ▼]        ││
│  │ Adjust Credits: [-100 _____ +100]  [✏️ Edit Profile]       ││
│  │                                                            ││
│  │ All Users:                                                ││
│  │ ┌──────────────────────────────────────────────────────┐ ││
│  │ │ User ID  │ Email              │ Name       │ Status   │ ││
│  │ ├──────────┼────────────────────┼────────────┼──────────┤ ││
│  │ │ USR-1024 │ aarav@example.com  │ Aarav K.   │ 🟢 Active│ ││
│  │ │ USR-2177 │ priya@example.com  │ Priya S.   │ 🟢 Active│ ││
│  │ │ USR-3045 │ john@example.com   │ John Doe   │ 🟢 Active│ ││
│  │ │ ADM-001  │ admin@example.com  │ Admin      │ 🟢 Active│ ││
│  │ └──────────┴────────────────────┴────────────┴──────────┘ ││
│  └────────────────────────────────────────────────────────────┘│
│                                                                  │
│  📈 System Analysis & Items:                                    │
│  ┌────────────────────────────────────────────────────────────┐│
│  │                                                            ││
│  │ Global Analytics:                                         ││
│  │ ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    ││
│  │ │Total Active  │  │ API Usage    │  │Popular Mode  │    ││
│  │ │ Users        │  │ Trends       │  │              │    ││
│  │ │   1,284      │  │ 1.2M tokens  │  │  Friendly    │    ││
│  │ │   +3.2%      │  │  +5%         │  │  +12%        │    ││
│  │ └──────────────┘  └──────────────┘  └──────────────┘    ││
│  │                                                            ││
│  │ Health Monitor:                                           ││
│  │ ┌────────────────────────────┐ ┌────────────────────────┐ ││
│  │ │ ✅ Backend: 99.98% Uptime   │ │ 📊 Database: 5ms p95   │ ││
│  │ └────────────────────────────┘ └────────────────────────┘ ││
│  │                                                            ││
│  │ Feedback & Logs:                                          ││
│  │ ┌─────────────────────────────┐ ┌──────────────────────┐ ││
│  │ │ Recent Events:              │ │ User Feedback:       │ ││
│  │ │ Time    │ Event             │ │ User │ Feedback     │ ││
│  │ │ 09:12   │ Audio driver crash│ │ Aarav │ Add avatars  │ ││
│  │ │ 10:07   │ Token refresh fail│ │ Priya │ Daily email  │ ││
│  │ │         │                   │ │       │              │ ││
│  │ └─────────────────────────────┘ └──────────────────────┘ ││
│  │                                                            ││
│  └────────────────────────────────────────────────────────────┘│
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

---

## 🗄️ Database Structure

```
chikki_companion.db
│
├── users
│   ├── id (PK)
│   ├── username
│   ├── email
│   ├── password_hash
│   ├── full_name
│   ├── role (admin/user)
│   ├── is_active
│   └── created_at
│
├── user_settings (FK: user_id)
│   ├── user_id (PK)
│   ├── companion_name
│   ├── personality_mode
│   ├── avatar_style
│   ├── interaction_level
│   ├── mood_sensitivity
│   ├── language_preference
│   ├── timezone
│   ├── llm_provider
│   ├── current_plan
│   ├── credit_balance
│   ├── billing_cycle
│   ├── memory_window
│   └── primary_directive
│
├── analytics_events
│   ├── id (PK)
│   ├── event_type
│   ├── event_description
│   └── timestamp
│
└── user_feedback (FK: user_id)
    ├── id (PK)
    ├── user_id
    ├── feedback_text
    └── timestamp
```

---

## 🔐 Authentication Flow Diagram

```
┌──────────────────────────────────────────────────────────────┐
│                   LOGIN SEQUENCE                             │
└──────────────────────────────────────────────────────────────┘

User:                    Frontend:              Backend:        Database:
 │                         │                      │               │
 │ Enter email/password    │                      │               │
 ├────────────────────────>│                      │               │
 │                         │ GET user_by_email   │               │
 │                         ├──────────────────────┤               │
 │                         │                      │ Query by email│
 │                         │                      ├──────────────>│
 │                         │                      │<──── user ─────┤
 │                         │<──────── user ────────┤               │
 │                         │                      │               │
 │                         │ Hash input password  │               │
 │                         │ Compare with hash    │               │
 │                         │                      │               │
 │                         │ IF Match:            │               │
 │                         │ - Create JWT token   │               │
 │                         │ - Set session state  │               │
 │<──── Success + Token ────┤                      │               │
 │                         │                      │               │
 │ Token stored in memory  │                      │               │
 │                         │                      │               │
 │ Every request includes: │                      │               │
 │ Authorization: Bearer <TOKEN>                  │               │
 ├──────────────────────────────────────────────────────────────>
 │                                                │               │
 │                    Verify Token                │               │
 │                    Get user_id/role            │               │
 │                    Load user settings          │               │
 │<──────────── Dashboard Data ────────────────────┤               │
 │                                                │               │
 │ On Save Settings:                              │               │
 ├──────────────────────────────────────────────────────────────>
 │                                                │ Update DB     │
 │                                                ├──────────────>│
 │                                                │               │
 │<────────── Success Message ────────────────────┤               │
 │                                                │               │
```

---

## 🎯 User Journey Map

```
                    ┌─────────────────────┐
                    │   START             │
                    │ (No Session)        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  LOGIN PAGE         │
                    │                     │
                    │ - Email input       │
                    │ - Password input    │
                    │ - Demo creds shown  │
                    └──────────┬──────────┘
                               │
                ┌──────────────┴──────────────┐
                │                             │
            Incorrect              Correct Credentials
                │                             │
                ▼                             ▼
        ┌──────────────┐        ┌─────────────────────┐
        │ Error Msg    │        │ Create JWT Token    │
        │ Try Again    │        │ Store in Session    │
        └──────────────┘        └──────────┬──────────┘
                                           │
                                ┌──────────┴──────────┐
                                │                     │
                            Admin Account         User Account
                                │                     │
                    ┌───────────┴────────────┐        │
                    │                        │        │
                    ▼                        ▼        ▼
            ┌─────────────────┐      ┌──────────────┐
            │  TWO TABS:      │      │ ONE TAB:     │
            │ 1. User DB      │      │ 1. User DB   │
            │ 2. Admin DB     │      │              │
            └────┬────────────┘      └────┬─────────┘
                 │                        │
                 ├─ Click User DB Tab ────┤
                 │                        │
                 ▼                        ▼
        ┌──────────────────────────────────────┐
        │      USER DASHBOARD                  │
        │                                      │
        │ - Customize companion                │
        │ - Set language/timezone              │
        │ - View subscription                  │
        │ - Configure API                      │
        │ - Save settings                      │
        └────────────┬─────────────────────────┘
                     │
            ┌────────┴─────────┐
            │                  │
            ▼                  ▼
      ┌──────────┐      ┌─────────────┐
      │  Logout  │      │ Save & Persist
      │  ────────┤      │ to SQLite
      │ Return   │      │ ────────────┤
      │ to Login │      │ Load on next
      │          │      │ login
      └──────────┘      └─────────────┘
            │
            ▼
    ┌──────────────┐
    │ LOGIN PAGE   │
    │ (Back to     │
    │  start)      │
    └──────────────┘


    ┌─ Only for Admin:
    │
    ▼
┌──────────────────────┐
│ ADMIN DASHBOARD      │
│                      │
│ - View all users     │
│ - Search & filter    │
│ - Adjust credits     │
│ - View analytics     │
│ - Monitor health     │
│ - See feedback       │
└──────────────────────┘
```

---

## 📊 Data Flow Diagram

```
┌────────────────────────────────────────────────────────────────┐
│                    CHIKKI APP DATA FLOW                        │
└────────────────────────────────────────────────────────────────┘

                         User Action
                             │
                             ▼
                    ┌──────────────────┐
                    │  Form Submit     │
                    └────────┬─────────┘
                             │
                ┌────────────┼────────────┐
                │            │            │
                ▼            ▼            ▼
        ┌─────────────┐ ┌──────────┐ ┌──────────────┐
        │ Validate    │ │ Update   │ │ Add Feedback │
        │ Password    │ │ Settings │ │              │
        │             │ │          │ │              │
        │ Hash input  │ │ Save to  │ │ Insert row   │
        │ Compare     │ │ SQLite   │ │              │
        └────┬────────┘ └────┬─────┘ └────┬─────────┘
             │                │            │
             ▼                ▼            ▼
        ┌──────────────────────────────────────────┐
        │         SQLite Database                  │
        │                                          │
        │ ┌─────────┐ ┌──────────┐ ┌────────────┐ │
        │ │ users   │ │ settings │ │ feedback   │ │
        │ └─────────┘ └──────────┘ └────────────┘ │
        │                                          │
        └──────────────────┬──────────────────────┘
                           │
                ┌──────────┼──────────┐
                │          │          │
                ▼          ▼          ▼
        ┌────────────┐ ┌──────────┐ ┌────────┐
        │ Query user │ │ Get all  │ │ Get    │
        │ settings   │ │ analytics│ │ events │
        └────┬───────┘ └────┬─────┘ └───┬────┘
             │               │           │
             ▼               ▼           ▼
        ┌──────────────────────────────────────────┐
        │      Display in UI                       │
        │                                          │
        │ ┌──────────────────────────────────────┐│
        │ │ Forms with current values            ││
        │ │ Tables with fetched data             ││
        │ │ Metrics with calculations            ││
        │ │ Messages with feedback               ││
        │ └──────────────────────────────────────┘│
        └──────────────────────────────────────────┘
```

---

## 🔑 Key Concepts Visualization

```
JWT TOKEN STRUCTURE
┌─────────────────────────────────────────────────────┐
│ eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9               │ ← Header
│ .eyJ1c2VyX2lkIjoiVVNSLTEwMjQiLCJ1c2VybmFtZSI6ImlkIj} │ ← Payload
│ .SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c       │ ← Signature
└─────────────────────────────────────────────────────┘

PAYLOAD CONTENTS:
{
  "user_id": "USR-1024",
  "username": "aarav",
  "role": "user",
  "exp": 1704067200,      (Expires in 24 hours)
  "iat": 1703980800       (Issued at)
}

PASSWORD HASHING:
Plain:  user123
   │
   ├─> SHA-256 Hash Function
   │
Result: 7d6c9b...c2f1a (64 chars)
   │
   └─> Stored in Database
   
ROLE BASED ACCESS:
Role: "admin"
   │
   ├─> Full Access:
   │   ├─ User Dashboard
   │   ├─ Admin Dashboard
   │   ├─ View all users
   │   └─ Modify settings
   │
Role: "user"
   │
   └─> Limited Access:
       ├─ User Dashboard
       └─ Own settings only
```

---

## 🎯 Summary Visualization

```
       ┌─────────────────────────────────────┐
       │  CHIKKI COMPANION DASHBOARD         │
       │  All-in-One Streamlit Application  │
       └──────────────────┬──────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
        ▼                 ▼                 ▼
   ┌─────────┐      ┌─────────┐      ┌──────────┐
   │ Frontend │      │ Backend │      │ Database │
   │          │      │         │      │          │
   │Streamlit │◄────►│ Python  │◄────►│ SQLite   │
   │          │      │         │      │          │
   │ Beautiful│      │ Secure  │      │ Efficient│
   │   UI     │      │ Logic   │      │ Storage  │
   └─────────┘      └─────────┘      └──────────┘
        │                │                 │
        │                │                 │
   Login/Forms    Auth/Validation      Persistence
   Settings       Settings Mgmt        Analytics
   Dashboard      User Mgmt            Feedback
                  Analytics

        All in One Python File ✨
        No External Services Needed
        Ready to Deploy 🚀
```

---

Perfect! This visual guide helps understand the application structure, flow, and architecture! 🎉
