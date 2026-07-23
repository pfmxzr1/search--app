from fastapi import FastAPI

from src.interfaces.http.routes.search_routes import router as search_router


app = FastAPI(title="Search App", version="0.1.0")
app.include_router(search_router, prefix="/api", tags=["search"])
