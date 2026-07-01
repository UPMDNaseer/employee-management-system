from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate
from fastapi import HTTPException, status

def get_all_employees(db: Session, skip: int = 0, limit: int = 100, search: Optional[str] = None) -> List[Employee]:
    query = db.query(Employee)
    if search:
        query = query.filter(
            or_(
                Employee.first_name.ilike(f"%{search}%"),
                Employee.last_name.ilike(f"%{search}%"),
                Employee.email.ilike(f"%{search}%"),
                Employee.job_title.ilike(f"%{search}%"),
                Employee.employee_id.ilike(f"%{search}%"),
            )
        )
    return query.offset(skip).limit(limit).all()

def get_employee_by_id(db: Session, employee_id: int) -> Employee:
    emp = db.query(Employee).filter(Employee.id == employee_id).first()
    if not emp:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found")
    return emp

def create_employee(db: Session, data: EmployeeCreate) -> Employee:
    existing = db.query(Employee).filter(
        or_(Employee.email == data.email, Employee.employee_id == data.employee_id)
    ).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Employee with this email or ID already exists")
    emp = Employee(**data.model_dump())
    db.add(emp)
    db.commit()
    db.refresh(emp)
    return emp

def update_employee(db: Session, employee_id: int, data: EmployeeUpdate) -> Employee:
    emp = get_employee_by_id(db, employee_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(emp, field, value)
    db.commit()
    db.refresh(emp)
    return emp

def delete_employee(db: Session, employee_id: int) -> dict:
    emp = get_employee_by_id(db, employee_id)
    db.delete(emp)
    db.commit()
    return {"message": f"Employee {emp.employee_id} deleted successfully"}

def get_employees_by_department(db: Session, department_id: int) -> List[Employee]:
    return db.query(Employee).filter(Employee.department_id == department_id).all()
