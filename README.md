# 🏢 Employee Management System

A production-ready **FastAPI** REST API for managing employees, departments, and users with JWT authentication.

---

## 🚀 Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | FastAPI |
| ORM | SQLAlchemy |
| Database | SQLite (easily switchable to PostgreSQL) |
| Auth | JWT (python-jose) |
| Password Hashing | bcrypt (passlib) |
| Validation | Pydantic v2 |
| Testing | Pytest + HTTPX |

---

## 📁 Project Structure

```
employee_management_system/
├── app/
│   ├── main.py              # FastAPI app entry point
│   ├── core/
│   │   ├── config.py        # Settings / .env loader
│   │   ├── database.py      # DB engine & session
│   │   └── security.py      # JWT & password utils
│   ├── models/
│   │   ├── employee.py      # Employee SQLAlchemy model
│   │   ├── department.py    # Department model
│   │   └── user.py          # User model (auth)
│   ├── schemas/
│   │   ├── employee.py      # Pydantic schemas
│   │   ├── department.py
│   │   └── auth.py
│   ├── services/
│   │   ├── employee_service.py   # Business logic
│   │   ├── department_service.py
│   │   └── auth_service.py
│   └── routes/
│       ├── employees.py     # API endpoints
│       ├── departments.py
│       └── auth.py
├── tests/
│   └── test_employees.py
├── seed_data.py             # Sample data loader
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Setup & Run

### 1. Clone & setup virtual environment
```bash
git clone <repo>
cd employee_management_system

# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment
```bash
cp .env.example .env
# Edit .env with your SECRET_KEY
```

### 4. Seed sample data (optional)
```bash
python seed_data.py
```

### 5. Run the server
```bash
uvicorn app.main:app --reload
```

API available at: **http://localhost:8000**  
Swagger UI: **http://localhost:8000/docs**  
ReDoc: **http://localhost:8000/redoc**

---

## 🔐 Authentication

All `/api/employees` and `/api/departments` endpoints require a Bearer token.

**Register:**
```
POST /api/auth/register
{
  "username": "admin",
  "email": "admin@company.com",
  "password": "Admin@123",
  "role": "admin"
}
```

**Login:**
```
POST /api/auth/login
{
  "username": "admin",
  "password": "Admin@123"
}
```
Returns: `{ "access_token": "...", "token_type": "bearer" }`

Use the token as: `Authorization: Bearer <token>`

---

## 📡 API Endpoints

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/auth/register | Register new user |
| POST | /api/auth/login | Login & get token |
| GET | /api/auth/me | Get current user |

### Employees
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/employees/ | List all (with search & pagination) |
| POST | /api/employees/ | Create employee |
| GET | /api/employees/{id} | Get by ID |
| PUT | /api/employees/{id} | Update employee |
| DELETE | /api/employees/{id} | Delete employee |
| GET | /api/employees/department/{id} | Employees by dept |

### Departments
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/departments/ | List all |
| POST | /api/departments/ | Create |
| GET | /api/departments/{id} | Get by ID |
| PUT | /api/departments/{id} | Update |
| DELETE | /api/departments/{id} | Delete |

---

## 🧪 Run Tests
```bash
pytest tests/ -v
```

---

## 🔄 Switch to PostgreSQL

In `.env`:
```
DATABASE_URL=postgresql://user:password@localhost:5432/emp_db
```

Install: `pip install psycopg2-binary`

---

## 👤 Default Seed Credentials
| Role | Username | Password |
|------|----------|----------|
| Admin | admin | Admin@123 |
| HR | hrmanager | Hr@12345 |
