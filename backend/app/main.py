from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from backend.app.diabetes.route import router as diabetes_router
from backend.app.lung.route import router as lung_router
from backend.app.kidney.route import router as kidney_router
from backend.app.web_routes import router as web_router
from backend.app.auth.router import router as auth_router
from backend.app.auth.middleware import auth_middleware
from backend.database.mongo import MongoDB
import os

app = FastAPI(
    title="Medalytics - Modular ML API",
    description="Professional ML Backend Architecture for Multi-Disease Risk Assessment",
    version="1.1.0"
)

# MongoDB Connection Lifecycle
@app.on_event("startup")
async def startup_db_client():
    MongoDB.connect()

@app.on_event("shutdown")
async def shutdown_db_client():
    MongoDB.disconnect()

# Auth Middleware
@app.middleware("http")
async def add_auth_middleware(request: Request, call_next):
    return await auth_middleware(request, call_next)

# Mount static files
if not os.path.exists("frontend/static"):
    os.makedirs("frontend/static", exist_ok=True)
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")

# Include Routers
app.include_router(web_router)
app.include_router(auth_router)
app.include_router(diabetes_router)
app.include_router(lung_router)
app.include_router(kidney_router)

@app.get("/health")
async def health_check():
    return {"status": "operational", "version": "1.1.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
