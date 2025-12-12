from fastapi import FastAPI
from app.routers.org_router import router as org_router
from app.routers.admin_router import router as admin_router

app = FastAPI(
    title="Smart Org Backend",
    description="A modular, class-based FastAPI backend with dynamic org creation",
    version="1.0.0"
)

# Register routers
app.include_router(org_router)
app.include_router(admin_router)


@app.get("/")
async def root():
    return {"message": "Smart Org Backend Running!"}
