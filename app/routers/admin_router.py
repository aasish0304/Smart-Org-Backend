from fastapi import APIRouter
from app.schemas import AdminLoginReq
from app.controllers.admin_controller import AdminController

router = APIRouter(prefix="/admin", tags=["Admin"])
controller = AdminController()


@router.post("/login")
async def admin_login(req: AdminLoginReq):
    result = await controller.login(req)
    return result
