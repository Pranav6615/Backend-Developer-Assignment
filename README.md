# 🚀 Scalable REST API with Authentication & Role-Based Access

This project is a full-stack web application built as part of the Backend Developer Intern assignment. It features a robust Python/Flask backend with JWT authentication, Role-Based Access Control (RBAC), and a React frontend for task management.

## 🛠️ Tech Stack

- **Backend:** Python 3, Flask, SQLAlchemy, PyMySQL
- **Database:** MySQL
- **Authentication:** JWT (JSON Web Tokens), Bcrypt (Password Hashing)
- **Frontend:** React.js (Vite), Axios
- **Documentation:** Swagger / OpenAPI 3.0

---

## ✨ Key Features

1. **Secure Authentication:** User registration and login with encrypted passwords.
2. **Role-Based Access Control (RBAC):**
   - **Users:** Can only Create, Read, Update, and Delete *their own* tasks.
   - **Admins:** Have global access to view and delete *any* user's tasks.
3. **Scalable Architecture:** Modular Flask structure using Blueprints (`auth` and `entity` modules).
4. **Security:** Implements CORS, Input Validation, and SQL Injection protection via ORM.
5. **Frontend Dashboard:** A clean UI to manage tasks and visualize Admin privileges.

---

## ⚙️ Setup Instructions

### 1. Database Setup (MySQL)

Before running the code, create the database and tables:

```sql
CREATE DATABASE backend_intern_db;
USE backend_intern_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(100) NOT NULL,
    role ENUM('user', 'admin') NOT NULL DEFAULT 'user',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status ENUM('pending', 'in-progress', 'completed') NOT NULL DEFAULT 'pending',
    user_id INT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

---

## 2. Backend Setup

### Navigate to the root directory.

### Create virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Install dependencies:

```bash
pip install -r requirements.txt
```

### Create `.env` file:

```ini
SECRET_KEY="super_secret_key"
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=backend_intern_db
```

### Run backend:

```bash
python run.py
```

Backend runs at: **http://127.0.0.1:5000**

---

## 3. Frontend Setup

### Navigate to frontend folder:

```bash
cd frontend
```

### Install dependencies:

```bash
npm install
```

### Start React app:

```bash
npm run dev
```

Frontend runs at: **http://localhost:5173**

---

## 🧪 How to Test Admin Privileges

1. Register a new user in the frontend (e.g., `admin@test.com`)
2. Update role in MySQL:

```sql
UPDATE users SET role='admin' WHERE email='admin@test.com';
```

3. Refresh frontend – you will see **ADMIN** badge.

---

## 📚 API Documentation

Swagger file: `swagger.json`

### Core Endpoints

- **POST** `/api/v1/auth/register` — Create user  
- **POST** `/api/v1/auth/login` — JWT token  
- **GET** `/api/v1/tasks/` — Fetch tasks  
- **POST** `/api/v1/tasks/` — Create task  
- **DELETE** `/api/v1/tasks/<id>` — Delete task  

---

## 📈 Scalability

For scalability strategies (caching, microservices, load balancing), refer to **SCALABILITY.md**.

