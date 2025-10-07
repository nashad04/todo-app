# 📝 Todo Application

A full-stack **Todo Application** built using **Django REST Framework**, **React (Vite + Tailwind CSS)**, and **PostgreSQL**, fully containerized with **Docker & Docker Compose**.

---

## 🚀 Technologies Used
- **Backend:** Django REST Framework  
- **Frontend:** React + Vite + Tailwind CSS  
- **Database:** PostgreSQL  
- **Containerization:** Docker & Docker Compose  
- **Testing:** Django Unit Tests & React Testing Library (Vitest)

---

## ✨ Features
- Create, Read, Update, and Delete (CRUD) tasks  
- REST API with Django  
- Responsive UI using Tailwind CSS  
- Containerized setup using Docker  
- Unit and integration testing support  
- PostgreSQL database integration  

---

## 🧩 Project Structure


TODO-APP/
│
├── backend/                     # Django backend
│   ├── __pycache__/             
│   ├── tasks/                   # Main app for handling tasks
│   ├── tests/                   # Unit tests for backend
│   ├── todoproject/             # Django project settings
│   ├── venv/                    # Virtual environment (optional)
│   ├── db/                      # Database files (if any local DB used)
│   ├── .env                     # Environment variables
│   ├── manage.py                # Django management script
│   └── tests.py                 # Test entry file
│
├── frontend/                    # React frontend (Vite + Tailwind CSS)
│   ├── node_modules/
│   ├── public/
│   ├── src/                     # React source files (components, pages, etc.)
│   ├── eslint.config.js
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── postcss.config.js
│   ├── tailwind.config.js
│   └── vite.config.js
│
├── docker-compose.yml            # Docker Compose configuration
├── Dockerfile                    # Django backend Dockerfile
├── Dockerfile-frontend           # React frontend Dockerfile
├── .dockerignore
├── .gitignore
└── README.md


## 🐳 Quick Start with Docker
### 🧠 Setup & Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/nashad04/Todo-Application.git
   cd todo-app

## Build and run the containers

docker compose up --build

## Environment Variables
POSTGRES_DB=todoapp
POSTGRES_USER=postgres
POSTGRES_PASSWORD=12345678
DB_HOST=localhost
DB_PORT=5432
