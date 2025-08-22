from fastapi import FastAPI
from app.entrypoints.api.routes import buggie_routes

app = FastAPI()

app.include_router(buggie_routes.router)
