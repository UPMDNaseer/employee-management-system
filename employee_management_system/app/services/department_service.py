from sqlalchemy.orm import Session
from typing import List
from app.models.department import Department
from app.schemas.department import DepartmentCreate, DepartmentUpdate
from fastapi import HTTPException, status

def get_all_departments(db: Session) -> List[Department]:
    return db.query(Department).all()

def get_department_by_id(db: Session, dept_id: int) -> Department:
    dept = db.query(Department).filter(Department.id == dept_id).first()
    if not dept:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Department not found")
    return dept

def create_department(db: Session, data: DepartmentCreate) -> Department:
    existing = db.query(Department).filter(
        (Department.name == data.name) | (Department.code == data.code)
    ).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Department with this name or code already exists")
    dept = Department(**data.model_dump())
    db.add(dept)
    db.commit()
    db.refresh(dept)
    return dept

def update_department(db: Session, dept_id: int, data: DepartmentUpdate) -> Department:
    dept = get_department_by_id(db, dept_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(dept, field, value)
    db.commit()
    db.refresh(dept)
    return dept

def delete_department(db: Session, dept_id: int) -> dict:
    dept = get_department_by_id(db, dept_id)
    db.delete(dept)
    db.commit()
    return {"message": f"Department '{dept.name}' deleted successfully"}
