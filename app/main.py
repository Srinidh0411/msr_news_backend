
from fastapi import FastAPI

from app.database.base import Base
from app.database.session import engine

from app.modules.users import models
from app.modules.auth.routes import router as auth_router, otp_router
from app.modules.locations.router import router as locations_router
from app.modules.users.router import router as users_router
from app.modules.mock.routes import router as mock_router
from app.modules.reporters.router import router as reporter_router

from app.modules.news.router import router as news_router
from app.modules.news import models as news_models
from app.modules.categories import models as category_models
from app.modules.categories.router import router as categories_router



app = FastAPI(
    title="MSR News Backend",
    description="MSR Telugu News Backend API",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(otp_router)
app.include_router(locations_router)
app.include_router(users_router)
app.include_router(mock_router)
app.include_router(reporter_router)
app.include_router(news_router)
app.include_router(categories_router)
