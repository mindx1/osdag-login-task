from fastapi import FastAPI
from sqlalchemy import text

from .database import engine, Base
from . import models
from .routers import auth
from .routers import users

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Osdag Login API"
)

app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def root():
    return {"message": "Osdag Auth API is running"}


@app.get("/db-test")
def db_test():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return {"database": result.scalar()}