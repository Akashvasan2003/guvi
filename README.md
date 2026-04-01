# Auth + Profile App — Setup & Run Guide

## Prerequisites
- Python 3.8+
- MySQL (running on port 3306)
- MongoDB (running on port 27017)
- Redis (running on port 6379)

---

## 1. MySQL Setup

Open MySQL CLI or MySQL Workbench and run:

```sql
source backend/setup.sql
```

Or paste the contents of `backend/setup.sql` directly.

Update `backend/mysql_db.py` with your MySQL username and password:
```python
user="root",      # your MySQL username
password="root",  # your MySQL password
```

---

## 2. MongoDB Setup

No setup needed — pymongo creates the database and collection automatically on first insert.

Make sure MongoDB is running:
```bash
mongod
```

---

## 3. Redis Setup

Make sure Redis is running:
```bash
# Linux/macOS
redis-server

# Windows (using Redis for Windows or WSL)
redis-server
```

---

## 4. Backend Setup

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Flask will start at: `http://127.0.0.1:5000`

---

## 5. Frontend Setup

Open the frontend files directly in a browser **or** use a simple static server to avoid CORS issues with `file://` protocol:

```bash
# Option A — Python built-in server (recommended)
cd frontend
python -m http.server 8080
# Then open: http://localhost:8080/register.html

# Option B — VS Code Live Server extension
# Right-click register.html → "Open with Live Server"
```

---

## 6. App Flow

```
register.html  →  login.html  →  profile.html
```

1. Register with email + password
2. Login → token stored in `localStorage`
3. Profile page reads token from `localStorage`, sends it as `Authorization` header
4. Save/update profile stored in MongoDB

---

## API Reference

| Method | Endpoint    | Auth Required | Description              |
|--------|-------------|---------------|--------------------------|
| POST   | /register   | No            | Create new user          |
| POST   | /login      | No            | Login, returns token     |
| GET    | /profile    | Yes (token)   | Fetch profile from Mongo |
| POST   | /profile    | Yes (token)   | Save/update profile      |
| POST   | /logout     | Yes (token)   | Invalidate token         |

---

## Folder Structure

```
Guvi internship/
├── frontend/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   ├── register.js
│   │   ├── login.js
│   │   └── profile.js
│   ├── register.html
│   ├── login.html
│   └── profile.html
└── backend/
    ├── app.py
    ├── mysql_db.py
    ├── mongo_db.py
    ├── redis_client.py
    ├── setup.sql
    └── requirements.txt
```
