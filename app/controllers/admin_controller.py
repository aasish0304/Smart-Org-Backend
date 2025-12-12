from app.db import master_db
from app.schemas import AdminLoginReq
from app.auth import verify_password, create_access_token


class AdminController:

    def __init__(self):
        self.admin_collection = master_db.admins
        self.org_collection = master_db.organizations

    async def login(self, req: AdminLoginReq):
        # 1. Find admin user by email
        admin = await self.admin_collection.find_one({"email": req.email.lower()})
        if not admin:
            return {"error": "Invalid email or password"}

        # 2. Verify password
        if not verify_password(req.password, admin["password"]):
            return {"error": "Invalid email or password"}

        # 3. Generate JWT token
        token = create_access_token({"sub": str(admin["_id"])})

        return {
            "access_token": token,
            "token_type": "bearer"
        }
