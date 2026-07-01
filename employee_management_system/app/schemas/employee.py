from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date
from app.models.employee import EmploymentType

class EmployeeBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    job_title: str
    department_id: Optional[int] = None
    employment_type: EmploymentType = EmploymentType.FULL_TIME
    salary: float
    hire_date: date
    address: Optional[str] = None
    manager_id: Optional[int] = None

class EmployeeCreate(EmployeeBase):
    employee_id: str

class EmployeeUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    job_title: Optional[str] = None
    department_id: Optional[int] = None
    employment_type: Optional[EmploymentType] = None
    salary: Optional[float] = None
    address: Optional[str] = None
    manager_id: Optional[int] = None
    is_active: Optional[bool] = None

class EmployeeResponse(EmployeeBase):
    id: int
    employee_id: str
    is_active: bool

    class Config:
        from_attributes = True
