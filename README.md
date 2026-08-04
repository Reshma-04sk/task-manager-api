# 📝 Task Manager API

A full-stack Task Manager application built with **FastAPI**, **PostgreSQL**, and **JWT Authentication**.

## 🌐 Live Demo
- **Frontend:** https://mytaskmanager-pro.netlify.app
- **API:** https://task-manager-api-production-e325.up.railway.app
- **API Docs:** https://task-manager-api-production-e325.up.railway.app/docs

## ✨ Features
- 🔐 JWT Authentication (Register/Login)
- ✅ Full CRUD for tasks
- 👤 User-owned private tasks
- 🏷️ Priority levels (High/Medium/Low)
- 📅 Due dates
- 🔍 Search & filter tasks
- 📊 Export tasks as CSV
- 🌙 Dark/Light mode
- 📱 Mobile responsive

## 🛠️ Tech Stack
### Backend
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT (python-jose)
- Deployed on Railway

### Frontend
- HTML, CSS, JavaScript
- Glassmorphism UI design
- Deployed on Netlify

## 🚀 Setup Locally

### Backend
```bash
git clone https://github.com/Reshma-04sk/task-manager-api
cd task-manager-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend
```bash
git clone https://github.com/Reshma-04sk/task-manager-frontend
cd task-manager-frontend
# Open index.html in browser
```

## 📁 Project Structure
task-manager-api/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── auth.py
├── user_models.py
├── user_schemas.py
└── routers/
├── tasks.py
└── auth.py


## 👩‍💻 Developer
**Reshma** — ECE Student at RMK College of Engineering
- GitHub: https://github.com/Reshma-04sk