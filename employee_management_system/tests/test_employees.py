import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.core.database import Base, get_db

TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
Base.metadata.create_all(bind=engine)
client = TestClient(app)

def get_token():
    client.post("/api/auth/register", json={
        "username": "testadmin", "email": "testadmin@test.com",
        "password": "Test@1234", "role": "admin"
    })
    res = client.post("/api/auth/login", json={"username": "testadmin", "password": "Test@1234"})
    return res.json()["access_token"]

def test_register_and_login():
    res = client.post("/api/auth/register", json={
        "username": "newuser", "email": "newuser@test.com",
        "password": "Pass@1234", "role": "employee"
    })
    assert res.status_code == 201
    login = client.post("/api/auth/login", json={"username": "newuser", "password": "Pass@1234"})
    assert login.status_code == 200
    assert "access_token" in login.json()

def test_create_and_get_employee():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}
    dept_res = client.post("/api/departments/", json={
        "name": "Test Dept", "code": "TST"
    }, headers=headers)
    dept_id = dept_res.json()["id"]

    emp_data = {
        "employee_id": "T001",
        "first_name": "Test",
        "last_name": "User",
        "email": "testuser@company.com",
        "job_title": "QA Engineer",
        "department_id": dept_id,
        "salary": 50000,
        "hire_date": "2024-01-01"
    }
    create_res = client.post("/api/employees/", json=emp_data, headers=headers)
    assert create_res.status_code == 201
    emp_id = create_res.json()["id"]

    get_res = client.get(f"/api/employees/{emp_id}", headers=headers)
    assert get_res.status_code == 200
    assert get_res.json()["email"] == "testuser@company.com"

def test_update_employee():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}
    emp_res = client.get("/api/employees/", headers=headers)
    if emp_res.json():
        emp_id = emp_res.json()[0]["id"]
        update = client.put(f"/api/employees/{emp_id}", json={"job_title": "Lead Engineer"}, headers=headers)
        assert update.status_code == 200
        assert update.json()["job_title"] == "Lead Engineer"

def test_list_employees_with_search():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}
    res = client.get("/api/employees/?search=Test", headers=headers)
    assert res.status_code == 200
    assert isinstance(res.json(), list)
