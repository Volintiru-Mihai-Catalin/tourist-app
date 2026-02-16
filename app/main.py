from fastapi import FastAPI

from app.routers import attractions

app = FastAPI()

app.include_router(attractions.router)

