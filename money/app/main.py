from fastapi import Depends, FastAPI, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.orm import Session
from pathlib import Path

from .db import get_db
from .models import Account

app = FastAPI()


templates = Jinja2Templates(
    directory=str(Path(__file__).parent / "templates")
)

@app.get("/")
def home(request: Request):
    context = {
        "title": "My Finances",
        "total": 0.0,
        "expenses": [
            {"name": "Groceries", "amount": 320.50},
            {"name": "Rent", "amount": 1200.00},
        ],
    }
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context=context,
    )

@app.get("/db-check")
# Depends(get_db) asks FastAPI to provide a session for that request and closes it afterwards
def db_check(db: Session = Depends(get_db)):
    # checking accounts table
    accounts = db.scalars(select(Account).limit(1)).all()
    return {
        "database": "connected",
        "accounts_found": len(accounts),
    }