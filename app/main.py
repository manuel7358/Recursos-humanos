import os
from fastapi import FastAPI, Depends, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from .database import engine, Base, get_db
from .models import User
from .auth import get_password_hash
from .routers import auth, employees, dashboard
from dotenv import load_dotenv

load_dotenv()

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema de Recursos Humanos")

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")

# Include routers
app.include_router(auth.router)
app.include_router(employees.router)
app.include_router(dashboard.router)

@app.on_event("startup")
def startup_event():
    db = next(get_db())
    admin_user = os.getenv("ADMIN_USERNAME")
    admin_password = os.getenv("ADMIN_PASSWORD")
    
    # Check if admin exists
    user = db.query(User).filter(User.username == admin_user).first()
    if not user:
        hashed_pw = get_password_hash(admin_password)
        new_admin = User(username=admin_user, hashed_password=hashed_pw, full_name="Administrador del Sistema")
        db.add(new_admin)
        db.commit()
        print(f"Admin user '{admin_user}' created successfully.")

@app.get("/")
async def root(request: Request):
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url="/login")
