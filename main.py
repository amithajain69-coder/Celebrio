
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Import models to register all database tables
import models  # noqa: F401

from database import Base, engine

# Import API routers
from routers.users import router as users_router
from routers.organisers import router as organisers_router
from routers.packages import router as packages_router
from routers.events import router as events_router
from routers.bookings import router as bookings_router
from routers.admin import router as admin_router
from routers.admin import router as admin_router
from routers.reviews import router as reviews_router
from routers.portfolio import (
    router as portfolio_router,
    MEDIA_ROOT,
)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="EventConnect API",
    description="Backend API for the EventConnect event marketplace",
    version="1.0.0",
    lifespan=lifespan,
)


# Register API routers
app.include_router(users_router)
app.include_router(organisers_router)
app.include_router(packages_router)
app.include_router(events_router)
app.include_router(portfolio_router)
app.include_router(bookings_router)
app.include_router(admin_router)
app.include_router(reviews_router)
# Serve uploaded portfolio images
app.mount(
    "/uploads",
    StaticFiles(directory=str(MEDIA_ROOT)),
    name="uploads"
)


# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to EventConnect API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "EventConnect"
    }
