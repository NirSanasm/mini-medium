from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import db
from fastapi.middleware.cors import CORSMiddleware
from .routes_users import router as users_router
from .routes_posts import router as posts_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # dev frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users_router)
app.include_router(posts_router)

from .security import get_db

@app.get("/health")
def health(database: Session = Depends(get_db)):
    return {"status": "db connected"}


