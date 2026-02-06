from fastapi import FastAPI
from . import models, database, routes

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="FastAPI URL Shortener (Postgres)")

app.include_router(routes.router)

@app.get("/")
def home():
    return {"status": "Server is running with PostgreSQL"}