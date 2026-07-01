from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import employees, departments, auth
from app.core.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Employee Management System",
    description="A complete REST API for managing employees, departments, and authentication.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(employees.router, prefix="/api/employees", tags=["Employees"])
app.include_router(departments.router, prefix="/api/departments", tags=["Departments"])

@app.get("/", tags=["Root"])
def root():
    return {"message": "Welcome to Employee Management System API", "docs": "/docs"}
