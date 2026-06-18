from fastapi import APIRouter, Request, Depends, HTTPException, status
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Employee, User
from jose import jwt, JWTError
import os

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

def get_current_user_from_cookie(request: Request, db: Session = Depends(get_db)):
    token = request.cookies.get("access_token")
    if not token:
        return None
    try:
        scheme, token_val = token.split(" ")
        payload = jwt.decode(token_val, os.getenv("SECRET_KEY"), algorithms=[os.getenv("ALGORITHM")])
        username: str = payload.get("sub")
        if username is None:
            return None
        user = db.query(User).filter(User.username == username).first()
        return user
    except (JWTError, ValueError):
        return None

@router.get("/login")
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.get("/dashboard")
async def dashboard_page(request: Request, db: Session = Depends(get_db), user: User = Depends(get_current_user_from_cookie)):
    if not user:
        return RedirectResponse(url="/login")
    
    employees = db.query(Employee).all()
    stats = {
        "total_employees": len(employees),
        "total_salary": sum(e.salary for e in employees),
        "departments": len(set(e.department for e in employees))
    }
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request, 
        "user": user, 
        "employees": employees,
        "stats": stats
    })
