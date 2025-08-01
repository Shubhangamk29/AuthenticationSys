from fastapi import FastAPI
from config import engine
from sqlmodel import SQLModel
from routes import auth, projects

app = FastAPI()

SQLModel.metadata.create_all(engine)

app.include_router(auth.router)
app.include_router(projects.router)
