from fastapi import APIRouter, Depends, HTTPException, status, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Employee
from ..schemas import EmployeeCreate
from datetime import date

router = APIRouter(prefix="/employees", tags=["employees"])

@router.post("/add")
async def add_employee(
    first_name: str = Form(...),
    last_name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(None),
    position: str = Form(...),
    department: str = Form(...),
    salary: float = Form(...),
    hire_date: str = Form(...),
    db: Session = Depends(get_db)
):
    # Convert string date to date object
    h_date = date.fromisoformat(hire_date)
    
    new_employee = Employee(
        first_name=first_name,
        last_name=last_name,
        email=email,
        phone=phone,
        position=position,
        department=department,
        salary=salary,
        hire_date=h_date
    )
    db.add(new_employee)
    db.commit()
    return RedirectResponse(url="/dashboard", status_code=status.HTTP_303_SEE_OTHER)

@router.get("/delete/{employee_id}")
async def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if employee:
        db.delete(employee)
        db.commit()
    return RedirectResponse(url="/dashboard", status_code=status.HTTP_303_SEE_OTHER)
