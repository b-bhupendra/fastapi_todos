from fastapi import FastAPI, Depends, HTTPException, Path, status
import models
from models import Todos
from database import engine, SessionLocal
from typing import Annotated, Optional
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from routers import auth, todos
app = FastAPI()


models.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(todos.router)