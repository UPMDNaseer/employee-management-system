"""
Run this script to seed the database with sample data.
Usage: python seed_data.py
"""
from app.core.database import SessionLocal, engine, Base
from app.models.department import Department
from app.models.employee import Employee, EmploymentType
from app.models.user import User, UserRole
from app.core.security import hash_password
from datetime import date

Base.metadata.create_all(bind=engine)
db = SessionLocal()

# Create admin user
admin = User(
    username="admin",
    email="admin@company.com",
    hashed_password=hash_password("Admin@123"),
    role=UserRole.ADMIN
)
hr = User(
    username="hrmanager",
    email="hr@company.com",
    hashed_password=hash_password("Hr@12345"),
    role=UserRole.HR
)
db.add_all([admin, hr])
db.commit()

# Create departments
departments = [
    Department(name="Engineering", code="ENG", description="Software Engineering", location="Floor 3"),
    Department(name="Human Resources", code="HR", description="HR & Recruitment", location="Floor 1"),
    Department(name="Marketing", code="MKT", description="Marketing & Branding", location="Floor 2"),
    Department(name="Finance", code="FIN", description="Finance & Accounts", location="Floor 1"),
    Department(name="Operations", code="OPS", description="Operations & Logistics", location="Floor 4"),
]
db.add_all(departments)
db.commit()

# Refresh to get IDs
eng = db.query(Department).filter_by(code="ENG").first()
hr_dept = db.query(Department).filter_by(code="HR").first()
mkt = db.query(Department).filter_by(code="MKT").first()

# Create employees
employees = [
    Employee(employee_id="EMP001", first_name="Rahul", last_name="Sharma",
             email="rahul.sharma@company.com", phone="9876543210",
             job_title="Senior Software Engineer", department_id=eng.id,
             employment_type=EmploymentType.FULL_TIME, salary=90000,
             hire_date=date(2021, 3, 15), address="Hyderabad, TS"),
    Employee(employee_id="EMP002", first_name="Priya", last_name="Reddy",
             email="priya.reddy@company.com", phone="9876543211",
             job_title="HR Manager", department_id=hr_dept.id,
             employment_type=EmploymentType.FULL_TIME, salary=75000,
             hire_date=date(2020, 6, 1), address="Hyderabad, TS"),
    Employee(employee_id="EMP003", first_name="Arun", last_name="Kumar",
             email="arun.kumar@company.com", phone="9876543212",
             job_title="Marketing Lead", department_id=mkt.id,
             employment_type=EmploymentType.FULL_TIME, salary=70000,
             hire_date=date(2022, 1, 10), address="Bangalore, KA"),
    Employee(employee_id="EMP004", first_name="Sneha", last_name="Patel",
             email="sneha.patel@company.com", phone="9876543213",
             job_title="Junior Developer", department_id=eng.id,
             employment_type=EmploymentType.INTERN, salary=25000,
             hire_date=date(2024, 5, 20), address="Pune, MH"),
]
db.add_all(employees)
db.commit()

print("✅ Seed data loaded successfully!")
print("Admin login -> username: admin | password: Admin@123")
print("HR login    -> username: hrmanager | password: Hr@12345")
db.close()
